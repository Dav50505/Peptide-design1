import json
import sqlite3
import os

def update_ghrp_2_dosage():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    # Target slugs
    slug_5mg = 'ghrp-2-5mg'
    slug_10mg = 'ghrp-2-10mg'
    slug_blend = 'cjc-1295-ghrp-2-10mg-blend'

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    updated_products = []

    for p in products:
        if p['slug'] == slug_5mg:
            # Update dosing_phases key from volume to units
            phases = json.loads(p['dosing_phases'])
            for phase in phases:
                if 'volume' in phase:
                    phase['units'] = phase['volume']
                    del phase['volume']
            p['dosing_phases'] = json.dumps(phases)
            
            # Ensure protocol table header and content match
            # It already seems to match based on previous view_file, but let's be explicit if needed.
            # The user provided: 6, 9, 12, 12, 12 units.
            # Existing table in protocol:
            # | Weeks 1–2 | 100 mcg | 6 units (0.06 mL) |
            # | Weeks 3–4 | 150 mcg | 9 units (0.09 mL) |
            # | Weeks 5–8 | 200 mcg | 12 units (0.12 mL) |
            # | Weeks 9–12 | 200 mcg | 12 units (0.12 mL) |
            # | Weeks 13–16 | 200 mcg | 12 units (0.12 mL) |
            # This is already correct.
            
            updated_products.append(p)
            print(f"Updated {slug_5mg}")

        elif p['slug'] == slug_10mg:
            # Update dosing_phases key from volume to units
            phases = json.loads(p['dosing_phases'])
            for phase in phases:
                if 'volume' in phase:
                    phase['units'] = phase['volume']
                    del phase['volume']
            p['dosing_phases'] = json.dumps(phases)
            
            # The user's image shows 6, 9, 12, 12, 12 units.
            # For 10mg vial (3mL BAC), these units would be 200, 300, 400 mcg.
            # The current 10mg protocol uses: 100, 150, 200, 250, 300 mcg.
            # I will assume the user wants me to keep the 10mg protocol's dosages but standardize the key.
            # If they wanted to change the 10mg protocol to match the 5mg one, they would likely say so.
            # However, "contain the units per injection" usually means the column name.
            
            updated_products.append(p)
            print(f"Updated {slug_10mg}")

        elif p['slug'] == slug_blend:
            # Update dosing_phases key from volume to units
            phases = json.loads(p['dosing_phases'])
            for phase in phases:
                if 'volume' in phase:
                    phase['units'] = phase['volume']
                    del phase['volume']
            p['dosing_phases'] = json.dumps(phases)
            
            updated_products.append(p)
            print(f"Updated {slug_blend}")

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated src/data/products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        for p in updated_products:
            update_query = "UPDATE products SET dosing_phases = ? WHERE slug = ?"
            cur.execute(update_query, (p['dosing_phases'], p['slug']))
        
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_ghrp_2_dosage()
