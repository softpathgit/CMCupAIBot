"""
Scrape public websites into clean Markdown files for RAG ingestion.

Default sites:
  - https://kiyg.telangana.gov.in/
  - https://www.kheloindia.gov.in/

Output: data/web_scraped/<host>/<page>.md  (one file per page, with a "Source:" line)
        data/web_scraped/<host>/_manifest.json

Polite crawling: obeys robots.txt, stays on the same host, waits between requests,
skips login/search/api pages, and caps the number of pages per site.

Usage (run from the project root):
    python scripts/scrape_websites.py                     # both sites, default limits
    python scripts/scrape_websites.py --max-pages 20      # quick test
    python scripts/scrape_websites.py --pdfs              # also extract text from linked PDFs
    python scripts/scrape_websites.py --site https://www.kheloindia.gov.in/
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import deque
from urllib import robotparser
from urllib.parse import urldefrag, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

DEFAULT_SITES = [
    "https://kiyg.telangana.gov.in/",
    "https://www.kheloindia.gov.in/",
]
OUT_ROOT = os.path.join("data", "web_scraped")
USER_AGENT = "Mozilla/5.0 (compatible; TGSportsRAGBot/1.0; educational knowledge-base crawler)"

SKIP_EXT = (
    ".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".ico", ".bmp",
    ".mp4", ".mp3", ".avi", ".mov", ".zip", ".rar", ".7z",
    ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".css", ".js", ".json", ".xml",
)
SKIP_PATTERNS = re.compile(
    r"/(api|v1|dashboard|login|logout|signin|signup|register|admin|wp-admin|search|cart|account)(/|$|\?)",
    re.I,
)
NOISE_TAGS = ["script", "style", "noscript", "svg", "iframe", "form", "header", "footer", "nav", "aside", "button"]
# Matched against each individual class/id token, so e.g. "card-header" is kept.
NOISE_CLASS = re.compile(
    r"^(cookie\S*|navbar\S*|nav|main-nav|menu|main-menu|mega-menu|breadcrumbs?|footer|site-footer|header|site-header|"
    r"social\S*|share\S*|skip-link|modal\S*|popup\S*|offcanvas\S*)$",
    re.I,
)


def norm_url(url: str) -> str:
    url, _ = urldefrag(url)
    p = urlparse(url)
    path = re.sub(r"/{2,}", "/", p.path or "/")
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    q = f"?{p.query}" if p.query else ""
    return f"{p.scheme}://{p.netloc.lower()}{path}{q}"


def slug_for(url: str) -> str:
    p = urlparse(url)
    s = (p.path.strip("/") or "home").replace("/", "__")
    if p.query:
        s += "__" + re.sub(r"[^A-Za-z0-9]+", "-", p.query)
    s = re.sub(r"[^A-Za-z0-9_.-]+", "-", s)[:120]
    if len(s) >= 120:
        s += "-" + hashlib.md5(url.encode()).hexdigest()[:8]
    return s


def load_robots(session: requests.Session, base: str) -> robotparser.RobotFileParser:
    rp = robotparser.RobotFileParser()
    robots_url = urljoin(base, "/robots.txt")
    try:
        r = session.get(robots_url, timeout=20)
        if r.status_code in (401, 403):
            rp.disallow_all = True
            print(f"   robots.txt returned {r.status_code}: treating site as disallowed")
        elif r.status_code >= 400:
            rp.allow_all = True
            print(f"   robots.txt not found ({r.status_code}): crawling allowed")
        else:
            rp.parse(r.text.splitlines())
            print(f"   robots.txt loaded ({len(r.text)} bytes)")
    except requests.RequestException as e:
        # Could not read robots.txt; be conservative but still allow the homepage-level crawl.
        print(f"   ⚠️ robots.txt unreachable ({e}); allowing crawl with default skips")
        rp.allow_all = True
    return rp


def sitemap_urls(session: requests.Session, base: str, host: str, limit: int = 2000) -> list[str]:
    found: list[str] = []
    todo = deque([urljoin(base, "/sitemap.xml")])
    seen = set()
    while todo and len(found) < limit:
        sm = todo.popleft()
        if sm in seen:
            continue
        seen.add(sm)
        try:
            r = session.get(sm, timeout=20)
            if r.status_code != 200 or b"<" not in r.content[:200]:
                continue
            root = ET.fromstring(r.content)
        except Exception:
            continue
        for loc in root.iter():
            if loc.tag.endswith("loc") and loc.text:
                u = loc.text.strip()
                if u.endswith(".xml"):
                    todo.append(u)
                elif urlparse(u).netloc.lower() == host:
                    found.append(norm_url(u))
    return found


def clean_html(html: str, url: str) -> tuple[str, str, list[str], list[str]]:
    """Return (title, markdown_text, page_links, pdf_links)."""
    soup = BeautifulSoup(html, "html.parser")

    links, pdfs = [], []
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        absu = urljoin(url, href)
        if urlparse(absu).path.lower().endswith(".pdf"):
            pdfs.append(absu)
        else:
            links.append(absu)

    title = (soup.title.get_text(" ", strip=True) if soup.title else "") or url
    h1 = soup.find("h1")
    if h1 and h1.get_text(strip=True):
        title = h1.get_text(" ", strip=True)

    for t in soup(NOISE_TAGS):
        t.decompose()
    for t in soup.find_all(True):
        if t.attrs is None:
            continue
        tokens = list(t.get("class", []) or []) + ([t.get("id")] if t.get("id") else [])
        if any(NOISE_CLASS.match(tok) for tok in tokens) and t.name not in ("main", "body", "html", "article"):
            t.decompose()

    body = soup.find("main") or soup.find("article") or soup.body or soup
    lines: list[str] = []
    for el in body.find_all(["h1", "h2", "h3", "h4", "p", "li", "td", "th", "dt", "dd", "blockquote"]):
        # Avoid double-counting text of nested block elements.
        if el.find_parent(["li", "td", "th", "p", "blockquote"]) and el.name in ("p", "li"):
            continue
        txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True))
        if len(txt) < 3:
            continue
        if el.name in ("h1", "h2", "h3", "h4"):
            lines.append("\n" + "#" * int(el.name[1]) + " " + txt)
        elif el.name in ("li", "dd"):
            lines.append("- " + txt)
        else:
            lines.append(txt)

    # Fallback for pages built from plain <div>s.
    if sum(len(l) for l in lines) < 200:
        raw = body.get_text("\n", strip=True)
        lines = [re.sub(r"\s+", " ", l) for l in raw.splitlines() if len(l.strip()) > 2]

    # Drop exact duplicate lines (repeated menus/cards) while keeping order.
    seen, out = set(), []
    for l in lines:
        key = l.strip().lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(l)
    return title, "\n".join(out).strip(), links, pdfs


def pdf_text(content: bytes) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        return ""
    try:
        reader = PdfReader(io.BytesIO(content))
        return "\n".join((p.extract_text() or "") for p in reader.pages[:60]).strip()
    except Exception:
        return ""


def write_page(out_dir: str, url: str, title: str, text: str, kind: str = "page") -> str:
    fname = slug_for(url) + (".pdf.md" if kind == "pdf" else ".md")
    path = os.path.join(out_dir, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\nSource: {url}\nWebsite: {urlparse(url).netloc}\n\n{text}\n")
    return path


def crawl(site: str, max_pages: int, delay: float, include_pdfs: bool, max_pdf_mb: float) -> dict:
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "en-IN,en;q=0.9"})
    base = norm_url(site)
    host = urlparse(base).netloc.lower()
    out_dir = os.path.join(OUT_ROOT, host)
    os.makedirs(out_dir, exist_ok=True)

    print(f"\n🌐 {base}")
    rp = load_robots(session, base)
    delay = max(delay, rp.crawl_delay(USER_AGENT) or 0)

    def allowed(u: str) -> bool:
        p = urlparse(u)
        if p.scheme not in ("http", "https") or p.netloc.lower() != host:
            return False
        if p.path.lower().endswith(SKIP_EXT) or SKIP_PATTERNS.search(p.path + ("?" + p.query if p.query else "")):
            return False
        return rp.can_fetch(USER_AGENT, u)

    queue = deque([base])
    seeds = sitemap_urls(session, base, host)
    print(f"   sitemap: {len(seeds)} URL(s)")
    queue.extend(seeds)

    seen: set[str] = set()
    pdf_seen: set[str] = set()
    pdf_queue: list[str] = []
    content_hashes: set[str] = set()
    manifest = {"site": base, "pages": [], "pdfs": [], "skipped": 0, "errors": 0}

    while queue and len(manifest["pages"]) < max_pages:
        url = norm_url(queue.popleft())
        if url in seen:
            continue
        seen.add(url)
        if not allowed(url):
            manifest["skipped"] += 1
            continue
        try:
            r = session.get(url, timeout=30)
            time.sleep(delay)
        except requests.RequestException as e:
            print(f"   ❌ {url}: {e}")
            manifest["errors"] += 1
            continue
        ctype = r.headers.get("Content-Type", "")
        if r.status_code != 200:
            print(f"   ⚠️ {r.status_code} {url}")
            manifest["errors"] += 1
            continue
        final = norm_url(r.url)
        if urlparse(final).netloc.lower() != host:
            continue
        if "pdf" in ctype:
            if final not in pdf_seen:
                pdf_seen.add(final)
                pdf_queue.append(final)
            continue
        if "html" not in ctype:
            continue

        title, text, links, pdfs = clean_html(r.text, final)
        for l in links:
            nl = norm_url(l)
            if nl not in seen:
                queue.append(nl)
        for p in pdfs:
            np_ = norm_url(p)
            if urlparse(np_).netloc.lower() == host and np_ not in pdf_seen:
                pdf_seen.add(np_)
                pdf_queue.append(np_)

        h = hashlib.md5(text.encode("utf-8")).hexdigest()
        if len(text) < 80 or h in content_hashes:
            continue
        content_hashes.add(h)
        path = write_page(out_dir, final, title, text)
        manifest["pages"].append({"url": final, "title": title, "file": path, "chars": len(text)})
        print(f"   ✅ [{len(manifest['pages'])}/{max_pages}] {final} ({len(text)} chars)")

    if include_pdfs:
        print(f"   📄 {len(pdf_queue)} PDF link(s) found")
        for url in pdf_queue:
            if not rp.can_fetch(USER_AGENT, url):
                continue
            try:
                r = session.get(url, timeout=60, stream=True)
                size = int(r.headers.get("Content-Length") or 0)
                if size and size > max_pdf_mb * 1024 * 1024:
                    print(f"   ⏭️ PDF too large ({size // 1024} KB): {url}")
                    r.close()
                    continue
                content = r.content
                time.sleep(delay)
            except requests.RequestException as e:
                print(f"   ❌ PDF {url}: {e}")
                continue
            text = pdf_text(content)
            if len(text) < 80:
                continue
            title = os.path.basename(urlparse(url).path)
            path = write_page(out_dir, url, title, text, kind="pdf")
            manifest["pdfs"].append({"url": url, "file": path, "chars": len(text)})
            print(f"   ✅ PDF {url} ({len(text)} chars)")
    elif pdf_queue:
        print(f"   ℹ️ {len(pdf_queue)} PDF link(s) found; rerun with --pdfs to include them")

    with open(os.path.join(out_dir, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"   📦 Saved {len(manifest['pages'])} page(s), {len(manifest['pdfs'])} PDF(s) to {out_dir}")
    return manifest


def main() -> int:
    ap = argparse.ArgumentParser(description="Scrape websites into data/web_scraped for RAG.")
    ap.add_argument("--site", action="append", help="Site URL (repeatable). Default: both Khelo India sites.")
    ap.add_argument("--max-pages", type=int, default=300, help="Max HTML pages per site (default 300)")
    ap.add_argument("--delay", type=float, default=1.5, help="Seconds between requests (default 1.5)")
    ap.add_argument("--pdfs", action="store_true", help="Also download linked PDFs and extract their text")
    ap.add_argument("--max-pdf-mb", type=float, default=15, help="Skip PDFs larger than this (default 15 MB)")
    args = ap.parse_args()

    sites = args.site or DEFAULT_SITES
    total = 0
    for s in sites:
        try:
            m = crawl(s, args.max_pages, args.delay, args.pdfs, args.max_pdf_mb)
            total += len(m["pages"]) + len(m["pdfs"])
        except Exception as e:
            print(f"❌ Failed on {s}: {e}")
    print(f"\n🏁 Done. {total} document(s) written under {OUT_ROOT}")
    print("Next: python ingest_full_gemini.py --bot-id khelo_india")
    return 0 if total else 1


if __name__ == "__main__":
    sys.exit(main())
