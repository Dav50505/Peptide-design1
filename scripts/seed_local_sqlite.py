import json
import sqlite3
import os

def seed_local():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    if not os.path.exists(db_path):
        print("data.db not found")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # Clear existing data
    cur.execute("DELETE FROM products")
    
    # Reset autoincrement if possible (SQLite specific)
    # cur.execute("DELETE FROM sqlite_sequence WHERE name='products'")
    
    columns = [
        "name", "slug", "category", "dosage", "price", "status",
        "description", "image_url", "vial_size", "bac_water_amount",
        "concentration", "typical_dose_range", "syringe_units_note",
        "storage_quick_note", "administration_route", "dosing_phases",
        "concentration_math", "reconstitution_steps", "supplies",
        "protocol_goal", "protocol_schedule", "protocol_dose_range",
        "protocol_start_dose", "protocol_target_dose", "storage_lyophilized",
        "storage_reconstituted", "important_notes", "mechanism",
        "benefits", "side_effects", "lifestyle_factors",
        "injection_technique", "references", "protocol"
    ]
    
    # Handle the "references" column name conflict with double quotes
    col_names = [f'"{c}"' if c == "references" else c for c in columns]
    
    insert_query = f"""
    INSERT INTO products ({", ".join(col_names)})
    VALUES ({", ".join(["?" for _ in columns])})
    """
    
    count = 0
    for p in products:
        values = []
        for c in columns:
            val = p.get(c)
            if isinstance(val, (list, dict)):
                val = json.dumps(val, ensure_ascii=False)
            values.append(val)
        cur.execute(insert_query, values)
        count += 1
            
    conn.commit()
    conn.close()
    print(f"Successfully seeded {count} products from JSON to data.db")

if __name__ == "__main__":
    seed_local()
