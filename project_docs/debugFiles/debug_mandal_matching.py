
import pandas as pd
import os

BASE_DIR = r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot"
MEO_FILE = os.path.join(BASE_DIR, "data", "new data", "MEO_Details.xlsx")
MANDAL_MASTER = os.path.join(BASE_DIR, "data", "csvs", "mandalmaster.csv")

def clean(n):
    return str(n).strip().lower()

def debug_matching():
    if not os.path.exists(MEO_FILE):
        print(f"File missing: {MEO_FILE}")
        return

    # Load MEO file
    try:
        df_meo = pd.read_excel(MEO_FILE)
        # Strip whitespace from columns
        df_meo.columns = df_meo.columns.str.strip()
        print(f"MEO Columns: {list(df_meo.columns)}")
        
        # Check if 'Mandal Name' exists now
        if 'Mandal Name' not in df_meo.columns:
            print("ERROR: 'Mandal Name' column not found.")
            # Print first row to see if header is shifted
            print("First row:", df_meo.iloc[0].to_dict())
            return
            
        meo_names = set(clean(n) for n in df_meo['Mandal Name'].dropna())
    except Exception as e:
        print(f"Error reading Excel: {e}")
        return

    # Load Master
    if not os.path.exists(MANDAL_MASTER):
        print("Mandal Master missing")
        return
        
    df_master = pd.read_csv(MANDAL_MASTER)
    master_names = set(clean(n) for n in df_master['MandalName'].dropna())
    
    print(f"\nMaster Mandals: {len(master_names)}")
    print(f"MEO Mandals: {len(meo_names)}")
    
    common = master_names.intersection(meo_names)
    print(f"Common: {len(common)}")
    
    missing = meo_names - master_names
    print(f"Missing in Master ({len(missing)}):")
    print(list(missing)[:20])
    
    reverse_missing = master_names - meo_names
    print(f"Missing in MEO ({len(reverse_missing)}):")
    print(list(reverse_missing)[:20])

if __name__ == "__main__":
    debug_matching()
