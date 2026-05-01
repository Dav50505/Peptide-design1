import json
import os

file_path = 'src/data/products.json'
with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for product in data:
    if product['slug'] == 'mots-c-5mg':
        product['protocol_dose_range'] = "500–2000 mcg once daily with gradual titration."
        product['protocol_target_dose'] = "1000–2000 mcg daily by Weeks 4–8."
        # Also ensure markdown is updated
        product['protocol'] = product['protocol'].replace('* **Target:** 1000–1500 mcg daily by Weeks 4–8.', '* **Target:** 1000–2000 mcg daily by Weeks 4–8.')

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
