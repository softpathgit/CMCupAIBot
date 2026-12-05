#!/usr/bin/env python3
"""
Emit a Mermaid diagram of GLOBAL_NAV_MAP edges (menu / state_prompt targets).
Run from repo root: python scripts/generate_nav_diagram.py
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from bots.menu_maps import GLOBAL_NAV_MAP  # noqa: E402


def _label(k: str) -> str:
    return k.replace(".", "_").replace("/", "_")


def main() -> None:
    lines = ["flowchart LR", '  subgraph nav ["GLOBAL_NAV_MAP (lowercase keys)"]']
    for key, spec in sorted(GLOBAL_NAV_MAP.items()):
        t = spec.get("type")
        if t == "menu":
            tgt = spec.get("target", "?")
            lines.append(f'    {_label(key)}["{key}"] --> {_label(tgt)}["{tgt}"]')
        elif t == "state_prompt":
            tgt = spec.get("target", "?")
            lines.append(f'    {_label(key)}["{key}"] --> {_label(tgt)}["{tgt}"]')
        elif t == "menu_with_state":
            st = spec.get("state", "?")
            lines.append(f'    {_label(key)}["{key}"] --> {_label(st)}["{st}"]')
    lines.append("  end")
    out = "\n".join(lines)
    print(out)
    out_path = os.path.join(ROOT, "project_docs", "generated_nav_mermaid.md")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("# Auto-generated from bots.menu_maps.GLOBAL_NAV_MAP\n\n```mermaid\n")
        f.write(out)
        f.write("\n```\n")
    print(f"\nWrote {out_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
