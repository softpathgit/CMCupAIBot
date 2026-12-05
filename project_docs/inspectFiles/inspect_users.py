from rag.data_store import get_datastore
import pandas as pd

ds = get_datastore()
if not ds.initialized: ds.init_db()

print("--- Inspecting Users with role_id=10 ---")
q = "SELECT * FROM users WHERE role_id = '10' LIMIT 5"
df = ds.query(q)

if df.empty:
    print("No users with role_id=10 found.")
else:
    print(df.to_string())
    print("\nColumns:", df.columns.tolist())
    
print("\n--- Checking for ANY user with assembly_id=5 ---")
q2 = "SELECT * FROM users WHERE assembly_id = '5' LIMIT 5"
df2 = ds.query(q2)
if df2.empty:
    print("No users with assembly_id=5 found.")
else:
    print(df2.to_string())
