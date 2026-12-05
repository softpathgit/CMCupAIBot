import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

def verify_count():
    qdrant_url = os.getenv("QDRANT_URL")
    print(f"Connecting to: {qdrant_url}")
    client = QdrantClient(url=qdrant_url)
    
    collection_name = "rag_knowledge_base_gemini"
    
    if client.collection_exists(collection_name):
        count_result = client.count(collection_name=collection_name)
        print(f"✅ Collection '{collection_name}' exists.")
        print(f"📊 Total Vectors: {count_result.count}")
    else:
        print(f"❌ Collection '{collection_name}' NOT found.")

if __name__ == "__main__":
    verify_count()
