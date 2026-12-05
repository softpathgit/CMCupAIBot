from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
import os
import threading
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

# One Qdrant client and one embeddings object for the whole process.
# Local file mode (data/qdrant_db) loads the database on every new client and locks the folder,
# so creating a client per chain was slow and could fail for the second bot.
_client = None
_embeddings = None
_lock = threading.Lock()


def _get_client():
    global _client
    with _lock:
        if _client is None:
            qdrant_url = os.getenv("QDRANT_URL")
            if qdrant_url:
                try:
                    c = QdrantClient(url=qdrant_url, timeout=5)
                    c.get_collections()
                    _client = c
                except Exception:
                    _client = QdrantClient(path="data/qdrant_db")
            else:
                _client = QdrantClient(path="data/qdrant_db")
        return _client


def _get_embeddings():
    global _embeddings
    with _lock:
        if _embeddings is None:
            # MUST MATCH THE MODEL USED IN INGESTION!
            from langchain_google_genai import GoogleGenerativeAIEmbeddings
            _embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
        return _embeddings


def get_retriever(collection_name: Optional[str] = None):
    client = _get_client()
    coll = collection_name or os.getenv("RAG_COLLECTION_NAME", "rag_knowledge_base_gemini")
    if not client.collection_exists(coll):
        raise RuntimeError(f"Collection {coll} not found (run ingestion for this bot)")
    vector_store = QdrantVectorStore(
        client=client,
        collection_name=coll,
        embedding=_get_embeddings(),
    )
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 10}
    )
