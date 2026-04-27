import json

products_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(products_path, 'r') as f:
    products = json.load(f)

for i, p in enumerate(products):
    p['id'] = i + 1

with open(products_path, 'w') as f:
    json.dump(products, f, indent=2)

print(f"Successfully re-indexed {len(products)} products.")
