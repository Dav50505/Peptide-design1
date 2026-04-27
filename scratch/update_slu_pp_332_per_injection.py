import json
import os

def update_product_with_per_injection():
    json_path = 'src/data/products.json'
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find SLU-PP-332
    target_slug = 'slu-pp-332-5mg'
    p = next((x for x in products if x.get('slug') == target_slug), None)
    
    if not p:
        print(f"Product with slug {target_slug} not found.")
        return

    # Update dosing_phases to include per_injection
    dosing_phases = [
        {
            "phase": "Weeks 1–2", 
            "dose": "1250 mcg daily", 
            "per_injection": "625 mcg",
            "volume": "37.5 units BID"
        },
        {
            "phase": "Weeks 3–8", 
            "dose": "2500 mcg daily", 
            "per_injection": "1250 mcg",
            "volume": "75 units BID"
        }
    ]
    p['dosing_phases'] = json.dumps(dosing_phases)
    
    # Save back to file
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully updated dosing_phases for {target_slug} in {json_path}")

if __name__ == "__main__":
    update_product_with_per_injection()
