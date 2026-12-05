
import sys
import os

# Setup Path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.append(project_root)

from rag.venue_search import search_cluster_venue
from rag.data_store import get_datastore

def test_venue_flow():
    print("🧪 Testing Venue Flow Logic...")
    
    # 1. Initialize DB
    ds = get_datastore()
    ds.init_db() # Should load existing SQLite if available
    
    # 2. Test Cases
    # Use a known village from inspection earlier? "Allikori"
    
    village = "Arli-B"
    print(f"\n🔎 Searching for Village: {village}")
    result = search_cluster_venue(village)
    print("--- Result ---")
    print(result)
    print("--------------")

    # Verify if it contains expected keywords
    if "Gram Panchayat" in result and "Mandal Officer Details" in result:
        print("✅ PASS: Output format looks correct.")
    else:
        print("❌ FAIL: Output format mismatch.")

    # Test Invalid
    print(f"\n🔎 Searching for Invalid Village: XYZ123")
    res_inv = search_cluster_venue("XYZ123")
    print("--- Result ---")
    print(res_inv)

if __name__ == "__main__":
    test_venue_flow()
