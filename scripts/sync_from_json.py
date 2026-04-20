import json
import sqlite3
import os
import sys

def sync_slug(target_slug):
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    p = next((x for x in products if x['slug'] == target_slug), None)
    if not p:
        print(f"Slug {target_slug} not found in {json_path}")
        return
        
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        update_query = """
        UPDATE products SET
            description = ?, bac_water_amount = ?, concentration = ?,
            typical_dose_range = ?, syringe_units_note = ?, storage_quick_note = ?,
            administration_route = ?, dosing_phases = ?, concentration_math = ?,
            reconstitution_steps = ?, supplies = ?, protocol_goal = ?,
            protocol_schedule = ?, protocol_dose_range = ?, protocol_start_dose = ?,
            protocol_target_dose = ?, storage_lyophilized = ?, storage_reconstituted = ?,
            important_notes = ?, mechanism = ?, benefits = ?, side_effects = ?,
            lifestyle_factors = ?, injection_technique = ?, "references" = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            p.get('description'),
            p.get('bac_water_amount'),
            p.get('concentration'),
            p.get('typical_dose_range'),
            p.get('syringe_units_note'),
            p.get('storage_quick_note'),
            p.get('administration_route'),
            p.get('dosing_phases'),
            p.get('concentration_math'),
            p.get('reconstitution_steps'),
            p.get('supplies'),
            p.get('protocol_goal'),
            p.get('protocol_schedule'),
            p.get('protocol_dose_range'),
            p.get('protocol_start_dose'),
            p.get('protocol_target_dose'),
            p.get('storage_lyophilized'),
            p.get('storage_reconstituted'),
            p.get('important_notes'),
            p.get('mechanism'),
            p.get('benefits'),
            p.get('side_effects'),
            p.get('lifestyle_factors'),
            p.get('injection_technique'),
            p.get('references'),
            target_slug
        ))
        conn.commit()
        conn.close()
        print(f"Successfully synced {target_slug} from JSON to data.db")
    else:
        print("data.db not found")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        sync_slug(sys.argv[1])
    else:
        print("Usage: python sync_from_json.py <slug>")
