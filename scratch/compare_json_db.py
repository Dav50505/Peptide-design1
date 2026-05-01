import json
import sqlite3

json_path = 'src/data/products.json'
db_path = 'data.db'

with open(json_path, 'r') as f:
    json_products = json.load(f)

json_slugs = set(p.get('slug') for p in json_products)

conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT slug FROM products")
db_slugs = set(row[0] for row in cur.fetchall())
conn.close()

missing_in_db = json_slugs - db_slugs
print(f"Products in JSON: {len(json_slugs)}")
print(f"Products in DB: {len(db_slugs)}")
print(f"Missing in DB: {len(missing_in_db)}")
if missing_in_db:
    print("Some missing slugs:", list(missing_in_db)[:5])
