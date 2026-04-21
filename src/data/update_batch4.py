import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

# Helper to find/replace or insert
def upsert_product(new_product):
    # Standardize all existing fields to avoid missing metadata
    template = products[0].copy()
    for key in template:
        if key not in new_product:
            new_product[key] = template[key] if key != 'id' and key != 'slug' and key != 'name' else None

    for i, p in enumerate(products):
        if p['slug'] == new_product['slug']:
            # Preserve original ID if it already exists in the file (unless it was corrupted)
            new_product['id'] = p['id']
            products[i] = new_product
            print(f"Updated product {new_product['slug']}")
            return
    # If not found, insert
    products.append(new_product)
    print(f"Added product {new_product['slug']}")

# MOTS-C 5mg
mots_c_5mg = {
    "id": 48,
    "name": "MOTS-C",
    "slug": "mots-c-5mg",
    "category": "Mitochondrial Peptide",
    "dosage": "5 mg vial",
    "vial_size": "5 mg",
    "bac_water_amount": "1.0 mL",
    "concentration": "5.0 mg/mL",
    "typical_dose_range": "5 mg per administration",
    "syringe_units_note": "At 5 mg/mL, 100 units = 5 mg on a U-100 syringe.",
    "administration_route": "Subcutaneous injection every 5 days.",
    "dosing_phases": json.dumps([{"phase": "Mitochondrial Support", "dose": "5 mg", "units": "100 units", "volume": "1.00 mL"}]),
    "concentration_math": "5 mg vial + 1.0 mL bacteriostatic water → 5.0 mg/mL. Measurement: 100 units (1.0 mL) = 5 mg.",
    "protocol": "# MOTS-c (5 mg) Dosage Protocol\\n## Quickstart Highlights\\nMOTS-c is a mitochondrial-derived peptide that serves as a systemic coordinator of metabolism. It is researched for its ability to enhance fatty acid oxidation, improve insulin sensitivity, and promote cellular metabolic flexibility, often requiring higher-milligram dosages for effective research observations.\\n\\n* **Reconstitute**: Add 1.0 mL bacteriostatic water \u2192 5 mg/mL concentration.\\n* **Typical range**: 5 mg to 10 mg per administration.\\n* **Easy measuring**: 100 units (1.0 mL) = 5 mg. 200 units = 10 mg.\\n* **Focus**: Fatty acid oxidation, insulin sensitivity, and mitochondrial efficiency.\\n\\n## Dosing & Reconstitution Guide\\n*Educational research guide for mitochondrial peptide administration.*\\n\\n### Metabolic Support Protocol (5 mg/mL)\\n| Phase | Administration | Dose | Units (U-100) | Volume (mL) |\\n| :--- | :--- | :--- | :--- | :--- |\\n| Standard | Every 5 Days | 5 mg | 100 units | 1.00 mL |\\n\\n**Frequency:** Administer every 5 days for 4 total administrations (Cycle 1) or daily for short bursts as defined by the protocol.\\n\\n### Reconstitution Steps\\n1. Draw **1.0 mL** bacteriostatic water with a sterile syringe.\\n2. Inject slowly down the side of the vial.\\n3. Gently swirl (do not shake) until the solution is clear.\\n4. Label and refrigerate at 2-8 \u00b0C (35.6-46.4 \u00b0F).\\n\\n## Supplies Needed\\n*Plan based on a 4-administration cycle (5 mg every 5 days).*\\n\\n* **Peptide Vials (MOTS-c, 5 mg)**: 2 vials per protocol.\\n* **Insulin Syringes (U-100, 1mL)**: 1 syringe per administration.\\n* **Bacteriostatic Water (10 mL)**: 1 bottle per protocol.\\n* **Alcohol Swabs**: 2 swabs per injection.\\n* **Sharps container** for safe disposal.\\n"
}

