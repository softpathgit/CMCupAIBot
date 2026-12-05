import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

def verify_connection():
    qdrant_url = os.getenv("QDRANT_URL")
    print(f"Checking connection to: {qdrant_url}")
    
    try:
        client = QdrantClient(url=qdrant_url)
        collections = client.get_collections()
        print("✅ Successfully connected to Qdrant Server!")
        print(f"📚 Existing Collections: {collections}")
        
        # Create a dummy collection to test write capability
        collection_name = "test_connection_db"
        from qdrant_client.models import VectorParams, Distance
        
        print(f"🧪 Creating test collection: {collection_name}")
        client.recreate_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=4, distance=Distance.COSINE),
        )
        print("✅ Test collection created successfully.")
        
        client.delete_collection(collection_name)
        print("✅ Test collection deleted.")
        
    except Exception as e:
        print(f"❌ Connection Failed: {e}")

if __name__ == "__main__":
    verify_connection()
