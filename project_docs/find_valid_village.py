
from rag.data_store import get_datastore

ds = get_datastore()
ds.init_db()

print("\n🔹 Fetching first 5 villages:")
df = ds.query("SELECT villagename FROM villagemaster LIMIT 5")
print(df)