# MOTS-C variants
mots_c_10mg = dict(mots_c_5mg); mots_c_10mg.update({"id": 49, "slug": "mots-c-10mg", "dosage": "10 mg vial", "vial_size": "10 mg", "bac_water_amount": "2.0 mL"})
mots_c_20mg = dict(mots_c_5mg); mots_c_20mg.update({"id": 50, "slug": "mots-c-20mg", "dosage": "20 mg vial", "vial_size": "20 mg", "bac_water_amount": "4.0 mL"})
mots_c_40mg = dict(mots_c_5mg); mots_c_40mg.update({"id": 51, "slug": "mots-c-40mg", "dosage": "40 mg vial", "vial_size": "40 mg", "bac_water_amount": "8.0 mL"})

# Mazdutide 5mg
maz_5mg = {
    "id": 44,
    "name": "Mazdutide",
    "slug": "mazdutide-5mg",
    "category": "Dual GLP-1/Glucagon Agonist",
    "dosage": "5 mg vial",
    "vial_size": "5 mg",
    "bac_water_amount": "2.0 mL",
    "concentration": "2.5 mg/mL",
    "typical_dose_range": "1.5 mg to 9 mg weekly",
    "syringe_units_note": "At 2.5 mg/mL, 60 units = 1.5 mg on a U-100 syringe.",
    "administration_route": "Subcutaneous injection once weekly.",
    "dosing_phases": json.dumps([
        {"week": "Wk 1-4", "dose": "1.5 mg", "units": "60 units", "volume": "0.60 mL"},
        {"week": "Wk 5-8", "dose": "3.0 mg", "units": "120 units", "volume": "1.20 mL"},
        {"week": "Wk 9+", "dose": "6.0 mg", "units": "240 units", "volume": "2.40 mL"}
    ]),
    "concentration_math": "5 mg vial + 2.0 mL bacteriostatic water \u2192 2.5 mg/mL. Measurement: 60 units (0.60 mL) = 1.5 mg.",
    "protocol": "# Mazdutide (5 mg) Dosage Protocol\\n## Quickstart Highlights\\nMazdutide is an advanced metabolic peptide that mimics the natural hormone oxyntomodulin. By activating both GLP-1 and Glucagon receptors, it not only suppresses appetite but also increases the body's energy expenditure, offering a two-pronged approach to weight loss and metabolic health research.\\n\\n* **Reconstitute**: Add 2.0 mL bacteriostatic water \u2192 2.5 mg/mL concentration.\\n* **Typical range**: 1.5 mg to 9 mg weekly.\\n* **Easy measuring**: 60 units (0.60 mL) = 1.5 mg (Starting Dose).\\n* **Focus**: Rapid weight loss research, metabolic syndrome, and energy expenditure.\\n\\n## Dosing & Reconstitution Guide\\n\n### Weekly Titration Protocol (2.5 mg/mL)\\n| Week | Weekly Dose | Units (U-100) | Volume (mL) |\\n| :--- | :--- | :--- | :--- |\\n| Wk 1-4 | 1.5 mg | 60 units | 0.60 mL |\\n| Wk 5-8 | 3.0 mg | 120 units | 1.20 mL |\\n| Wk 9+ | 6.0 mg | 240 units | 2.40 mL |\\n\n**Frequency:** Administer once weekly on the same day each week.\\n"
}
maz_10mg = dict(maz_5mg); maz_10mg.update({"id": 45, "slug": "mazdutide-10mg", "dosage": "10 mg vial", "vial_size": "10 mg", "bac_water_amount": "4.0 mL"})

