import json
import sqlite3
import os

def sync_all():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        # Clear the local products table first to ensure we match the JSON exactly
        cur.execute("DELETE FROM products")
        
        insert_query = """
        INSERT INTO products (
            id, name, slug, category, dosage, price, status, description,
            image_url, vial_size, bac_water_amount, concentration,
            typical_dose_range, syringe_units_note, storage_quick_note,
            administration_route, dosing_phases, concentration_math,
            reconstitution_steps, supplies, protocol_goal,
            protocol_schedule, protocol_dose_range, protocol_start_dose,
            protocol_target_dose, storage_lyophilized, storage_reconstituted,
            important_notes, mechanism, benefits, side_effects,
            lifestyle_factors, injection_technique, "references",
            protocol
        ) VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?,
            ?, ?, ?,
            ?, ?, ?,
            ?, ?, ?,
            ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?,
            ?, ?, ?,
            ?
        )
        """
        
        for p in products:
            cur.execute(insert_query, (
                p.get('id'), p.get('name'), p.get('slug'), p.get('category'), p.get('dosage'), p.get('price'), p.get('status'), p.get('description'),
                p.get('image_url'), p.get('vial_size'), p.get('bac_water_amount'), p.get('concentration'),
                p.get('typical_dose_range'), p.get('syringe_units_note'), p.get('storage_quick_note'),
                p.get('administration_route'), p.get('dosing_phases'), p.get('concentration_math'),
                p.get('reconstitution_steps'), p.get('supplies'), p.get('protocol_goal'),
                p.get('protocol_schedule'), p.get('protocol_dose_range'), p.get('protocol_start_dose'),
                p.get('protocol_target_dose'), p.get('storage_lyophilized'), p.get('storage_reconstituted'),
                p.get('important_notes'), p.get('mechanism'), p.get('benefits'), p.get('side_effects'),
                p.get('lifestyle_factors'), p.get('injection_technique'), p.get('references'),
                p.get('protocol')
            ))
            
        conn.commit()
        conn.close()
        print(f"Successfully synced {len(products)} products from JSON to data.db")
    else:
        print("data.db not found")

if __name__ == "__main__":
    sync_all()
