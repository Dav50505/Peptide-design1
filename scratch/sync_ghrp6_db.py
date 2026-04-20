import sqlite3
import json
import os

db_path = '/Users/davidginzburg/personal/Projects/peptide-admin/data.db'
json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(json_path, 'r') as f:
    products = json.load(f)

# Find GHRP-6 2mg
ghrp6 = next((p for p in products if p['slug'] == 'ghrp-6-2mg'), None)

if not ghrp6:
    print("GHRP-6 2mg not found in JSON")
    exit(1)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Column mapping: JSON key -> DB column
mapping = {
    "name": "name",
    "slug": "slug",
    "category": "category",
    "dosage": "dosage",
    "price": "price",
    "status": "status",
    "description": "description",
    "image_url": "image_url",
    "vial_size": "vial_size",
    "bac_water_amount": "bac_water_amount",
    "concentration": "concentration",
    "typical_dose_range": "typical_dose_range",
    "syringe_units_note": "syringe_units_note",
    "storage_quick_note": "storage_quick_note",
    "administration_route": "administration_route",
    "dosing_phases": "dosing_phases",
    "concentration_math": "concentration_math",
    "reconstitution_steps": "reconstitution_steps",
    "supplies": "supplies",
    "protocol_goal": "protocol_goal",
    "protocol_schedule": "protocol_schedule",
    "protocol_dose_range": "protocol_dose_range",
    "protocol_start_dose": "protocol_start_dose",
    "protocol_target_dose": "protocol_target_dose",
    "storage_lyophilized": "storage_lyophilized",
    "storage_reconstituted": "storage_reconstituted",
    "important_notes": "important_notes",
    "mechanism": "mechanism",
    "benefits": "benefits",
    "side_effects": "side_effects",
    "lifestyle_factors": "lifestyle_factors",
    "injection_technique": "injection_technique",
    "references": "references"
}

set_clauses = []
params = []

for json_key, db_col in mapping.items():
    val = ghrp6.get(json_key)
    # Handle JSON strings (dosing_phases, etc.)
    # In products.json, these are already strings, so we can just pass them.
    set_clauses.append(f'"{db_col}" = ?')
    params.append(val)

params.append(ghrp6['slug'])
query = f'UPDATE products SET {", ".join(set_clauses)} WHERE slug = ?'

cur.execute(query, params)
conn.commit()

if cur.rowcount == 0:
    print("No rows updated. GHRP-6 2mg might not exist in DB yet.")
    # If it doesn't exist, we should insert it, but it should exist based on previous view.
else:
    print(f"Successfully updated {cur.rowcount} row(s) in data.db")

conn.close()
