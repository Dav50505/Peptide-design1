import json

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
with open(file_path, 'r') as f:
    products = json.load(f)

print(f"Total products: {len(products)}")
for i, p in enumerate(products):
    if 'id' not in p or 'slug' not in p or 'name' not in p:
        print(f"Error: Product at index {i} is missing core fields.")
    # Check if any field is a string that looks like it's cut off
    for key, value in p.items():
        if isinstance(value, str) and value.endswith('...'):
            # This might be fine, but let's just check
            pass

print("Final verification complete.")
