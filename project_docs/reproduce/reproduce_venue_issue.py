import asyncio
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from api.main import process_user_query, SESSION_STATE, STATE_WAIT_VENUE_MANDAL
from rag.data_store import get_datastore

async def reproduce():
    session_id = "test_session_mandal_issue"
    mandal_name = "Alwal"
    
    # Force state
    SESSION_STATE[session_id] = STATE_WAIT_VENUE_MANDAL
    
    print(f"--- Reproducing Issue for Mandal: {mandal_name} ---")
    response = await process_user_query(mandal_name, session_id=session_id)
    print("\nResponse Text:")
    print(response['text'])
    
    if "Name: N/A" in response['text'] and "Assembly Constituency Officer Details" in response['text']:
        print("\n❌ ISSUE REPRODUCED: Assembly Officer details are N/A")
    else:
        print("\n✅ ISSUE NOT REPRODUCED (or different output format)")

    # --- DEBUGGING DATA ---
    print("\n--- DEBUGGING DATA ---")
    ds = get_datastore()
    if not ds.initialized: ds.init_db()
    
    # 1. Check Mandal Entry
    print(f"Checking 'mandalmaster' for '{mandal_name}'...")
    q_m = "SELECT * FROM mandalmaster WHERE TRIM(LOWER(mandalname)) = ?"
    df_m = ds.query(q_m, (mandal_name.lower(),))
    if df_m.empty:
        print("Mandal not found.")
    else:
        rec = df_m.iloc[0]
        print(f"Mandal Found: ID={rec.get('id')}, Name={rec.get('mandalname')}, AC_Name='{rec.get('ac_name')}'")
        ac_name = rec.get('ac_name')
        
        if ac_name:
            # 2. Check Assembly Entry
            print(f"Checking 'tb_assembly' for AC Name '{ac_name}'...")
            q_ac = "SELECT * FROM tb_assembly WHERE TRIM(LOWER(ac_name)) = ?"
            df_ac = ds.query(q_ac, (ac_name.strip().lower(),))
            
            if df_ac.empty:
                print(f"❌ Assembly '{ac_name}' NOT FOUND in tb_assembly.")
            else:
                ac_rec = df_ac.iloc[0]
                ass_id = ac_rec.get('id')
                print(f"Assembly Found: ID={ass_id}, Name={ac_rec.get('ac_name')}")
                
                # 3. Check Users for this Assembly ID
                # _get_user_officer uses role_id=10 and filter_col='assembly_id'
                print(f"Checking 'users' for role_id=10 and assembly_id={ass_id}...")
                q_u = f"SELECT * FROM users WHERE role_id = '10' AND assembly_id = '{ass_id}'" # Simplified check
                df_u = ds.query(q_u)
                if df_u.empty:
                    print("❌ No User found with role_id=10 and this assembly_id.")
                    
                    # Debug: List columns of users table to ensure assembly_id exists
                    print("Users table columns:", df_u.columns.tolist() if hasattr(df_u, 'columns') else "Unknown")
                    q_cols = "PRAGMA table_info(users)"
                    df_cols = ds.query(q_cols)
                    print("Users Columns:", df_cols['name'].tolist() if not df_cols.empty else "N/A")

                else:
                    print("User Found:", df_u.iloc[0].to_dict())

if __name__ == "__main__":
    asyncio.run(reproduce())
