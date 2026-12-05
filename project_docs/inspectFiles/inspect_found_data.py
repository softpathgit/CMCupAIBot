import pandas as pd
import os

files_to_check = [
    "data/csvs/tb_assembly.csv",
    "data/csvs/mandalmaster.csv",
    "data/csvs/clustermaster.csv",
    "data/csvs/tb_events.csv"
]

for fpath in files_to_check:
    print(f"--- ANALYZING: {fpath} ---")
    if os.path.exists(fpath):
        try:
            df = pd.read_csv(fpath)
            print(f"Rows: {len(df)}")
            print(f"Columns: {df.columns.tolist()}")
            print(df.head(2).to_markdown(index=False))
        except Exception as e:
            print(f"Error reading {fpath}: {e}")
    else:
        print("File not found.")
    print("\n")
