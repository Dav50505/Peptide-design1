import json
import sqlite3
import os

def sync_all():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    if not os.path.exists(db_path):
        print("data.db not found")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # Optional: Clear the table first if you want a clean sync like the Neon script
    # cur.execute("DELETE FROM products")
    
    columns = [
        "description", "bac_water_amount", "concentration",
        "typical_dose_range", "syringe_units_note", "storage_quick_note",
        "administration_route", "dosing_phases", "concentration_math",
        "reconstitution_steps", "supplies", "protocol_goal",
        "protocol_schedule", "protocol_dose_range", "protocol_start_dose",
        "protocol_target_dose", "storage_lyophilized", "storage_reconstituted",
        "important_notes", "mechanism", "benefits", "side_effects",
        "lifestyle_factors", "injection_technique", "references",
        "protocol", "status", "slug"
    ]
    
    update_query = f"""
    UPDATE products SET
        {", ".join([f'"{c}" = ?' if c == "references" else f"{c} = ?" for c in columns[:-1]])}
    WHERE slug = ?
    """
    
    count = 0
    for p in products:
        slug = p.get('slug')
        values = [p.get(c) for c in columns[:-1]]
        values.append(slug)
        
        cur.execute(update_query, values)
        if cur.rowcount > 0:
            count += 1
        else:
            # If update fails, it might be a new product
            # For now just log it
            print(f"Slug {slug} not found in data.db, skipping update.")
            
    conn.commit()
    conn.close()
    print(f"Successfully synced {count} products from JSON to data.db")

if __name__ == "__main__":
    sync_all()
