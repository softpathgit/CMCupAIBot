
import pandas as pd
import os

BASE_DIR = r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot\data\csvs"
NEW_DATA_DIR = r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot\data\new data"

def load_csv(filename):
    path = os.path.join(BASE_DIR, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

def check_coverage():
    users = load_csv("users.csv")
    mandal_master = load_csv("mandalmaster.csv")
    assembly_train = load_csv("tb_assembly.csv")
    district_master = load_csv("districtmaster.csv")
    cluster_master = load_csv("clustermaster.csv")

    print("--- User Role Counts ---")
    print(users['role_id'].value_counts())
    
    print("\n--- Mandal Coverage ---")
    if mandal_master is not None:
        total_mandals = len(mandal_master)
        # Role ID 3 is Mandal Officer
        mandal_officers = users[users['role_id'] == 3]
        mapped_mandals = mandal_officers['pd_mandal'].nunique()
        print(f"Total Mandals: {total_mandals}")
        print(f"Mandals with Officer (Role 3): {mapped_mandals}")
        print(f"Missing Mandals: {total_mandals - mapped_mandals}")
    
    print("\n--- Assembly Coverage ---")
    if assembly_train is not None:
        total_assemblies = len(assembly_train)
        # Role ID 10 is Assembly Officer
        assembly_officers = users[users['role_id'] == 10]
        mapped_assemblies = assembly_officers['assembly_id'].nunique()
        print(f"Total Assemblies: {total_assemblies}")
        print(f"Assemblies with Officer (Role 10): {mapped_assemblies}")
        print(f"Missing Assemblies: {total_assemblies - mapped_assemblies}")

    print("\n--- District Coverage ---")
    if district_master is not None:
        total_districts = len(district_master)
        # Role ID 2 is District Officer
        district_officers = users[users['role_id'] == 2]
        mapped_districts = district_officers['dyso_dist'].nunique()
        print(f"Total Districts: {total_districts}")
        print(f"Districts with Officer (Role 2): {mapped_districts}")
        print(f"Missing Districts: {total_districts - mapped_districts}")

    print("\n--- Venue Column Check ---")
    for name, df in [("mandalmaster", mandal_master), ("tb_assembly", assembly_train), ("districtmaster", district_master)]:
        if df is not None:
            cols = [c for c in df.columns if 'venue' in c.lower() or 'stadium' in c.lower() or 'ground' in c.lower()]
            print(f"{name}: Venue-like columns: {cols}")

if __name__ == "__main__":
    check_coverage()
