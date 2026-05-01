import json
import sqlite3
import os
import sys

def sync_slug(target_slug):
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    p = next((x for x in products if x.get('slug') == target_slug), None)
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
            lifestyle_factors = ?, injection_technique = ?, "references" = ?,
            protocol = ?, status = ?, quickstart_paragraph = ?, quickstart_bullets = ?
        WHERE slug = ?
        """
        
        def s(v):
            """Serialize lists/dicts to JSON string for SQLite storage."""
            if isinstance(v, (list, dict)):
                return json.dumps(v, ensure_ascii=False)
            return v

        cur.execute(update_query, (
            s(p.get('description')),
            s(p.get('bac_water_amount')),
            s(p.get('concentration')),
            s(p.get('typical_dose_range')),
            s(p.get('syringe_units_note')),
            s(p.get('storage_quick_note')),
            s(p.get('administration_route')),
            s(p.get('dosing_phases')),
            s(p.get('concentration_math')),
            s(p.get('reconstitution_steps')),
            s(p.get('supplies')),
            s(p.get('protocol_goal')),
            s(p.get('protocol_schedule')),
            s(p.get('protocol_dose_range')),
            s(p.get('protocol_start_dose')),
            s(p.get('protocol_target_dose')),
            s(p.get('storage_lyophilized')),
            s(p.get('storage_reconstituted')),
            s(p.get('important_notes')),
            s(p.get('mechanism')),
            s(p.get('benefits')),
            s(p.get('side_effects')),
            s(p.get('lifestyle_factors')),
            s(p.get('injection_technique')),
            s(p.get('references')),
            s(p.get('protocol')),
            s(p.get('status')),
            s(p.get('quickstart_paragraph')),
            s(p.get('quickstart_bullets')),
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
