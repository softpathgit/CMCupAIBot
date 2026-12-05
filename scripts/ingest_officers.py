
import pandas as pd
import os
import shutil
from datetime import datetime

# Paths
BASE_DIR = r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot"
USERS_CSV = os.path.join(BASE_DIR, "data", "csvs", "users.csv")
MEO_FILE = os.path.join(BASE_DIR, "data", "new data", "MEO_Details.xlsx")
DIST_OFFICERS_FILE = os.path.join(BASE_DIR, "data", "new data", "district_officers.csv")
MANDAL_MASTER = os.path.join(BASE_DIR, "data", "csvs", "mandalmaster.csv")
DISTRICT_MASTER = os.path.join(BASE_DIR, "data", "csvs", "districtmaster.csv")

def clean_name(name):
    if not isinstance(name, str):
        return ""
    return name.strip().lower()

def ingest_officers_csv():
    print("--- Ingesting Officers into users.csv ---")
    
    # 1. Load users.csv
    if not os.path.exists(USERS_CSV):
        print(f"Error: {USERS_CSV} not found.")
        return

    # Backup users.csv
    backup_path = USERS_CSV + f".bak_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    shutil.copy(USERS_CSV, backup_path)
    print(f"Backed up users.csv to {backup_path}")
    
    df_users = pd.read_csv(USERS_CSV)
    original_count = len(df_users)
    print(f"Original User Count: {original_count}")
    
    # Get max ID for auto-increment
    next_id = df_users['id'].max() + 1
    
    # 2. Load Mandals ID Map
    df_mandal_master = pd.read_csv(MANDAL_MASTER)
    mandal_map = {}
    for _, row in df_mandal_master.iterrows():
        m_name = clean_name(row['MandalName'])
        m_id = row['ID']
        mandal_map[m_name] = m_id
        
    # 3. Process MEOs
    df_meo = pd.read_excel(MEO_FILE)
    # Strip whitespace from headers
    df_meo.columns = df_meo.columns.str.strip()
    
    # NEW MAPPING based on debug output
    col_mandal = 'BLKNAME'
    col_name = 'EmployeeName'
    col_mobile = 'mobile'
    
    meo_added = 0
    meo_updated = 0
    
    # Prepare columns for new rows (matching users.csv structure)
    user_columns = df_users.columns.tolist()
    
    for _, row in df_meo.iterrows():
        raw_mandal = row.get(col_mandal)
        name = row.get(col_name)
        mobile = row.get(col_mobile)
        
        if pd.isna(raw_mandal) or pd.isna(name):
            continue
            
        m_id = mandal_map.get(clean_name(raw_mandal))
        if m_id:
            name = str(name).strip()
            # Clean mobile: remove decimals, non-digits
            mobile = str(mobile).strip().split('.')[0]
            
            # Check if user exists for this mandal (role 3)
            # We strictly check for role_id 3 and pd_mandal
            mask = (df_users['role_id'] == 3) & (df_users['pd_mandal'] == m_id)
            
            if mask.any():
                # Update existing
                df_users.loc[mask, 'name'] = name
                df_users.loc[mask, 'dyso_cont_no'] = mobile
                meo_updated += 1
            else:
                # Insert new
                new_row = {col: None for col in user_columns}
                new_row['id'] = next_id
                new_row['role_id'] = 3
                new_row['name'] = name
                new_row['dyso_cont_no'] = mobile
                new_row['pd_mandal'] = m_id
                new_row['password'] = '$2y$10$rABP6V6B7GiTMfzgY3.iBeSNg9qoiBuu.5cbtpcth20nKHY7XMb.K' # Default hash from file
                new_row['login_status'] = 1
                
                df_users = pd.concat([df_users, pd.DataFrame([new_row])], ignore_index=True)
                next_id += 1
                meo_added += 1
    
    print(f"MEOs: Added {meo_added}, Updated {meo_updated}")

    # 4. Process District Officers
    df_dist_master = pd.read_csv(DISTRICT_MASTER)
    dist_map = {}
    for _, row in df_dist_master.iterrows():
        d_name = clean_name(row['DistrictName'])
        d_id = row['DistrictNo']
        dist_map[d_name] = d_id
        
    df_new_dist = pd.read_csv(DIST_OFFICERS_FILE)
    dist_updated = 0
    dist_added = 0
    
    for _, row in df_new_dist.iterrows():
        raw_dist = row.get('DistrictName')
        name = row.get('name')
        mobile = row.get('dyso_cont_no')
        email = row.get('email')
        
        if pd.isna(raw_dist):
            continue
            
        d_id = dist_map.get(clean_name(raw_dist))
        if d_id:
            name = str(name).strip() if pd.notna(name) else "Unknown"
            mobile = str(mobile).strip() if pd.notna(mobile) else ""
            email = str(email).strip() if pd.notna(email) else ""
            
            # Check if user exists for this district (role 2)
            mask = (df_users['role_id'] == 2) & (df_users['dyso_dist'] == d_id)
            
            if mask.any():
                df_users.loc[mask, 'name'] = name
                df_users.loc[mask, 'dyso_cont_no'] = mobile
                df_users.loc[mask, 'email'] = email
                dist_updated += 1
            else:
                new_row = {col: None for col in user_columns}
                new_row['id'] = next_id
                new_row['role_id'] = 2
                new_row['name'] = name
                new_row['dyso_cont_no'] = mobile
                new_row['email'] = email
                new_row['dyso_dist'] = d_id
                new_row['password'] = '$2y$10$rABP6V6B7GiTMfzgY3.iBeSNg9qoiBuu.5cbtpcth20nKHY7XMb.K'
                new_row['login_status'] = 1
                
                df_users = pd.concat([df_users, pd.DataFrame([new_row])], ignore_index=True)
                next_id += 1
                dist_added += 1
                
    print(f"District Officers: Added {dist_added}, Updated {dist_updated}")
    
    # 5. Save
    df_users.to_csv(USERS_CSV, index=False)
    print(f"Saved users.csv with {len(df_users)} rows (+{len(df_users) - original_count})")

if __name__ == "__main__":
    ingest_officers_csv()
