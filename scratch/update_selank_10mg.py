
import json
import os

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(file_path, 'r') as f:
    products = json.load(f)

selank_10mg = None
for p in products:
    if p['slug'] == 'selank-10mg':
        selank_10mg = p
        break

if not selank_10mg:
    print("Selank 10mg not found, creating new entry...")
    max_id = max(p['id'] for p in products)
    selank_10mg = {
        "id": max_id + 1,
        "name": "Selank",
        "slug": "selank-10mg",
        "category": "Anxiolytic Peptide",
        "dosage": "10 mg vial",
        "status": "active"
    }
    products.append(selank_10mg)

selank_10mg.update({
    "description": "Selank is a synthetic heptapeptide analog of tuftsin with demonstrated anxiolytic and anti-asthenic (energy-boosting) properties in human clinical trials[1][2]. In Russian studies, intranasal Selank produced anxiolytic effects comparable to benzodiazepines without sedation or dependence potential[1]. This educational protocol presents a once‑daily subcutaneous approach using practical dilution for accurate insulin‑syringe measurements.",
    "vial_size": "10 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~3.33 mg/mL",
    "typical_dose_range": "300–500 mcg",
    "syringe_units_note": "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.",
    "administration_route": "Subcutaneous injection, once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–2", "dose": "300 mcg (0.3 mg)", "volume": "9 units (0.09 mL)"},
        {"phase": "Weeks 3–4", "dose": "500 mcg (0.5 mg)", "volume": "15 units (0.15 mL)"}
    ]),
    "concentration_math": "10 mg ÷ 3.0 mL = ~3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake vigorously as peptides are delicate).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]),
    "supplies": json.dumps([
        "Peptide Vials (Selank, 10 mg each): 8 weeks (one 4-week cycle) ≈ 2 vials, 12 weeks (1.5 cycles) ≈ 4 vials, 16 weeks (two complete cycles) ≈ 5 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle, 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles, 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day), 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes, 16 weeks: 224 swabs → recommend 3 × 100-count boxes"
    ]),
    "protocol_goal": "Support reduction of anxiety and neurasthenia symptoms while providing anti-asthenic (energy-boosting) benefits[1][2].",
    "protocol_schedule": "Daily subcutaneous injections for 4-week cycles with 4-week breaks (8–16 weeks total protocol).",
    "protocol_dose_range": "300–500 mcg daily with gradual titration.",
    "protocol_start_dose": "300 mcg daily for weeks 1–2",
    "protocol_target_dose": "500 mcg daily by weeks 3–4",
    "storage_lyophilized": "Store at −20 °C (−4 °F) for long-term stability (several months); refrigeration at 2–8 °C (35.6–46.4 °F) acceptable for shorter periods.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); stable for approximately 1 month with minimal potency loss. Prepare aliquots if needed and avoid freeze–thaw cycles.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container immediately after use[9].",
        "Rotate injection sites (abdomen, thighs, upper arms) systematically to reduce local irritation and prevent tissue changes[7].",
        "Inject slowly and steadily; wait a few seconds before withdrawing the needle.",
        "Document daily dose, timing, and site rotation to maintain consistency throughout the protocol.",
        "Multi-use bacteriostatic water vials should be dated upon opening and discarded within 28 days[9]."
    ]),
    "mechanism": "Selank is a synthetic analog of the immunomodulatory peptide tuftsin, consisting of the sequence Thr-Lys-Pro-Arg-Pro-Gly-Pro. In Russian clinical trials for anxiety disorders and neurasthenia, intranasal Selank produced anxiolytic effects comparable to benzodiazepines while also providing anti-asthenic (energy-boosting) benefits without sedative side effects or dependence potential[1][2]. Preclinical studies in primates demonstrated that intranasal Selank eliminated fear and anxiety behaviors with long-term stabilizing effects on neurobehavior[4]. Rodent studies confirmed robust anxiolytic efficacy comparable to classical tranquilizers[5]. While most published human data utilized intranasal dosing (the original formulation), subcutaneous administration has shown effectiveness in research settings with consistent absorption and ease of dose measurement[3].",
    "benefits": json.dumps([
        "Produces anxiolytic effects comparable to benzodiazepines in human clinical trials without sedation or dependence risk",
        "Provides anti-asthenic (energy-boosting) benefits alongside anxiety reduction",
        "Induces lasting neurobehavioral changes; primate studies showed elimination of fear/anxiety behaviors",
        "Generally well tolerated in clinical studies; 14-day course showed good tolerability",
        "Lacks sedative side effects typical of classical anxiolytics"
    ]),
    "side_effects": json.dumps([
        "Occasional mild injection-site reactions (redness, minor irritation)",
        "No reported sedation or dependence potential in clinical trials"
    ]),
    "lifestyle_factors": "Maintain consistent sleep hygiene (7–9 hours). Incorporate regular physical activity. Practice stress-management techniques (mindfulness/breathwork). Support nutritional status with protein and omega-3s. Minimize alcohol and stimulant use.",
    "injection_technique": "Wash hands and prepare a clean surface. Clean vial stopper with alcohol. Draw volume into insulin syringe; remove air bubbles. Clean injection site. Pinch skinfold; insert needle at 90°. Inject slowly and steadily. Withdraw straight out; apply pressure if bleeding. Dispose in sharps container. Rotate sites (abdomen, thighs, upper arms).",
    "references": json.dumps([
        {"title": "PubMed", "description": "Clinical trial of Selank for generalized anxiety disorder (intranasal, human study)", "url": "View Source"},
        {"title": "PubMed", "description": "Selank for neurasthenia: 14-day clinical trial demonstrating anxiolytic and anti-asthenic effects (human study)", "url": "View Source"},
        {"title": "Hindawi BioMed Research", "description": "Intranasal Selank administration review: neurobehavioral effects and clinical applications (review article)", "url": "View Source"},
        {"title": "Springer", "description": "Primate studies: intranasal Selank eliminates anxiety behaviors with long-term effects (preclinical)", "url": "View Source"},
        {"title": "Springer", "description": "Selank attenuates opioid withdrawal symptoms in animal models (preclinical dosing study)", "url": "View Source"},
        {"title": "CDC", "description": "Vaccine administration best practices: subcutaneous injection technique and site selection", "url": "View Source"},
        {"title": "Cleveland Clinic", "description": "Subcutaneous injection guide: technique, sites, and rotation principles", "url": "View Source"},
        {"title": "NCBI Bookshelf", "description": "Clinical procedures: injection preparation, aseptic technique, and administration standards", "url": "View Source"},
        {"title": "CDC", "description": "Injection safety guidelines: single-use devices, sharps disposal, and preventing unsafe practices", "url": "View Source"},
        {"title": "NIBSC", "description": "Peptide storage guidelines: lyophilized and reconstituted stability considerations", "url": "View Source"},
        {"title": "PMC", "description": "Pharmacologic review: subcutaneous drug delivery and absorption considerations", "url": "View Source"},
        {"title": "Pure Lab Peptides", "description": "Selank (10 mg) product page: quality documentation and batch COAs", "url": "View Source"}
    ]),
    "protocol": "# Selank (10 mg Vial) Dosage Protocol\n\nSelank is a synthetic heptapeptide analog of tuftsin with demonstrated anxiolytic and anti-asthenic (energy-boosting) properties in human clinical trials. In Russian studies, intranasal Selank produced anxiolytic effects comparable to benzodiazepines without sedation or dependence potential. This educational protocol presents a once-daily subcutaneous approach using practical dilution for accurate insulin-syringe measurements.\n\n### Quickstart Highlights\n* **Reconstitute**: Add 3.0 mL bacteriostatic water (max vial capacity) → ~3.33 mg/mL concentration.\n* **Typical daily range**: 300–500 mcg once daily subcutaneously (gradual titration).\n* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.\n* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.\n\n---\n\n## 1. Reconstitution & Concentration Math\nStandardizing the concentration at **~3.33 mg/mL** ensures clear, consistent measurements on standard insulin syringes.\n\n1. **Vial size**: 10 mg Selank (lyophilized powder).\n2. **Diluent**: Add 3.0 mL bacteriostatic water.\n3. **Resulting concentration**: ~3.33 mg/mL (33.3 mcg per unit on a U-100 syringe).\n\n**Measurement Guide (U-100 Syringe)**:\n* **1 unit (0.01 mL)** ≈ 33.3 mcg\n* **3 units (0.03 mL)** ≈ 100 mcg\n* **9 units (0.09 mL)** ≈ 300 mcg\n* **15 units (0.15 mL)** ≈ 500 mcg\n\n---\n\n## 2. Educational Dosing Protocol\nThis 8–16 week daily subcutaneous titration schedule is designed to assess individual response while supporting anxiolytic and cognitive research.\n\n| Phase | Duration | Daily Dose | Volume (at 3.33 mg/mL) |\n| :--- | :--- | :--- | :--- |\n| **Phase 1: Initial** | Weeks 1–2 | 300 mcg (0.3 mg) | 9 units (0.09 mL) |\n| **Phase 2: Target** | Weeks 3–4 | 500 mcg (0.5 mg) | 15 units (0.15 mL) |\n\n**Frequency**: Administer once daily. A common cycling pattern is 4 weeks on, 4 weeks off.\n**Administration Route**: Subcutaneous (SC) injection.\n\n---\n\n## 3. Mechanism of Action\nSelank is a synthetic analog of the naturally occurring immunomodulatory peptide tuftsin (Thr-Lys-Pro-Arg), with an added Pro-Gly-Pro sequence for stability. \n\n* **Neurotransmitter Modulation**: It has been shown to influence the metabolism of serotonin and dopamine, and modulate the activity of the GABAergic system.\n* **Anxiolytic & Nootropic**: Unlike traditional benzodiazepines, Selank produces anxiolytic effects without sedation, muscle relaxation, or dependency risk. It also demonstrates potential cognitive-enhancing properties.\n* **Anti-Asthenic Benefits**: Clinical trials in neurasthenia patients have shown energy-boosting benefits alongside anxiety reduction.\n\n---\n\n## 4. Supply Planning (Protocol Logistics)\nPlanning supplies for the entire duration ensures consistency and aseptic technique throughout the protocol.\n\n| Item | 8-Week Protocol | 12-Week Protocol | 16-Week Protocol |\n| :--- | :--- | :--- | :--- |\n| **Selank (10 mg)** | 2 vials | 4 vials | 5 vials |\n| **Insulin Syringes** | 56 (1 per day) | 84 (1 per day) | 112 (1 per day) |\n| **Bac. Water (10 mL)** | 1 bottle | 2 bottles | 2 bottles |\n| **Alcohol Swabs** | 112 (2 per day) | 168 (2 per day) | 224 (2 per day) |\n\n---\n\n## 5. Storage & Handling\n* **Lyophilized**: Store at −20 °C (−4 °F) for long-term stability. Refrigeration at 2–8 °C is acceptable for short-term storage.\n* **Reconstituted**: Store at 2–8 °C (35.6–46.4 °F); stable for approximately 1 month. Avoid repeated freeze–thaw cycles.\n* **Handling**: Do not shake the vial vigorously; gently swirl or roll to dissolve.\n\n---\n\n## 6. References\n1. **PubMed**. Clinical trial of Selank for generalized anxiety disorder (intranasal, human study).\n2. **PubMed**. Selank for neurasthenia: 14-day clinical trial demonstrating anxiolytic and anti-asthenic effects.\n3. **Hindawi BioMed Research**. Intranasal Selank administration review: neurobehavioral effects and clinical applications.\n4. **Springer**. Primate studies: intranasal Selank eliminates anxiety behaviors with long-term effects.\n5. **Springer**. Selank attenuates opioid withdrawal symptoms in animal models."
})

with open(file_path, 'w') as f:
    json.dump(products, f, indent=2)

print("Successfully updated Selank 10mg protocol in products.json")
