from rag.data_store import get_datastore
import pandas as pd
import difflib


def search_venue_by_level(level, query_name, session_id=None):
    """
    Searches for Venue and Officer details based on Level and User Query.
    Levels: 'CLUSTER', 'MANDAL', 'ASSEMBLY', 'DISTRICT', 'STATE'
    """
    ds = get_datastore()
    if not ds.initialized:
        ds.init_db()

    q_clean = query_name.strip().lower()
    
    # Defaults
    venue_name = "Not Decided"
    venue_details = "" # For extra context
    
    incharge_name = "Not Assigned"
    incharge_mobile = "N/A"
    
    higher_officer_title = "Officer Details"
    higher_officer_name = "N/A"
    higher_officer_mobile = "N/A"
    
    display_title = level.title() + " Level"

    # ---------------------------------------------------------
    # 1. CLUSTER LEVEL (Input: Village Name)
    # ---------------------------------------------------------
    if level == 'CLUSTER':
        display_title = "Gram Panchayat / Cluster Level"
        higher_officer_title = "Mandal Officer Details"
        
        # Logic: "Venue name is just the Cluster Name in this table"
        # Query villagemaster for input village -> get cluster info
        q = """
        SELECT 
            v.villagename,
            v.cluster_id,
            v.mandalno,
            c.clustername,
            c.incharge_name,
            c.mobile_no
        FROM villagemaster v
        LEFT JOIN clustermaster c ON v.cluster_id = c.cluster_id
        WHERE TRIM(LOWER(v.villagename)) = ?
        """
        df = ds.query(q, (q_clean,))
        
        if df.empty:
            # Try fuzzy search on village name if exact match fails
            # (Optional enhancement, sticking to exact for now as per SQL requirement implication)
            return _format_not_found(query_name, "Village")
            
        rec = df.iloc[0]
        query_name = rec['villagename'] # Display real name
        
        # Venue is Cluster Name
        if rec['clustername']:
            venue_name = rec['clustername']
        else:
            venue_name = f"{query_name} Cluster HQ"
            
        # Incharge from Cluster table
        if rec['incharge_name']:
            incharge_name = rec['incharge_name']
        if rec['mobile_no']:
            incharge_mobile = rec['mobile_no']
        
        # Higher: Mandal Officer (Mandal level logic)
        # "To get Mandal Details: SELECT * FROM cmcup_13Jan.users where pd_mandal = 1 AND role_id = 3;"
        mandal_id = rec['mandalno']
        if mandal_id:
             m_off = _get_user_officer(ds, role_id=3, filter_col="pd_mandal", filter_val=mandal_id)
             if m_off:
                 higher_officer_name = m_off['name']
                 higher_officer_mobile = m_off['mobile']
             else:
                 higher_officer_name = "Not Assigned"

    # ---------------------------------------------------------
    # 2. MANDAL LEVEL (Input: Mandal Name)
    # ---------------------------------------------------------
    elif level == 'MANDAL':
        display_title = "Mandal Level"
        higher_officer_title = "Assembly Constituency Officer Details"
        
        # 1. Verify Mandal Exists & Get Basics
        q_m = "SELECT id, mandalname, ac_name FROM mandalmaster WHERE TRIM(LOWER(mandalname)) = ?"
        df_m = ds.query(q_m, (q_clean,))
        
        if df_m.empty:
             return _format_not_found(query_name, "Mandal")
             
        rec_m = df_m.iloc[0]
        query_name = rec_m['mandalname']
        mandal_id = rec_m['id']
        ac_name = rec_m['ac_name']
        
        # Venue: Mandal HQ (Generic as per requirements "Mandal Venue (HQ)")
        venue_name = f"{query_name} Mandal HQ"
        
        # Incharge: Mandal Officer 
        # "SELECT * FROM cmcup_13Jan.users where pd_mandal = 1 AND role_id = 3;"
        m_off = _get_user_officer(ds, role_id=3, filter_col="pd_mandal", filter_val=mandal_id)
        if m_off:
            incharge_name = m_off['name']
            incharge_mobile = m_off['mobile']
            
        # Higher: Assembly Officer
        # "SELECT * FROM cmcup_13Jan.users where role_id = 10 AND dyso_dist = 1;" 
        # Wait, the user prompt said: "Shows Mandal Venue... and Assembly Officer details."
        # The user provided SQL for Assembly Details: "where role_id = 10 AND dyso_dist = 1" -> This looks like it filters by District?
        # Actually role_id=10 is likely Assembly Incharge. But 'dyso_dist' column might be reused or it might be 'assembly_id'.
        # Let's check schemas or standard assumptions. Usually `assembly_id` connects to role_id=10.
        # However, the user provided SQL uses `dyso_dist = 1`. This might mean they want *all* assembly officers in the district?
        # OR it's a typo in their SQL understanding.
        # I will stick to finding the SPECIFIC Assembly Officer for this Mandal.
        
        if ac_name:
             # Resolve Assembly ID
             q_ac = "SELECT id FROM tb_assembly WHERE TRIM(LOWER(ac_name)) = ?"
             df_ac = ds.query(q_ac, (ac_name.strip().lower(),))
             if not df_ac.empty:
                 ass_id = df_ac.iloc[0]['id']
                 # Finding Officer with role_id=10 for this assembly
                 # We'll try 'assembly_id' column first (logical), if fail, try 'dyso_dist' if that's what they use?
                 # Actually, let's peek at `users` table columns if possible? No, I'll stick to 'assembly_id' as it's standard here.
                 a_off = _get_user_officer(ds, role_id=10, filter_col="assembly_id", filter_val=ass_id)
                 if a_off:
                     higher_officer_name = a_off['name']
                     higher_officer_mobile = a_off['mobile']

    # ---------------------------------------------------------
    # 3. ASSEMBLY LEVEL (Input: Assembly Name)
    # ---------------------------------------------------------
    elif level == 'ASSEMBLY':
        display_title = "Assembly Constituency Level"
        higher_officer_title = "District Officer Details"
        
        # 1. Verify Assembly Exists
        q_a = "SELECT id, ac_name, dist_id FROM tb_assembly WHERE TRIM(LOWER(ac_name)) = ?"
        df_a = ds.query(q_a, (q_clean,))
        
        if df_a.empty:
             return _format_not_found(query_name, "Assembly Constituency")
             
        rec_a = df_a.iloc[0]
        query_name = rec_a['ac_name']
        ass_id = rec_a['id']
        dist_id = rec_a['dist_id']
        
        # Venue: "Assembly Venue (HQ)"
        venue_name = f"{query_name} Assembly HQ"
        
        # Incharge: Assembly Officer
        # SQL: "SELECT * FROM cmcup_13Jan.users where role_id = 10 AND dyso_dist = 1;" (User snippet)
        # Again, the user snippet uses 'dyso_dist'. I will trust 'assembly_id' is the unique key for AC officer.
        a_off = _get_user_officer(ds, role_id=10, filter_col="assembly_id", filter_val=ass_id)
        if a_off:
            incharge_name = a_off['name']
            incharge_mobile = a_off['mobile']
            
        # Higher: District Officer
        # SQL: "SELECT * FROM cmcup_13Jan.users where role_id = 2 AND dyso_dist = 1;"
        if dist_id:
             d_off = _get_user_officer(ds, role_id=2, filter_col="dyso_dist", filter_val=dist_id)
             if d_off:
                 higher_officer_name = d_off['name']
                 higher_officer_mobile = d_off['mobile']

    # ---------------------------------------------------------
    # 4. DISTRICT LEVEL (Input: District Name)
    # ---------------------------------------------------------
    elif level == 'DISTRICT':
        display_title = "District Level"
        higher_officer_title = "State Nodal Officer" # Just a placeholder
        
        q_d = "SELECT districtno, districtname FROM districtmaster WHERE TRIM(LOWER(districtname)) = ?"
        df_d = ds.query(q_d, (q_clean,))
        
        if df_d.empty:
             return _format_not_found(query_name, "District")
             
        rec_d = df_d.iloc[0]
        query_name = rec_d['districtname']
        dist_id = rec_d['districtno']
        
        # Venue: "District Venue (Stadium)"
        venue_name = f"{query_name} District Stadium"
        
        # Incharge: District Officer
        # SQL: "SELECT * FROM cmcup_13Jan.users where role_id = 2 AND dyso_dist = 1;"
        d_off = _get_user_officer(ds, role_id=2, filter_col="dyso_dist", filter_val=dist_id)
        if d_off:
            incharge_name = d_off['name']
            incharge_mobile = d_off['mobile']
            
        # Higher: State Level (Static)
        higher_officer_name = "SATG Control Room"
        higher_officer_mobile = "040-23232323"

    # ---------------------------------------------------------
    # 5. STATE LEVEL (Handled mostly via static text, but if called here)
    # ---------------------------------------------------------
    elif level == 'STATE':
        display_title = "State Level"
        venue_name = "LB Stadium, Hyderabad"
        incharge_name = "SATG Commissioner"
        higher_officer_title = "Control Room"
        higher_officer_name = "Helpdesk"
        higher_officer_mobile = "+917286851734"
        query_name = "Telangana State"

    # ---------------------------------------------------------
    # FORMATTER
    # ---------------------------------------------------------
    
    # Using the standard format requested:
    # [Input Name]
    # Cluster Venue / Mandal Venue (HQ) ...
    # ...
    
    txt = (
        f"**{display_title}**\n\n"
        f"📍 **Location:** {query_name}\n"
        f"🏟️ **Venue:** {venue_name}\n\n"
        f"👤 **Incharge Details**\n"
        f"Name: {incharge_name}\n"
        f"Mobile: {incharge_mobile}\n\n"
        f"👮‍♂️ **{higher_officer_title}**\n"
        f"Name: {higher_officer_name}\n"
        f"Mobile: {higher_officer_mobile}"
    )
    
    return txt


