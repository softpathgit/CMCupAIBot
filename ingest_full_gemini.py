import os
import re
import glob
import time
from langchain_community.document_loaders import TextLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from dotenv import load_dotenv

load_dotenv()

import argparse

from bots.registry import get_bot_profile

try:
    from langchain_core.documents import Document
except ImportError:
    Document = None  # type: ignore


def _regular_trainee_fee_documents(csv_dir: str) -> list:
    """
    One text chunk per (stadium, discipline) from RE CSVs for RAG (fee/age facts).
    """
    if Document is None:
        return []
    import pandas as pd

    fee_path = os.path.join(csv_dir, "re_tb_regular_fee_master.csv")
    if not os.path.exists(fee_path):
        return []
    st_path = os.path.join(csv_dir, "re_tb_stadiums.csv")
    disc_path = os.path.join(csv_dir, "re_tb_regular_disciplines.csv")
    if not os.path.exists(st_path) or not os.path.exists(disc_path):
        return []

    fee = pd.read_csv(fee_path)
    st = pd.read_csv(st_path)
    disc = pd.read_csv(disc_path)
    for df in (fee, st, disc):
        df.columns = df.columns.str.strip().str.lower()

    st = st.rename(columns={"id": "stadium_sid"})
    m = fee.merge(st, left_on="stadium_id", right_on="stadium_sid", how="left")
    disc_key = disc.rename(columns={"discipline_id": "game_id"})
    m = m.merge(
        disc_key[["stadium_id", "game_id", "game_name"]],
        on=["stadium_id", "game_id"],
        how="left",
    )
    sort_col = "id" if "id" in m.columns else m.columns[0]
    m = m.sort_values(sort_col).groupby(["stadium_id", "game_id"], as_index=False).first()

    out: list = []
    for _, r in m.iterrows():
        stadium = str(r.get("stadium_name", "") or "").strip() or f"Stadium ID {r.get('stadium_id')}"
        game = str(r.get("game_name", "") or "").strip() or f"Game ID {r.get('game_id')}"
        min_age = r.get("min_age", "")
        max_age = r.get("max_age", "")
        def _f(x) -> float:
            try:
                return float(x) if x is not None and str(x) != "nan" else 0.0
            except (TypeError, ValueError):
                return 0.0

        nu = _f(r.get("under_admin_fee")) + _f(r.get("under_monthly_fee"))
        na = _f(r.get("above_admin_fee")) + _f(r.get("above_monthly_fee"))
        eu = _f(r.get("under_monthly_fee"))
        ea = _f(r.get("above_monthly_fee"))
        body = (
            f"Regular Trainee — {game} at {stadium}.\n"
            f"Age eligibility: minimum age {min_age}, maximum age {max_age}.\n"
            f"Fees — New participant: below 14 years total (admin + monthly) ₹{nu:.0f}; "
            f"14 years and above ₹{na:.0f}. "
            f"Existing participant monthly: below 14 ₹{eu:.0f}; 14+ ₹{ea:.0f}.\n"
            f"Stadium ID: {r.get('stadium_id')}, discipline ID: {r.get('game_id')}."
        )
        out.append(
            Document(
                page_content=body,
                metadata={
                    "source": "regular_trainee_csv",
                    "stadium_id": str(r.get("stadium_id", "")),
                    "game_id": str(r.get("game_id", "")),
                },
            )
        )
    return out


# --- CONFIGURATION ---
parser = argparse.ArgumentParser(description="Ingest data into Qdrant for RAG.")
parser.add_argument("--test", action="store_true", help="Enable test mode (limited data)")
parser.add_argument("--max-files", type=int, default=None, help="Max files to process per directory")
parser.add_argument("--max-chunks", type=int, default=None, help="Max chunks to ingest")
parser.add_argument(
    "--bot-id",
    default=os.getenv("INGEST_BOT_ID", "cmcup"),
    help="Bot profile id (default: cmcup). Sets default Qdrant collection from registry.",
)
parser.add_argument(
    "--collection",
    default=None,
    help="Override Qdrant collection name (otherwise taken from bot profile).",
)
parser.add_argument(
    "--no-web",
    action="store_true",
    help="Skip scraped website pages in data/web_scraped (from scripts/scrape_websites.py).",
)
args = parser.parse_args()

