import json
import os

data_path = 'src/data/products.json'
protocol_path = 'scratch/pinealon_protocol.md'

with open(data_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

with open(protocol_path, 'r', encoding='utf-8') as f:
    protocol_markdown = f.read()

# Find Pinealon by slug
target_slug = 'pinealon-20mg'
pinealon = next((p for p in products if p['slug'] == target_slug), None)

if not pinealon:
    print(f"Product with slug {target_slug} not found.")
    exit(1)

# Update fields
pinealon['description'] = "Pinealon is a synthetic tripeptide bioregulator (Glu‑Asp‑Arg) developed as part of Professor Vladimir Khavinson’s extensive peptide research program. This neuroprotective peptide is studied for its ability to protect neurons from oxidative stress, support cognitive function, and modulate gene expression in brain tissue. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements."
pinealon['bac_water_amount'] = "3.0 mL"
pinealon['concentration'] = "~6.67 mg/mL"
pinealon['typical_dose_range'] = "1.0–2.0 mg once daily"
pinealon['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U-100 insulin syringe."
pinealon['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
pinealon['administration_route'] = "Subcutaneous injection, once daily (morning or early afternoon)."

pinealon['dosing_phases'] = json.dumps([
    {"phase": "Days 1–5", "dose": "1.0 mg", "units": "15 units", "volume": "0.15 mL", "weekly_total": "7.0 mg (7 doses)"},
    {"phase": "Days 6–14", "dose": "1.5 mg", "units": "22.5 units", "volume": "0.225 mL", "weekly_total": "10.5 mg (7 doses)"},
    {"phase": "Days 15–20", "dose": "2.0 mg", "units": "30 units", "volume": "0.30 mL", "weekly_total": "14.0 mg (7 doses)"}
], ensure_ascii=False)

pinealon['concentration_math'] = "20 mg ÷ 3.0 mL = ~6.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."

pinealon['reconstitution_steps'] = json.dumps([
    "Remove the vial from freezer storage (−20 °C / −4 °F) and allow to equilibrate at room temperature for 15–20 minutes.",
    "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
    "Inject slowly down the inside wall of the vial — avoid spraying directly onto the powder to prevent foaming.",
    "Gently swirl or roll until fully dissolved (do not shake).",
    "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
    "Allow vials to reach room temperature before opening to reduce condensation uptake."
], ensure_ascii=False)

pinealon['supplies'] = json.dumps([
    "Peptide Vials (Pinealon, 20 mg each): 10-day cycle ≈ 1 vial, 20-day cycle ≈ 2 vials, 28-day cycle ≈ 3 vials",
    "Insulin Syringes (U-100, 1.0 mL): Per day: 1 syringe. 10-day cycle: 10 syringes, 20-day cycle: 20 syringes, 28-day cycle: 28 syringes",
    "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 10-day cycle (1 vial): 3 mL → 1 × 10 mL bottle, 20-day cycle (2 vials): 6 mL → 1 × 10 mL bottle, 28-day cycle (3 vials): 9 mL → 1 × 10 mL bottle",
    "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 10-day cycle: 20 swabs, 20-day cycle: 40 swabs, 28-day cycle: 56 swabs → recommend 1 × 100-count box",
    "Sharps container — for safe disposal of used syringes"
], ensure_ascii=False)

pinealon['protocol_goal'] = "Support neuroprotection, cognitive function, and cellular resilience in brain tissue through peptide bioregulation."
pinealon['protocol_schedule'] = "Daily subcutaneous injections for 10–20 days (extendable to 28 days). Standard cycles involve once-daily timing."
pinealon['protocol_dose_range'] = "1.0–2.0 mg daily with gradual titration."
pinealon['protocol_start_dose'] = "1.0 mg daily for Days 1–5 to assess tolerance."
pinealon['protocol_target_dose'] = "2.0 mg daily for Days 15–20 (or up to Day 28 if extending cycle)."
pinealon['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure and light contact."
pinealon['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); prepare aliquots if needed and avoid repeated freeze–thaw cycles."

pinealon['important_notes'] = json.dumps([
    "Use new sterile insulin syringes; dispose in a sharps container.",
    "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
    "Inject slowly; wait a few seconds before withdrawing the needle to ensure complete delivery.",
    "Document daily dose and site rotation to maintain consistency.",
    "Effects typically become noticeable after 10–14 days of consistent administration."
], ensure_ascii=False)

pinealon['mechanism'] = "Pinealon is a synthetic tripeptide that appears to cross cellular and nuclear membranes to interact directly with DNA, thereby regulating gene expression in brain tissue. Research indicates it reduces reactive oxygen species accumulation and necrotic cell death in neurons while modulating the cell cycle to activate proliferative pathways. Preclinical studies demonstrate neuroprotective effects against oxidative stress, ischemic injury, and cognitive decline, with improvements in memory retention and learning capacity observed in animal models. Clinical trials in humans with traumatic brain injury and cerebral disorders have reported improvements in memory, attention, cognitive function, and emotional stability with daily administration of oral or injectable Pinealon."

pinealon['benefits'] = json.dumps([
    "Neuroprotective effects through reduction of oxidative stress and preservation of neuronal viability",
    "Improvements in memory, learning capacity, and cognitive function in both animal and human studies",
    "Modulation of caspase-3 activity may reduce apoptosis in neurons and other tissues",
    "Potential support for circadian rhythm regulation and pineal gland function"
], ensure_ascii=False)

pinealon['side_effects'] = json.dumps([
    "Generally well tolerated across clinical trials",
    "Occasional mild injection-site reactions (redness, itching) may occur with subcutaneous administration",
    "No significant adverse system effects reported at target research doses"
], ensure_ascii=False)

pinealon['lifestyle_factors'] = "Maintain a balanced diet rich in antioxidants and essential nutrients to support neurological health.\nEngage in regular physical activity and cognitive exercises to reinforce brain plasticity.\nPrioritize consistent sleep schedules and stress management practices.\nConsider timing administration in the morning or early afternoon to optimize cognitive benefits throughout the day."

pinealon['injection_technique'] = "Clean the vial stopper and skin with alcohol swabs; allow to dry completely.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.\nDo not aspirate for subcutaneous injections; inject slowly and steadily.\nRotate injection sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy.\nHold the needle in place for a few seconds before withdrawing to ensure complete dose delivery."

pinealon['references'] = json.dumps([
    {"title": "Biogerontology (Springer)", "description": "Peptide bioregulation of aging: 35-year research overview by Khavinson and Anisimov", "url": "https://pubmed.ncbi.nlm.nih.gov/22072637/"},
    {"title": "Advances in Gerontology (Springer)", "description": "Peptide bioregulators as geroprotectors: experimental studies review", "url": "https://pubmed.ncbi.nlm.nih.gov/22072637/"},
    {"title": "Rejuvenation Research", "description": "Pinealon increases cell viability by suppressing ROS and activating proliferation", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
    {"title": "Biotech Peptides Research Review", "description": "Pinealon mechanism of action: direct DNA interaction and gene regulation", "url": "https://biotechpeptides.com/"},
    {"title": "LIVV Natural Medical Review", "description": "Pinealon in neurological disorders: clinical applications and protocols", "url": "https://livvnatural.com/"},
    {"title": "Innerbody Research", "description": "Pinealon peptide: comprehensive review of benefits, safety, and clinical use", "url": "https://www.innerbody.com/"},
    {"title": "Paragon Sports Medicine", "description": "Pinealon peptide: brain health, memory, and cognitive enhancement research", "url": "https://paragonsportsmedicine.com/"},
    {"title": "Core Peptides Research", "description": "Pinealon effects on neuroprotection, cell vitality, and aging processes", "url": "https://www.corepeptides.com/"},
    {"title": "PMC (PubMed Central)", "description": "Pinealon protects rat offspring from prenatal hyperhomocysteinemia and cognitive deficits", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7468172/"},
    {"title": "Doklady Biological Sciences", "description": "Regulatory peptides protect brain neurons from hypoxia in vivo", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
    {"title": "PubMed", "description": "Effects of synthetic peptides in patients with chronic polymorbidity and organic brain syndrome", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
    {"title": "Advances in Gerontology (Springer)", "description": "Effects of peptides on behavior and caspase-3 activity in brain after carotid artery occlusion", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
    {"title": "Peptide Sciences Research", "description": "Pinealon research: reduction of caspase-3 and free radical damage", "url": "https://www.peptidesciences.com/"},
    {"title": "Recess Rx Clinical Reference", "description": "Pinealon: dosing, mechanism, neuroprotection, and clinical considerations", "url": "https://recessrx.com/"},
    {"title": "Advances in Gerontology", "description": "Clinical efficacy of peptide bioregulators: comprehensive review and safety profile", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
    {"title": "PMC (Subcutaneous Drug Injection Review)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
    {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site; no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
    {"title": "CDC (Subcut Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
    {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
    {"title": "Pure Lab Peptides", "description": "Pinealon (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
], ensure_ascii=False)

pinealon['protocol'] = protocol_markdown

with open(data_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Successfully updated {target_slug} in products.json with protocol markdown.")
