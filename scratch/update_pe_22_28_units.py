import json

products_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(products_path, 'r') as f:
    products = json.load(f)

for p in products:
    if p['slug'] == 'pe-22-28-10mg':
        dosing_phases = json.loads(p['dosing_phases'])
        for phase in dosing_phases:
            phase['units'] = phase['volume']
        p['dosing_phases'] = json.dumps(dosing_phases)
        break

with open(products_path, 'w') as f:
    json.dump(products, f, indent=2)

print("Updated PE-22-28 dosing phases to include 'units' field.")
