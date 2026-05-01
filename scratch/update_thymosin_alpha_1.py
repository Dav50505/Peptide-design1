
import json
import sqlite3
import os

def update_thymosin_alpha_1():
    file_path = 'src/data/products.json'
    db_path = 'data.db'
    
    with open(file_path, 'r') as f:
        products = json.load(f)
    
    updated_json = False
    for product in products:
        # Update by slug to be safer
        if product.get('slug') == 'thymosin-alpha-1-5mg':
            phases = [
                {"phase": "Week 1", "dose": "300 mcg (0.3 mg)", "units": "18 units (0.18 mL)"},
                {"phase": "Weeks 2–8", "dose": "500 mcg (0.5 mg)", "units": "30 units (0.30 mL)"}
            ]
            product['dosing_phases'] = json.dumps(phases)
            updated_json = True
            print(f"Updated JSON dosing_phases for {product['name']} (slug: thymosin-alpha-1-5mg)")
            
        elif product.get('slug') == 'thymosin-alpha-1-10mg':
            phases = [
                {"phase": "Week 1", "dose": "300 mcg (0.3 mg)", "units": "9 units (0.09 mL)"},
                {"phase": "Weeks 2–8", "dose": "500 mcg (0.5 mg)", "units": "15 units (0.15 mL)"}
            ]
            product['dosing_phases'] = json.dumps(phases)
            updated_json = True
            print(f"Updated JSON dosing_phases for {product['name']} (slug: thymosin-alpha-1-10mg)")
            
    if updated_json:
        with open(file_path, 'w') as f:
            json.dump(products, f, indent=2)
        print("Updated src/data/products.json")
        
        # Synchronize to local SQLite database using SLUG
        if os.path.exists(db_path):
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            for product in products:
                if product.get('slug') in ['thymosin-alpha-1-5mg', 'thymosin-alpha-1-10mg']:
                    cursor.execute(
                        "UPDATE products SET dosing_phases = ? WHERE slug = ?",
                        (product['dosing_phases'], product['slug'])
                    )
            
            conn.commit()
            conn.close()
            print("Updated data.db by slug")
    else:
        print("No products found to update.")

if __name__ == "__main__":
    update_thymosin_alpha_1()
