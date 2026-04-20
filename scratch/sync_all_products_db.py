import json
import sqlite3
import os

def sync_all():
    workspace_root = '/Users/davidginzburg/personal/Projects/peptide-admin'
    json_path = os.path.join(workspace_root, 'src/data/products.json')
    db_path = os.path.join(workspace_root, 'data.db')
    
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found")
        return
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    print(f"Starting sync of {len(products)} products...")
    updated_count = 0
    
    for p in products:
        slug = p.get('slug')
        if not slug:
            continue
            
        fields = {
            "name": p.get("name"),
            "category": p.get("category"),
            "dosage": p.get("dosage"),
            "description": p.get("description"),
            "vial_size": p.get("vial_size"),
            "bac_water_amount": p.get("bac_water_amount"),
            "concentration": p.get("concentration"),
            "typical_dose_range": p.get("typical_dose_range"),
            "syringe_units_note": p.get("syringe_units_note"),
            "storage_quick_note": p.get("storage_quick_note"),
            "administration_route": p.get("administration_route"),
            "dosing_phases": p.get("dosing_phases"),
            "concentration_math": p.get("concentration_math"),
            "reconstitution_steps": p.get("reconstitution_steps"),
            "supplies": p.get("supplies"),
            "protocol_goal": p.get("protocol_goal"),
            "protocol_schedule": p.get("protocol_schedule"),
            "protocol_dose_range": p.get("protocol_dose_range"),
            "protocol_start_dose": p.get("protocol_start_dose"),
            "protocol_target_dose": p.get("protocol_target_dose"),
            "storage_lyophilized": p.get("storage_lyophilized"),
            "storage_reconstituted": p.get("storage_reconstituted"),
            "important_notes": p.get("important_notes"),
            "mechanism": p.get("mechanism"),
            "benefits": p.get("benefits"),
            "side_effects": p.get("side_effects"),
            "lifestyle_factors": p.get("lifestyle_factors"),
            "injection_technique": p.get("injection_technique"),
            "references": p.get("references")
        }
        
        # Build the dynamic SQL query
        set_clause = ", ".join([f'"{k}" = ?' for k in fields.keys()])
        values = list(fields.values())
        values.append(slug)
        
        query = f'UPDATE products SET {set_clause} WHERE slug = ?'
        
        cur.execute(query, values)
        if cur.rowcount > 0:
            updated_count += 1
            
    conn.commit()
    conn.close()
    
    print(f"Successfully synced {updated_count} out of {len(products)} products from JSON to Database.")

if __name__ == "__main__":
    sync_all()
