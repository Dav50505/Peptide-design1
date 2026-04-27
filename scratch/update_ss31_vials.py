import json
import os

def update_ss31_vials():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r') as f:
        products = json.load(f)

    # SS-31 30mg dosing_phases (3.0 mL = 10.0 mg/mL)
    phases_30mg = [
        {"phase": "Standard: Weeks 1–2", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
        {"phase": "Standard: Weeks 3–8", "dose": "10 mg", "volume": "100 units (1.00 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 1–2", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 3–4", "dose": "10 mg", "volume": "100 units (1.00 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 5–8", "dose": "15 mg", "volume": "Split: 2 × 75 units (0.75 mL each)", "frequency": "Twice daily"},
        {"phase": "Advanced: Weeks 9–12", "dose": "20 mg", "volume": "Split: 2 × 100 units (1.00 mL each)", "frequency": "Twice daily"}
    ]

    # SS-31 50mg dosing_phases (3.0 mL = 16.67 mg/mL)
    phases_50mg = [
        {"phase": "Standard: Weeks 1–2", "dose": "5 mg", "volume": "30 units (0.30 mL)", "frequency": "Once daily"},
        {"phase": "Standard: Weeks 3–8", "dose": "10 mg", "volume": "60 units (0.60 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 1–2", "dose": "5 mg", "volume": "30 units (0.30 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 3–4", "dose": "10 mg", "volume": "60 units (0.60 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 5–8", "dose": "15 mg", "volume": "90 units (0.90 mL)", "frequency": "Once daily"},
        {"phase": "Advanced: Weeks 9–12", "dose": "20 mg", "volume": "Split: 2 × 60 units (0.60 mL each)", "frequency": "Twice daily"}
    ]

    updated_30mg = False
    updated_50mg = False

    for product in products:
        if product.get('slug') == 'ss-31-30mg':
            product['dosing_phases'] = json.dumps(phases_30mg)
            updated_30mg = True
        elif product.get('slug') == 'ss-31-50mg':
            product['dosing_phases'] = json.dumps(phases_50mg)
            updated_50mg = True
    
    if updated_30mg or updated_50mg:
        with open(json_path, 'w') as f:
            json.dump(products, f, indent=2)
        print(f"Updated: 30mg={updated_30mg}, 50mg={updated_50mg}")
    else:
        print("No SS-31 30mg or 50mg found")

if __name__ == "__main__":
    update_ss31_vials()
