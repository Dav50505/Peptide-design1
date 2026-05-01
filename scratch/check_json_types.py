import json

with open('src/data/products.json', 'r') as f:
    data = json.load(f)

for i, p in enumerate(data):
    for k, v in p.items():
        if v is not None and not isinstance(v, (str, int, float)):
            print(f"Product {i} (id {p.get('id')}, name {p.get('name')}) has {k}: {type(v)}")