TEST_MODE = args.test or os.getenv("INGEST_TEST_MODE", "false").lower() == "true"
MAX_FILES_PER_DIR = args.max_files if args.max_files is not None else (2 if TEST_MODE else 999999)
MAX_CHUNKS = args.max_chunks if args.max_chunks is not None else (100 if TEST_MODE else 999999)
# ---------------------

def ingest_all():
    start_time = time.time()
    prof = get_bot_profile(args.bot_id)
    collection_name = args.collection or prof.qdrant_collection
    new_data_dir = prof.location_data_dir
    print(
        f"🚀 Starting ingestion (bot_id={prof.bot_id!r}, collection={collection_name!r}, "
        f"new_data_dir={new_data_dir!r}) TEST_MODE={TEST_MODE}"
    )
    
    docs = []
    
    # 1. Load Standard RAG QnA
    qna_path = "data/rag qna.txt"
    if os.path.exists(qna_path):
        load_start = time.time()
        print(f"📄 Loading {qna_path}...")
        loader = TextLoader(qna_path, encoding='utf-8')
        docs.extend(loader.load())
        print(f"   ✅ Loaded in {time.time() - load_start:.2f}s")
        
    # 2. Load New Data Folder (per-bot path from BotProfile.location_data_dir)
    files = glob.glob(os.path.join(new_data_dir, "*"))
    if TEST_MODE:
        files = files[:MAX_FILES_PER_DIR]
    print(f"📂 Found {len(files)} files in {new_data_dir} (Limiting to {MAX_FILES_PER_DIR} in TEST_MODE)")
    
    for file_path in files:
        load_start = time.time()
        print(f"   - Loading {file_path}...")
        try:
            if file_path.endswith(".txt"):
                loader = TextLoader(file_path, encoding='utf-8')
                docs.extend(loader.load())
            elif file_path.endswith(".xlsx") or file_path.endswith(".xls"):
                try:
                    loader = UnstructuredExcelLoader(file_path)
                    docs.extend(loader.load())
                except Exception as e:
                    print(f"     ⚠️ Excel Load Error: {e}")
            else:
                print(f"     ⚠️ Skipped unsupported file type: {file_path}")
            print(f"     ✅ Done in {time.time() - load_start:.2f}s")
        except Exception as e:
            print(f"     ❌ Failed to load {file_path}: {e}")

    # 3. Load Generated MD Files (SQL Data)
    md_dir = "data/mdFiles"
    if os.path.exists(md_dir):
        md_files = glob.glob(os.path.join(md_dir, "*.md"))
        if TEST_MODE:
            md_files = md_files[:MAX_FILES_PER_DIR]
        print(f"📂 Found {len(md_files)} markdown files in {md_dir} (Limiting to {MAX_FILES_PER_DIR} in TEST_MODE)")
        for file_path in md_files:
            load_start = time.time()
            print(f"   - Loading {file_path}...")
            try:
                # Special check for the massive players file in test mode
                if TEST_MODE and "rag_players.md" in file_path:
                    print("     ⚠️ Skipping large players file in TEST_MODE")
                    continue
                loader = TextLoader(file_path, encoding='utf-8')
                docs.extend(loader.load())
                print(f"     ✅ Done in {time.time() - load_start:.2f}s")
            except Exception as e:
                print(f"     ❌ Failed to load {file_path}: {e}")

    # 3b. Load scraped website pages (scripts/scrape_websites.py -> data/web_scraped/<host>/*.md)
    web_dir = os.getenv("WEB_SCRAPED_DIR", "data/web_scraped")
    if not args.no_web and os.path.isdir(web_dir):
        web_files = sorted(glob.glob(os.path.join(web_dir, "**", "*.md"), recursive=True))
        if TEST_MODE:
            web_files = web_files[:MAX_FILES_PER_DIR]
        print(f"🌐 Found {len(web_files)} scraped web page(s) in {web_dir}")
        web_loaded = 0
        for file_path in web_files:
            try:
                loaded = TextLoader(file_path, encoding="utf-8").load()
                for d in loaded:
                    m = re.search(r"^Source:\s*(\S+)", d.page_content[:500], re.M)
                    w = re.search(r"^Website:\s*(\S+)", d.page_content[:500], re.M)
                    d.metadata["source"] = m.group(1) if m else file_path
                    d.metadata["website"] = w.group(1) if w else ""
                    d.metadata["doc_type"] = "web_page"
                docs.extend(loaded)
                web_loaded += 1
            except Exception as e:
                print(f"     ❌ Failed to load {file_path}: {e}")
        print(f"   ✅ Loaded {web_loaded} web page(s)")

    if prof.bot_id == "regular_trainee":
        rt_docs = _regular_trainee_fee_documents(prof.csv_dir)
        if rt_docs:
            docs.extend(rt_docs)
            print(f"📌 Regular Trainee CSV snippets: {len(rt_docs)} document(s) from {prof.csv_dir!r}")

    # 4. Split
    split_start = time.time()
    print(f"✂️ Splitting {len(docs)} documents...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    
    if TEST_MODE and len(splits) > MAX_CHUNKS:
        print(f"   ⚠️ Limiting splits to {MAX_CHUNKS} in TEST_MODE (Total was {len(splits)})")
        splits = splits[:MAX_CHUNKS]
        
    print(f"   -> Created {len(splits)} chunks in {time.time() - split_start:.2f}s")
    
    # 5. Ingest
    print("🧠 Initializing Gemini Embeddings...")
    embeddings_start = time.time()
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    
    # Detect dimension dynamically
    print("   -> Detecting embedding dimension...")
    sample_vector = embeddings.embed_query("dummy")
    vector_dim = len(sample_vector)
    print(f"   -> Dimension: {vector_dim}")
    print(f"   ✅ Gemini initialized in {time.time() - embeddings_start:.2f}s")
    
    print(f"💾 Ingesting into Qdrant ({collection_name})...")
    qdrant_url = os.getenv("QDRANT_URL")
    client = None
    
    if qdrant_url:
        print(f"   -> Attempting to connect to Qdrant Server at {qdrant_url}")
        try:
            client = QdrantClient(url=qdrant_url, timeout=5)
            # Test connection
            client.get_collections()
            print("   ✅ Connected to Qdrant Server.")
        except Exception as e:
            print(f"   ⚠️ Could not connect to Qdrant Server: {e}")
            print("   -> Falling back to Local Qdrant (data/qdrant_db)")
            client = QdrantClient(path="data/qdrant_db")
    else:
        print("   -> Using Local Qdrant (data/qdrant_db)")
        client = QdrantClient(path="data/qdrant_db")
    
    # Manual Recreation
    print("   -> Recreating Collection...")
    try:
        if client.collection_exists(collection_name):
            client.delete_collection(collection_name)
            
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=vector_dim, distance=Distance.COSINE)
        )
    except Exception as e:
        print(f"   ❌ Failed to recreate collection: {e}")
        return
    
    # Add Documents with Batching
    vector_store = QdrantVectorStore(
        client=client,
        collection_name=collection_name,
        embedding=embeddings,
    )
    
    # Batching logic
    batch_size = 50
    total_chunks = len(splits)
    print(f"📦 Ingesting {total_chunks} chunks in batches of {batch_size}...")
    
    ingest_start = time.time()
    for i in range(0, total_chunks, batch_size):
        batch_start = time.time()
        batch = splits[i:i + batch_size]
        print(f"   ➡ Processing batch {i // batch_size + 1} / {(total_chunks + batch_size - 1) // batch_size} ({len(batch)} chunks)...")
        
        try:
            vector_store.add_documents(documents=batch)
            print(f"     ✅ Batch done in {time.time() - batch_start:.2f}s")
            # Gentle pacing to avoid rate limits if any
            if not TEST_MODE:
                time.sleep(0.5)
        except Exception as e:
            print(f"     ❌ Error processing batch {i // batch_size + 1}: {e}")
            
    print(f"✅ Ingestion Phase Complete in {time.time() - ingest_start:.2f}s")
    print(f"🏁 Total Execution Time: {time.time() - start_time:.2f}s")

if __name__ == "__main__":
    ingest_all()

