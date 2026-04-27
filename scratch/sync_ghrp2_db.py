import sqlite3
import json
import os

db_path = '/Users/davidginzburg/personal/Projects/peptide-admin/data.db'
json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(json_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

ghrp2 = next((p for p in products if p.get('slug') == 'ghrp-2-10mg'), None)

if not ghrp2:
    print("GHRP-2 10mg not found in JSON.")
    exit(1)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Map JSON keys to DB columns
# Note: some keys in JSON might be slightly different from DB columns if they were manually edited
# But looking at shared/schema.ts and import_products.py, they seem to match mostly.

cur.execute("""
    UPDATE products SET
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
        protocol_goal = ?,
        protocol_schedule = ?,
        protocol_dose_range = ?,
        protocol_start_dose = ?,
        protocol_target_dose = ?,
        protocol = ?
    WHERE slug = 'ghrp-2-10mg'
""", (
    ghrp2.get('description'),
    ghrp2.get('bac_water_amount'),
    ghrp2.get('concentration'),
    ghrp2.get('typical_dose_range'),
    ghrp2.get('syringe_units_note'),
    ghrp2.get('storage_quick_note'),
    ghrp2.get('administration_route'),
    ghrp2.get('dosing_phases'),
    ghrp2.get('concentration_math'),
    ghrp2.get('reconstitution_steps'),
    ghrp2.get('protocol_goal'),
    ghrp2.get('protocol_schedule'),
    ghrp2.get('protocol_dose_range'),
    ghrp2.get('protocol_start_dose'),
    ghrp2.get('protocol_target_dose'),
    ghrp2.get('protocol')
))

conn.commit()
conn.close()

print("Updated GHRP-2 10mg in data.db successfully.")
