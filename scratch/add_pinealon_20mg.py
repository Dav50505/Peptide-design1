import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

if not os.path.exists(filepath):
    print(f"Error: {filepath} not found.")
    exit(1)

with open(filepath, 'r', encoding='utf-8') as f:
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

pinealon_20mg = {
    "id": 116,
    "name": "Pinealon",
    "slug": "pinealon-20mg",
    "category": "Cognitive",
    "dosage": "20 mg vial",
    "vial_size": "20 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~6.67 mg/mL",
    "typical_dose_range": "1.0–2.0 mg once daily for 10–20 day cycles",
    "syringe_units_note": "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U‑100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.",
    "administration_route": "Subcutaneous injection once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Days 1–5", "dose": "1.0 mg (1,000 mcg)", "units": "15 units (0.15 mL)"},
        {"phase": "Days 6–14", "dose": "1.5 mg (1,500 mcg)", "units": "22.5 units (0.225 mL)"},
        {"phase": "Days 15–20", "dose": "2.0 mg (2,000 mcg)", "units": "30 units (0.30 mL)"}
    ], ensure_ascii=False),
    "concentration_math": "Standard Approach (3 mL = ~6.67 mg/mL). 20 mg ÷ 3.0 mL ≈ 6.67 mg/mL.",
    "protocol": """# Pinealon (20 mg Vial) Dosage Protocol

## Quickstart Highlights
Pinealon is a synthetic tripeptide bioregulator (Glu‑Asp‑Arg) developed as part of Professor Vladimir Khavinson’s extensive peptide research program[1][2]. This neuroprotective peptide is studied for its ability to protect neurons from oxidative stress, support cognitive function, and modulate gene expression in brain tissue[3][4]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~6.67 mg/mL concentration.
* **Typical daily range**: 1.0–2.0 mg once daily for 10–20 day cycles.
* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
Educational guide for reconstitution and daily dosing

### Standard Approach (3 mL = ~6.67 mg/mL)
| Days | Daily Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Days 1–5 | 1.0 mg (1,000 mcg) | 15 units (0.15 mL) |
| Days 6–14 | 1.5 mg (1,500 mcg) | 22.5 units (0.225 mL) |
| Days 15–20 | 2.0 mg (2,000 mcg) | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously, preferably in the morning or early afternoon. Standard cycles are 10–20 days, with the option to extend to 28 days if desired[5][6]. Repeat cycles can be administered every 2–3 months as needed.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.
""",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ], ensure_ascii=False),
    "supplies": json.dumps([
        "Peptide Vials (Pinealon, 20 mg each): 10‑day cycle ≈ 1 vial, 20‑day cycle ≈ 2 vials, 28‑day cycle ≈ 3 vials",
        "Insulin Syringes (U‑100): Per day: 1 syringe. 10‑day cycle: 10 syringes, 20‑day cycle: 20 syringes, 28‑day cycle: 28 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 10‑day cycle (1 vial): 3 mL → 1 × 10 mL bottle, 20‑day cycle (2 vials): 6 mL → 1 × 10 mL bottle, 28‑day cycle (3 vials): 9 mL → 1 × 10 mL bottle",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per day: 2 swabs. 10‑day cycle: 20 swabs, 20‑day cycle: 40 swabs, 28‑day cycle: 56 swabs → recommend 1 × 100‑count box",
        "Sharps container — for safe disposal of used syringes"
    ], ensure_ascii=False),
    "protocol_goal": "Support neuroprotection, cognitive function, and cellular resilience in brain tissue through peptide bioregulation[3][7].",
    "protocol_schedule": "Daily subcutaneous injections for 10–20 days (extendable to 28 days).",
    "protocol_dose_range": "1.0–2.0 mg daily with gradual titration.",
    "protocol_start_dose": "1.0 mg daily for Days 1–5 to assess tolerance.",
    "protocol_target_dose": "2.0 mg daily for Days 15–20 (or up to Day 28 if extending cycle).",
    "storage_lyophilized": "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); prepare aliquots if needed and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake. Do not refreeze reconstituted solution.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Effects typically become noticeable after 10–14 days of consistent administration[6]."
    ], ensure_ascii=False),
    "mechanism": "Pinealon is a synthetic tripeptide that appears to cross cellular and nuclear membranes to interact directly with DNA, thereby regulating gene expression in brain tissue[4]. Research indicates it reduces reactive oxygen species accumulation and necrotic cell death in neurons while modulating the cell cycle to activate proliferative pathways[3][8]. Preclinical studies demonstrate neuroprotective effects against oxidative stress, ischemic injury, and cognitive decline, with improvements in memory retention and learning capacity observed in animal models[9][10]. Clinical trials in humans with traumatic brain injury and cerebral disorders have reported improvements in memory, attention, cognitive function, and emotional stability with daily administration of oral or injectable Pinealon[6][11].",
    "benefits": json.dumps([
        "Neuroprotective effects through reduction of oxidative stress and preservation of neuronal viability[3][9].",
        "Improvements in memory, learning capacity, and cognitive function in both animal and human studies[6][10][11].",
        "Modulation of caspase‑3 activity may reduce apoptosis in neurons and other tissues[12][13].",
        "Potential support for circadian rhythm regulation and pineal gland function[14]."
    ], ensure_ascii=False),
    "side_effects": json.dumps([
        "Generally well tolerated; occasional mild injection‑site reactions (redness, itching) may occur with subcutaneous administration[15]."
    ], ensure_ascii=False),
    "lifestyle_factors": "Maintain a balanced diet rich in antioxidants and essential nutrients to support neurological health.\nEngage in regular physical activity and cognitive exercises to reinforce brain plasticity.\nPrioritize consistent sleep schedules and stress management practices.\nConsider timing administration in the morning or early afternoon to optimize cognitive benefits throughout the day.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[17][18].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[17].\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[19].",
    "references": json.dumps([
        {"title": "Biogerontology (Springer)", "description": "Peptide bioregulation of aging: 35‑year research overview by Khavinson and Anisimov", "url": "https://pubmed.ncbi.nlm.nih.gov/20563608/"},
        {"title": "Advances in Gerontology (Springer)", "description": "Peptide bioregulators as geroprotectors: experimental studies review", "url": "https://pubmed.ncbi.nlm.nih.gov/22003881/"},
        {"title": "Rejuvenation Research", "description": "Pinealon increases cell viability by suppressing ROS and activating proliferation", "url": "https://pubmed.ncbi.nlm.nih.gov/21803719/"},
        {"title": "Biotech Peptides Research Review", "description": "Pinealon mechanism of action: direct DNA interaction and gene regulation", "url": "https://biotechpeptides.com/pinealon-research-review/"},
        {"title": "LIVV Natural Medical Review", "description": "Pinealon in neurological disorders: clinical applications and protocols", "url": "https://livvnatural.com/pinealon-peptide-review/"},
        {"title": "Innerbody Research", "description": "Pinealon peptide: comprehensive review of benefits, safety, and clinical use", "url": "https://www.innerbody.com/pinealon-peptide-review/"},
        {"title": "Paragon Sports Medicine", "description": "Pinealon peptide: brain health, memory, and cognitive enhancement research", "url": "https://paragonsportsmedicine.com/pinealon-peptide/"},
        {"title": "Core Peptides Research", "description": "Pinealon effects on neuroprotection, cell vitality, and aging processes", "url": "https://www.corepeptides.com/pinealon-research/"},
        {"title": "PMC (PubMed Central)", "description": "Pinealon protects rat offspring from prenatal hyperhomocysteinemia and cognitive deficits", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Doklady Biological Sciences", "description": "Regulatory peptides protect brain neurons from hypoxia in vivo", "url": "https://pubmed.ncbi.nlm.nih.gov/24751493/"},
        {"title": "PubMed", "description": "Effects of synthetic peptides in patients with chronic polymorbidity and organic brain syndrome", "url": "https://pubmed.ncbi.nlm.nih.gov/12431980/"},
        {"title": "Advances in Gerontology (Springer)", "description": "Effects of peptides on behavior and caspase‑3 activity in brain after carotid artery occlusion", "url": "https://pubmed.ncbi.nlm.nih.gov/11270273/"},
        {"title": "Peptide Sciences Research", "description": "Pinealon research: reduction of caspase‑3 and free radical damage", "url": "https://www.peptidesciences.com/pinealon-research/"},
        {"title": "Recess Rx Clinical Reference", "description": "Pinealon: dosing, mechanism, neuroprotection, and clinical considerations", "url": "https://recessrx.com/pinealon-clinical-reference/"},
        {"title": "Advances in Gerontology", "description": "Clinical efficacy of peptide bioregulators: comprehensive review and safety profile", "url": "https://pubmed.ncbi.nlm.nih.gov/9536130/"},
        {"title": "PMC (Subcutaneous Drug Injection Review)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site; no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/administer-vaccines.html"},
        {"title": "CDC (Subcut Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Pure Lab Peptides", "description": "Pinealon (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/pinealon-20mg/"}
    ], ensure_ascii=False)
}

upsert_product(pinealon_20mg)

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print("Pinealon (20 mg) added successfully.")