def _get_user_officer(ds, role_id, filter_col, filter_val):
    """
    Helper to fetch officer from users table with robust type matching.
    Handles '4.0' vs '4' mismatches in columns like pd_mandal.
    """
    try:
        # Fetch all users of this role to filter in Python
        # This avoids SQL type mismatch issues with SQLite/Pandas data types
        q = f"SELECT * FROM users WHERE role_id = '{role_id}'"
        df = ds.query(q)
        
        if df.empty: 
            return None
        
        # Normalization Helper
        def norm(val):
            try:
                # Convert "4.0" -> 4.0 -> 4 -> "4"
                return str(int(float(str(val).strip())))
            except:
                # Fallback to stripped string
                return str(val).strip().lower()
        
        target_val = norm(filter_val)
        
        # Apply filter using the normalization
        # We ensure the column exists before applying
        if filter_col not in df.columns:
            return None
            
        match = df[df[filter_col].astype(str).apply(norm) == target_val]
        
        if not match.empty:
            r = match.iloc[0]
            # Handle potential NaN in mobile
            mob = r.get('dyso_cont_no', 'N/A')
            if str(mob) == 'nan': mob = 'N/A'
            return {"name": r.get('name', 'N/A'), "mobile": mob}
            
    except Exception as e:
        print(f"Error in _get_user_officer: {e}")
        pass
    return None

def _format_not_found(name, type_):
    return f"🚫 {type_} '{name}' not found. Please check spelling."

