import json

with open('src/data/products.json', 'r') as f:
    products = json.load(f)

for p in products:
    dp_str = p.get('dosing_phases')
    if dp_str:
        try:
            dp = json.loads(dp_str)
            for phase in dp:
                units = phase.get('units')
                if units and 'units' not in units.lower() and 'mL' in units:
                    print(f"Slug: {p['slug']}, Current: {units}")
                    break
        except:
            pass
