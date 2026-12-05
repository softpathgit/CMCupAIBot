from rag.data_store import get_datastore
import pandas as pd

ds = get_datastore()
if not ds.initialized: ds.init_db()

print("--- Users Role Counts ---")
q = "SELECT role_id, COUNT(*) as count FROM users GROUP BY role_id"
df = ds.query(q)
print(df.to_string())

print("\n--- Inspecting tb_district_officers ---")
q2 = "SELECT * FROM tb_district_officers LIMIT 5"
df2 = ds.query(q2)
print(df2.to_string())
