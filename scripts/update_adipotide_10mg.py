import json
import sqlite3
import os

def update_adipotide_10mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'adipotide-10mg'

    # Load data from products.json (which was updated manually)
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find Adipotide
    adipotide_data = None
    for p in products:
        if p['slug'] == target_slug:
            adipotide_data = p
            break
    
    if not adipotide_data:
        print(f"Error: {target_slug} not found in {json_path}")
        return

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        # Determine columns dynamically or use the fixed list from other scripts
        update_query = """
        UPDATE products SET
            description = ?,
            bac_water_amount = ?,
            concentration = ?,
            typical_dose_range = ?,
            syringe_units_note = ?,
            storage_quick_note = ?,
            dosing_phases = ?,
            concentration_math = ?,
            reconstitution_steps = ?,
            supplies = ?,
            protocol_goal = ?,
            protocol_schedule = ?,
            protocol_dose_range = ?,
            protocol_start_dose = ?,
            protocol_target_dose = ?,
            storage_lyophilized = ?,
            storage_reconstituted = ?,
            important_notes = ?,
            mechanism = ?,
            benefits = ?,
            side_effects = ?,
            lifestyle_factors = ?,
            injection_technique = ?,
            "references" = ?
        WHERE slug = ?
        """
        
        # Ensure all fields are strings or JSON strings
        cur.execute(update_query, (
            adipotide_data.get('description'),
            adipotide_data.get('bac_water_amount'),
            adipotide_data.get('concentration'),
            adipotide_data.get('typical_dose_range'),
            adipotide_data.get('syringe_units_note'),
            adipotide_data.get('storage_quick_note'),
            adipotide_data.get('dosing_phases'),
            adipotide_data.get('concentration_math'),
            adipotide_data.get('reconstitution_steps'),
            adipotide_data.get('supplies'),
            adipotide_data.get('protocol_goal'),
            adipotide_data.get('protocol_schedule'),
            adipotide_data.get('protocol_dose_range'),
            adipotide_data.get('protocol_start_dose'),
            adipotide_data.get('protocol_target_dose'),
            adipotide_data.get('storage_lyophilized'),
            adipotide_data.get('storage_reconstituted'),
            adipotide_data.get('important_notes'),
            adipotide_data.get('mechanism'),
            adipotide_data.get('benefits'),
            adipotide_data.get('side_effects'),
            adipotide_data.get('lifestyle_factors'),
            adipotide_data.get('injection_technique'),
            adipotide_data.get('references'),
            target_slug
        ))
        
        conn.commit()
        conn.close()
        print(f"Successfully updated {target_slug} in {db_path}")
    else:
        print(f"Error: {db_path} not found")

if __name__ == "__main__":
    update_adipotide_10mg()
