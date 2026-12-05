
import sys
import os

# Setup Path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.append(project_root)

from rag.venue_search import search_venue_by_level
from rag.data_store import get_datastore

def test_all_levels():
    print("🧪 Testing All Levels Venue Flow...")
    ds = get_datastore()
    ds.init_db()

    # 1. Cluster Level
    # Use known village 'Arli-B'
    print("\n[1] CLUSTER LEVEL (Village: Arli-B)")
    res_c = search_venue_by_level('CLUSTER', "Arli-B")
    print(res_c)
    
    # 2. Mandal Level
    # Use known mandal 'Adilabad Rural' (from previous output)
    print("\n[2] MANDAL LEVEL (Mandal: Adilabad Rural)")
    res_m = search_venue_by_level('MANDAL', "Adilabad Rural")
    print(res_m)

    # 3. District Level
    # Use known district 'Adilabad'
    print("\n[3] DISTRICT LEVEL (District: Adilabad)")
    res_d = search_venue_by_level('DISTRICT', "Adilabad")
    print(res_d)

    # 4. Assembly Level
    # Use known assembly 'Adilabad' or 'Boath' (from earlier file inspection)
    print("\n[4] ASSEMBLY LEVEL (Assembly: Adilabad)")
    res_a = search_venue_by_level('ASSEMBLY', "Adilabad")
    print(res_a)

if __name__ == "__main__":
    test_all_levels()
