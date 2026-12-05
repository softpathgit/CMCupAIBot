
import pandas as pd
import sqlite3
import os
import sys

# Ensure project root is in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.append(project_root)

from rag.data_store import get_datastore

def ingest_users():
    print("[*] Starting Users Ingestion...")
    
    # Path to the source CSV
    csv_path = "data/new data/users (1).csv"
    
    if not os.path.exists(csv_path):
        print(f"[!] User data file not found at: {csv_path}")
        return

    try:
        # Load CSV
        # Reading specifically the columns we need based on user request + schema check
        # role_id, dyso_dist, pd_mandal, name, dyso_cont_no (mobile), etc.
        df = pd.read_csv(csv_path)
        
        # Normalize columns
        df.columns = df.columns.str.strip().str.lower()
        
        # Initialize DataStore to get connection
        ds = get_datastore()
        if not ds.initialized:
            ds.init_db()
            
        # Write to 'users' table
        # We replace the table to ensure fresh data
        df.to_sql("users", ds.conn, if_exists="replace", index=False)
        
        # Create Indices for performance
        indices = ["role_id", "pd_mandal", "dyso_dist", "pd_dist"]
        for col in indices:
            try:
                if col in df.columns:
                    ds.conn.execute(f"CREATE INDEX idx_users_{col} ON users({col})")
            except Exception as e:
                print(f"   [!] Index error for {col}: {e}")
                
        print(f"[OK] Ingested {len(df)} users into 'users' table.")
        
    except Exception as e:
        print(f"[!] Error ingesting users: {e}")

if __name__ == "__main__":
    ingest_users()
