import json

# Read the generated Retatrutide data
with open('scratch/retatrutide_30mg.json', 'r') as f:
    new_retatrutide_data = json.load(f)

# Read the existing products.json
with open('src/data/products.json', 'r') as f:
    products = json.load(f)

# Find and update the product with id 67
updated = False
for i, product in enumerate(products):
    if product['id'] == 67:
        products[i] = new_retatrutide_data
        updated = True
        break

if updated:
    # Write the updated products.json back with 2-space indentation
    with open('src/data/products.json', 'w') as f:
        json.dump(products, f, indent=2)
    print("Successfully updated Retatrutide 30mg in products.json")
else:
    print("Product with ID 67 not found in products.json")