# Melanotan II 10mg
mt2_10mg = {
    "id": 46,
    "name": "Melanotan II",
    "slug": "melanotan-ii-10mg",
    "category": "Melanocortin Agonist",
    "dosage": "10 mg vial",
    "vial_size": "10 mg",
    "bac_water_amount": "2.0 mL",
    "concentration": "5.0 mg/mL",
    "typical_dose_range": "0.25 mg to 1 mg daily",
    "syringe_units_note": "At 5.0 mg/mL, 5 units = 0.25 mg on a U-100 syringe.",
    "administration_route": "Subcutaneous injection once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Loading", "dose": "0.25 mg", "units": "5 units", "volume": "0.05 mL"},
        {"phase": "Maintenance", "dose": "0.50 mg", "units": "10 units", "volume": "0.10 mL"}
    ]),
    "concentration_math": "10 mg vial + 2.0 mL bacteriostatic water \u2192 5.0 mg/mL. Measurement: 5 units (0.05 mL) = 0.25 mg.",
    "protocol": "# Melanotan II (10 mg) Dosage Protocol\\n## Quickstart Highlights\\nMelanotan II is a potent agonist of the melanocortin system, researched for its ability to stimulate melanin production (tanning) independently of UV exposure.\\n\\n* **Reconstitute**: Add 2.0 mL bacteriostatic water \u2192 5.0 mg/mL concentration.\\n* **Typical range**: 0.25 mg to 1 mg daily.\\n* **Easy measuring**: 5 units (0.05 mL) = 0.25 mg. 10 units = 0.50 mg.\\n* **Focus**: Tanning research, skin pigmentation, and MC receptor signaling.\\n\\n## Dosing & Reconstitution Guide\\n\n### Pigmentation Protocol (5.0 mg/mL)\\n| Phase | Daily Dose | Units (U-100) | Volume (mL) |\\n| :--- | :--- | :--- | :--- |\\n| Loading | 0.25 mg | 5 units | 0.05 mL |\\n| Standard | 0.50 mg | 10 units | 0.10 mL |\\n\n**Frequency:** Administer once daily subcutaneously.\\n"
}

# NAD+ 500mg
nad_500mg = {
    "id": 52,
    "name": "NAD+",
    "slug": "nad-500mg",
    "category": "Coenzyme",
    "dosage": "500 mg vial",
    "vial_size": "500 mg",
    "bac_water_amount": "5.0 mL",
    "concentration": "100.0 mg/mL",
    "typical_dose_range": "50 mg to 100 mg daily",
    "syringe_units_note": "At 100 mg/mL, 10 units = 10 mg on a U-100 syringe.",
    "administration_route": "Subcutaneous injection once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Introductory", "dose": "25 mg", "units": "25 units", "volume": "0.25 mL"},
        {"phase": "Standard", "dose": "50 mg", "units": "50 units", "volume": "0.50 mL"}
    ]),
    "concentration_math": "500 mg vial + 5.0 mL bacteriostatic water \u2192 100.0 mg/mL. Measurement: 50 units (0.50 mL) = 50 mg.",
    "protocol": "# NAD+ (500 mg) Dosage Protocol\\n## Quickstart Highlights\\nNAD+ is a vital coenzyme found in every cell, serving as the master regulator of energy metabolism and cellular repair.\\n\\n* **Reconstitute**: Add 5.0 mL bacteriostatic water \u2192 100 mg/mL concentration.\\n* **Typical range**: 50 mg to 100 mg daily.\\n* **Easy measuring**: 50 units (0.50 mL) = 50 mg. 100 units = 100 mg.\\n* **Focus**: Longevity, mitochondrial health, and cognitive clarity.\\n\\n## Dosing & Reconstitution Guide\\n\n### Longevity Protocol (100 mg/mL)\\n| Phase | Daily Dose | Units (U-100) | Volume (mL) |\\n| :--- | :--- | :--- | :--- |\\n| Introductory | 25 mg | 25 units | 0.25 mL |\\n| Standard | 50 mg | 50 units | 0.50 mL |\\n\n**Frequency:** Administer once daily subcutaneously.\\n"
}
nad_1000mg = dict(nad_500mg); nad_1000mg.update({"id": 53, "slug": "nad-1000mg", "dosage": "1000 mg vial", "vial_size": "1000 mg", "bac_water_amount": "10.0 mL"})

upsert_product(mots_c_5mg)
upsert_product(mots_c_10mg)
upsert_product(mots_c_20mg)
upsert_product(mots_c_40mg)
upsert_product(maz_5mg)
upsert_product(maz_10mg)
upsert_product(mt2_10mg)
upsert_product(nad_500mg)
upsert_product(nad_1000mg)

with open(filepath, 'w') as f:
    json.dump(products, f, indent=2)

print("Batch 4 standardization complete.")
