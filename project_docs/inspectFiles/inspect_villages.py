
import sys
import os
from rag.data_store import get_datastore

def inspect_villages():
    ds = get_datastore()
    ds.init_db()
    
    print("\n🔹 Inspecting villagemaster...")
    cursor = ds.conn.cursor()
    
    # 1. Check Columns
    cursor.execute("PRAGMA table_info(villagemaster)")
    cols = cursor.fetchall()
    print("Columns:", [c[1] for c in cols])
    
    # 2. Check Sample Data (First 5)
    query = "SELECT * FROM villagemaster LIMIT 5"
    df = ds.query(query)
    print("\nSample Data:")
    print(df.to_string())
    
    # 3. Check for 'Arli-B' specifically
    print("\nChecking for 'Arli-B' content...")
    q = "SELECT villagename FROM villagemaster WHERE LOWER(villagename) LIKE '%arli%'"
    try:
        df_arli = ds.query(q)
        if not df_arli.empty:
            for v_name in df_arli['villagename']:
                 print(f"Found: '{v_name}' | Repr: {repr(v_name)}")
    except Exception as e:
        print(f"Query failed: {e}")

if __name__ == "__main__":
    inspect_villages()
