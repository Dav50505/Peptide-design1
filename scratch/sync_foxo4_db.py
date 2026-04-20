import json
import sqlite3
import os

def sync():
    workspace_root = '/Users/davidginzburg/personal/Projects/peptide-admin'
    json_path = os.path.join(workspace_root, 'src/data/products.json')
    db_path = os.path.join(workspace_root, 'data.db')
    
    with open(json_path, 'r') as f:
        products = json.load(f)
    
    foxo4 = next((p for p in products if p['slug'] == 'foxo4-dri-10mg'), None)
    
    if not foxo4:
        print("FOXO4-DRI not found in products.json")
        return

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # Map fields to database columns
    # id is handled by slug matching
    fields = {
        "name": foxo4.get("name"),
        "category": foxo4.get("category"),
        "dosage": foxo4.get("dosage"),
        "description": foxo4.get("description"),
        "vial_size": foxo4.get("vial_size"),
        "bac_water_amount": foxo4.get("bac_water_amount"),
        "concentration": foxo4.get("concentration"),
        "typical_dose_range": foxo4.get("typical_dose_range"),
        "syringe_units_note": foxo4.get("syringe_units_note"),
        "storage_quick_note": foxo4.get("storage_quick_note"),
        "administration_route": foxo4.get("administration_route"),
        "dosing_phases": foxo4.get("dosing_phases"),
        "concentration_math": foxo4.get("concentration_math"),
        "reconstitution_steps": foxo4.get("reconstitution_steps"),
        "supplies": foxo4.get("supplies"),
        "protocol_goal": foxo4.get("protocol_goal"),
        "protocol_schedule": foxo4.get("protocol_schedule"),
        "protocol_dose_range": foxo4.get("protocol_dose_range"),
        "protocol_start_dose": foxo4.get("protocol_start_dose"),
        "protocol_target_dose": foxo4.get("protocol_target_dose"),
        "storage_lyophilized": foxo4.get("storage_lyophilized"),
        "storage_reconstituted": foxo4.get("storage_reconstituted"),
        "important_notes": foxo4.get("important_notes"),
        "mechanism": foxo4.get("mechanism"),
        "benefits": foxo4.get("benefits"),
        "side_effects": foxo4.get("side_effects"),
        "lifestyle_factors": foxo4.get("lifestyle_factors"),
        "injection_technique": foxo4.get("injection_technique"),
        "references": foxo4.get("references")
    }
    
    set_clause = ", ".join([f'"{k}" = ?' for k in fields.keys()])
    values = list(fields.values())
    values.append(foxo4['slug'])
    
    query = f'UPDATE products SET {set_clause} WHERE slug = ?'
    
    cur.execute(query, values)
    conn.commit()
    
    if cur.rowcount > 0:
        print(f"Successfully updated database for slug: {foxo4['slug']}")
    else:
        print(f"No row found for slug: {foxo4['slug']}")
        
    conn.close()

if __name__ == "__main__":
    sync()
