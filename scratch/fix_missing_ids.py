import json

data_path = 'src/data/products.json'
with open(data_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Find max ID
ids = [p.get('id') for p in data if p.get('id') is not None]
next_id = max(ids) + 1 if ids else 1

updated = False
for p in data:
    if p.get('id') is None:
        p['id'] = next_id
        print(f"Assigned ID {next_id} to {p.get('name')}")
        next_id += 1
        updated = True

if updated:
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Updated products.json with missing IDs.")
else:
    print("No missing IDs found.")
