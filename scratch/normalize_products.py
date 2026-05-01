import json

data_path = 'src/data/products.json'
with open(data_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

json_fields = [
    'dosing_phases', 'reconstitution_steps', 'supplies', 
    'important_notes', 'benefits', 'side_effects', 'references'
]

count = 0
for p in data:
    for field in json_fields:
        if field in p and p[field] is not None and not isinstance(p[field], str):
            p[field] = json.dumps(p[field], ensure_ascii=False)
            count += 1

if count > 0:
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Normalized {count} fields in products.json.")
else:
    print("All fields already normalized.")
