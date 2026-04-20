import sqlite3
import json
import os

def update_mazdutide_10mg():
    db_path = 'data.db'
    json_path = 'src/data/products.json'
    target_slug = 'mazdutide-10mg'
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    if not os.path.exists(json_path):
        print(f"JSON data not found at {json_path}")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    mazdutide = next((p for p in products if p['slug'] == target_slug), None)
    if not mazdutide:
        print(f"Mazdutide with slug '{target_slug}' not found in JSON data")
        return

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Verify existing product in DB
    cur.execute("SELECT id FROM products WHERE slug = ?", (target_slug,))
    row = cur.fetchone()
    if not row:
        print(f"Product with slug '{target_slug}' not found in database")
        conn.close()
        return
    
    db_id = row[0]
    print(f"Found Mazdutide 10mg in DB with ID: {db_id}")

    update_query = """
    UPDATE products SET
        category = ?,
        description = ?,
        bac_water_amount = ?,
        concentration = ?,
        typical_dose_range = ?,
        syringe_units_note = ?,
        storage_quick_note = ?,
        administration_route = ?,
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
    WHERE id = ?
    """

    params = (
        mazdutide['category'],
        mazdutide['description'],
        mazdutide['bac_water_amount'],
        mazdutide['concentration'],
        mazdutide['typical_dose_range'],
        mazdutide['syringe_units_note'],
        mazdutide['storage_quick_note'],
        mazdutide['administration_route'],
        mazdutide['dosing_phases'],
        mazdutide['concentration_math'],
        mazdutide['reconstitution_steps'],
        mazdutide['supplies'],
        mazdutide['protocol_goal'],
        mazdutide['protocol_schedule'],
        mazdutide['protocol_dose_range'],
        mazdutide['protocol_start_dose'],
        mazdutide['protocol_target_dose'],
        mazdutide['storage_lyophilized'],
        mazdutide['storage_reconstituted'],
        mazdutide['important_notes'],
        mazdutide['mechanism'],
        mazdutide['benefits'],
        mazdutide['side_effects'],
        mazdutide['lifestyle_factors'],
        mazdutide['injection_technique'],
        mazdutide['references'],
        db_id
    )

    cur.execute(update_query, params)
    conn.commit()
    conn.close()
    print(f"Successfully updated Mazdutide 10mg (slug: {target_slug}) in data.db")

if __name__ == "__main__":
    update_mazdutide_10mg()
