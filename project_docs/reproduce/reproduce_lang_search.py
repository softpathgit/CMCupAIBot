import sys
import os

sys.path.append(os.getcwd())

from rag.location_search import search_mandal_incharge

def test_telugu_search():
    # Test Case: Telugu Input "భోరాజ్" (Bhoraj)
    # This is expected to fail currently
    query = "భోరాజ్"
    print(f"Testing Search for: {query}")
    
    result = search_mandal_incharge(query)
    
    if result:
        print("✅ Found result:", result)
    else:
        print("❌ No result found (Expected failure before fix)")

    # Test Case: English Input (Control)
    query_en = "Bhoraj" # Assuming Bhoraj exists, or a known mandal like 'Jainad' from previous file view
    print(f"\nTesting Search for: {query_en}")
    result_en = search_mandal_incharge(query_en)
    if result_en:
        print("✅ Found result (English):", result_en)
    else:
        print("❌ No result found (English)")

if __name__ == "__main__":
    test_telugu_search()
