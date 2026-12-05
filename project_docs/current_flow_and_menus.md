# Current request flow (reference)

This document mirrors the live router in `api/main.py` without replacing it as the source of truth.

## High-level pipeline

1. **Session** — `SESSION_STATE[session_id]` holds the current menu or wait-state; `SESSION_DATA[session_id]` holds `language`, `bot_id`, `bot_main_menu`, and short-lived navigation hints (`nav_back_override`, `player_status_return_menu`).
2. **Bot context** — Each request runs under `rag.bot_context.bot_context(bot_id)` so SQLite (`rag/data_store.py`) and officer file paths (`rag/bot_paths.location_data_path`) resolve per bot profile (`bots/registry.py` → `BotProfile`).
3. **Router** — Global commands → **Back** (`bots/menu_maps.resolve_parent_for_back`) → **global nav** (`lookup_nav`, merged CM Cup + Regular Trainee maps) → digit menus → wait-state handlers (phone, venue tiers, SQL, file search) → interceptors → **SQL agent** → **RAG** (`get_or_init_rag_chain(session_id)` uses that session’s `qdrant_collection` + `prompt_key`).

## Multi-bot configuration

| Field | Where | Notes |
|--------|--------|--------|
| `bot_id` | `SESSION_DATA["bot_id"]` | Set by `bot_cmcup` / `bot_regular` or `ChatRequest.bot_id`. Defaults to `cmcup`. |
| CSV / SQLite pack | `BotProfile.csv_dir` | Per-bot in-memory DB in `get_datastore()`. |
| Officer / text files | `BotProfile.location_data_dir` | Used by `location_data_path()`. |
| Qdrant collection | `BotProfile.qdrant_collection` | Overridable via `RAG_COLLECTION_*` env vars in `bots/registry.py`. |
| LLM system prompt variant | `BotProfile.prompt_key` | `satg_default` vs `regular_trainee` in `rag/llm_manager.py`. |

## Navigation maps

- **CM Cup entries** — `bots/cmcup_menus.py` (`CMCUP_NAV`, `CMCUP_PARENT_MAP`).
- **Regular Trainee entries** — `bots/rt_menus.py` (`RT_NAV`, `RT_PARENT_MAP`).
- **Merged lookup** — `bots/menu_maps.py`: keys are **lowercase**; `lookup_nav(raw_query)` supports mixed-case button payloads.

## Diagram (regenerate)

```bash
python scripts/generate_nav_diagram.py
```

Output: `project_docs/generated_nav_mermaid.md` (Mermaid graph of `GLOBAL_NAV_MAP` edges).

## Docker / ingest

- **API** uses **Qdrant** + optional `RAG_COLLECTION_NAME` for retriever defaults; it does **not** use Postgres or Redis in Python code today.
- **Per-bot ingest**: `Makefile` targets `ingest-cmcup` / `ingest-regular`, or `docker compose --profile ingest run --rm ingest` (see `docker-compose.yml`).
