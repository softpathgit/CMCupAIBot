# Project Handover Documentation: CMCUP-AIBOTS

**Project Name:** CMCUP-AIBOTS (CM Cup Sports Tournament Chatbot)
**Version:** 1.0.0
**Last Updated:** January 2026

## 1. Project Overview
This project is an advanced **AI-powered Chatbot** designed for the **CM Cup Sports Tournament**. It serves as a comprehensive inquiry system for players, officials, and the public.
Key capabilities include:
- **Multilingual Support:** Fluent in English, Hindi, and Telugu.
- **Hybrid RAG Logic:** Combines **SQL-like precise lookups** (for player status, schedules) with **Vector Search (RAG)** for general tournament rules and FAQs.
- **Menu-Driven Interface:** A state-machine based menu system for easy navigation via WhatsApp or Web.

## 2. System Architecture

The system follows a modular architecture:

### **Backend (FastAPI)**
- **Entry Point:** `api/main.py`
- **Framework:** FastAPI (Python)
- **Role:** Handles all API requests (`/ask`, `/whatsappchat`), manages session state, and routes queries to the appropriate engine (SQL vs RAG).

### **Data Layer**
- **Structured Data:** Stored in `data/csvs/` and loaded into in-memory/SQLite via `rag/data_store.py`. Used for precise queries (e.g., "Status of player 9848012345").
- **Vector Database:** **Qdrant** (local storage in `data/qdrant_db/`). Used for semantic search on rules, guidelines, and FAQs.
- **Ingestion Pipeline:** `process_sql_data.py` converting Excel/CSV -> Markdown -> Embeddings.

### **AI Engine**
- **Orchestration:** **LiteLLM** (in `rag/chain.py`) manages model calls.
- **Embeddings:** Google Gemini (primary) or OpenAI (fallback).
- **LLM:** GPT-4o-mini / Gemini Pro for natural language synthesis.

### **Frontend**
- **Web UI:** `chatbot_ui.html` provides a clean chat interface interacting with the API.
- **WhatsApp Integration:** The API supports WhatsApp webhook payloads structure (Meta API).

## 3. Key Features & Modules

### **A. Player Status & Registration**
- **Logic:** Direct lookup in `view_player_unified` (SQL view).
- **Trigger:** 10-digit phone number or "SATGCMC-..." acknowledgment ID.
- **Privacy:** Returns redacted or specific info to verify registration status.

### **B. Venue & Officer Search**
- **Hierarchical Search:** Supports State -> District -> Assembly -> Mandal -> Cluster levels.
- **Files:** `rag/venue_search.py`, `rag/location_search.py`.
- **Data Source:** Mapped from `data/new data/` files (Mandal Incharges, etc.).

### **C. Multilingual Translation**
- **Module:** `rag/translations.py`
- **Mechanism:** A centralized dictionary of UI strings. The `api/main.py` dynamically fetches strings based on `session_id` language preference.

## 4. Work in Progress (Production Strategy)

> [!IMPORTANT]
> The following items were in the planning/development phase during handover:

1.  **PostgreSQL Migration**:
    *   *Current State*: SQLite/In-Memory Pandas.
    *   *Goal*: Move `tb_player_details`, `tb_fixtures` to a hosted PostgreSQL instance (e.g., Supabase/Render PG) for persistence and scalability.
    *   *Status*: Strategy defined, implementation pending.

2.  **Secret Management**:
    *   *Current State*: `.env` file.
    *   *Goal*: Move API keys (Google, OpenAI) to a cloud Secret Manager (e.g., AWS Secrets Manager or Render Environment Groups).

3.  **Celery Workers**:
    *   *Current State*: Synchronous ingestion scripts (`ingest_full_gemini.py`).
    *   *Goal*: Asynchronous file processing queue using Celery + Redis to handle large uploads without blocking the API.

## 5. Repository Structure

```plaintext
rag-chatbot/
├── api/
│   └── main.py             # Core Application Logic & Routing
├── config/                 # Configuration headers
├── data/                   # Data Storage
│   ├── csvs/               # Raw Data
│   ├── new data/           # Recent updates (Incharges, Venues)
│   └── qdrant_db/          # Vector DB Storage
├── ingestion/              # Data Processing Scripts
│   ├── run_ingestion.py    # Main orchestration
│   └── embed_store.py      # Embedding logic
├── rag/                    # AI Logic Modules
│   ├── chain.py            # LiteLLM/LangChain Setup
│   ├── sql_agent.py        # Text-to-SQL Logic
│   ├── venue_search.py     # Hierarchical Venue Logic
│   └── translations.py     # Multilingual Dictionary
├── ui/                     # (Planned) Streamlit App location
├── chatbot_ui.html         # Current Frontend Entry
├── requirements.txt        # Dependencies
└── README.md               # Quick Start Guide
```

## 6. Setup & Installation

**Prerequisites:** Python 3.10+, Google API Key.

1.  **Clone & Install Dependencies:**
    ```bash
    git clone <repo>
    pip install -r requirements.txt
    ```

2.  **Environment Variables:**
    Create `.env`:
    ```env
    GOOGLE_API_KEY=AI...
    OPENAI_API_KEY=sk-...
    ```

3.  **Ingest Data:**
    ```bash
    python ingest_full_gemini.py
    ```

4.  **Run API Server:**
    ```bash
    uvicorn api.main:app --reload
    ```

5.  **Access UI:**
    Open `chatbot_ui.html` in a browser.

## 7. Troubleshooting & FAQs

*   **Error: "No Qdrant/Vector Store found"**
    *   *Fix*: Run `python ingest_full_gemini.py` to rebuild the local database.
*   **Issue: "Response is in English but I asked in Telugu"**
    *   *Fix*: Ensure `rag/translations.py` has the key. The LLM fallback usually handles auto-translation, but hardcoded menus need entries in the translation file.
*   **Deployment**: See `DEPLOYMENT_RENDER.md` for zero-config deployment to Render.com.

---
**Handover Contact:** Rishabh (Owner)
