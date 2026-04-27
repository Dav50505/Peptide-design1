import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

# MOTS-C 5mg new data
new_mots_c = {
    "id": 48,
    "name": "MOTS-C",
    "slug": "mots-c-5mg",
    "variant": "5 mg Vial",
    "category": "Mitochondrial Peptide",
    "status": "active",
    "description": "MOTS-C is a 16‑amino-acid mitochondrial‑derived peptide encoded in the mtDNA 12S rRNA region[1][2]. Discovered in 2015, it enhances metabolic homeostasis through AMPK activation[1][3], increases sharply with exercise (~12‑fold in muscle)[3], and declines with age. This educational protocol presents a once‑daily subcutaneous approach aligned with preclinical findings and emerging clinical use.",
    "vial_size": "5 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~1.67 mg/mL",
    "typical_dose_range": "500–1500 mcg once daily (gradual titration from 500 mcg)",
    "syringe_units_note": "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 2–4 weeks.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake vigorously).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 2–4 weeks[12]."
    ]),
    "dosing_phases": json.dumps([
        {"week": "Weeks 1–2", "dose": "500 mcg (0.5 mg)", "units": "30 units", "volume": "0.30 mL"},
        {"week": "Weeks 3–4", "dose": "1000 mcg (1.0 mg)", "units": "60 units", "volume": "0.60 mL"},
        {"week": "Weeks 5–6", "dose": "1500 mcg (1.5 mg)", "units": "90 units", "volume": "0.90 mL"},
        {"week": "Weeks 7–8", "dose": "2000 mcg (2.0 mg)", "units": "120 units", "notes": "two 60‑unit injections"}
    ]),
    "supplies": json.dumps([
        "Peptide Vials (MOTS-C, 5 mg each): 8 weeks ≈ 12 vials / 12 weeks ≈ 18 vials / 16 weeks ≈ 24 vials",
        "Insulin Syringes (U‑100): 8 weeks: 56 syringes / 12 weeks: 84 syringes / 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): 8 weeks: 4 bottles / 12 weeks: 6 bottles / 16 weeks: 8 bottles",
        "Alcohol Swabs: 8 weeks: 112 swabs / 12 weeks: 168 swabs / 16 weeks: 224 swabs"
    ]),
    "protocol_goal": "Support metabolic homeostasis, enhance insulin sensitivity, and promote healthy aging through AMPK activation[1][2].",
    "protocol_schedule": "Daily subcutaneous injections for 4–8 weeks, followed by an equal‑length break (cycling approach).",
    "protocol_dose_range": "500–2000 mcg daily with gradual titration over weeks.",
    "protocol_start_dose": "500 mcg (0.5 mg) daily",
    "protocol_target_dose": "1500–2000 mcg (1.5–2.0 mg) daily",
    "storage_lyophilized": "Store at −20 °C (−4 °F) in dry, dark conditions with desiccant; stable for months to years when frozen.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 2–4 weeks for optimal potency (studies show >99% purity for first 1–2 weeks, ~98% by 30 days)[12].",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation and lipohypertrophy risk[9].",
        "Inject slowly; wait a few seconds before withdrawing the needle to ensure complete delivery.",
        "Document daily dose, time, and site rotation to maintain consistency and monitor response.",
        "If doses fall below 30 units (0.30 mL), consider using 50‑unit or 30‑unit insulin syringes for improved readability.",
        "For 2.0 mg doses exceeding single‑syringe capacity (>100 units), split into two separate injections or use 2.0 mL reconstitution."
    ]),
    "mechanism": "MOTS-C is a mitochondrial‑derived peptide that activates AMPK‑driven metabolic pathways to enhance glucose uptake, increase fat oxidation, and reduce lipid accumulation in muscle and adipose tissue[1][2]. Preclinical studies demonstrate that daily MOTS-C administration (5 mg/kg i.p. in mice) prevents diet‑induced obesity and insulin resistance[2], while short 7‑day courses restore insulin sensitivity in aged mice to youthful levels. Unlike metformin (which acts primarily in the liver), MOTS-C directly targets skeletal muscle and fat tissues[2]. The peptide also translocates to the nucleus under metabolic stress to regulate nuclear gene expression[4]. Endogenous MOTS-C levels rise sharply with exercise (~12‑fold increase in muscle)[3] and decline with age, suggesting therapeutic potential for age‑related metabolic decline.",
    "benefits": json.dumps([
        "Enhanced insulin sensitivity and glucose metabolism in muscle and fat tissue[1][2]",
        "Increased fat oxidation and reduced diet‑induced obesity in animal models[2]",
        "Improved exercise capacity and muscle homeostasis during aging[3]",
        "Modest lifespan extension in rodents with intermittent dosing (15 mg/kg 3×/week)[2]",
        "No stimulation of IGF-1 or adverse effects on glucose tolerance (contrast with growth hormone)",
        "Well-tolerated in animal studies with no severe adverse effects at typical doses"
    ]),
    "side_effects": json.dumps([
        "Mild injection‑site reactions (temporary redness, inflammation, or bruising) reported anecdotally",
        "No severe adverse effects or organ toxicity observed in preclinical studies at standard doses[6]",
        "Long‑term human safety data not established; chronic continuous use beyond 8 weeks remains uncharacterized",
        "Theoretical risk of downregulation with prolonged daily use; cycling approach (4–8 weeks on, equal time off) recommended"
    ]),
    "lifestyle_factors": "Pair with a balanced, protein‑forward diet tailored to energy needs; MOTS-C enhances nutrient partitioning and fat utilization.\n\nCombine resistance training and aerobic activity to reinforce AMPK activation and metabolic adaptations[3].\n\nPrioritize 7–9 hours of quality sleep; MOTS-C may support mitochondrial function, but recovery remains essential.\n\nManage stress through mindfulness or relaxation practices; chronic stress can impair metabolic benefits.\n\nMaintain hydration and consider timing injections around fasted periods (e.g., morning before breakfast) to mimic exercise‑induced patterns.",
    "injection_technique": "Clean the vial stopper and injection site with alcohol swab; allow to air‑dry.\n\nPinch a skinfold (1–2 inches) at the chosen site; insert the needle at 45–90° into subcutaneous tissue[7][8].\n\nDo not aspirate for subcutaneous injections[7]; inject slowly and steadily over 2–5 seconds.\n\nWithdraw needle at same angle; apply gentle pressure with clean cotton ball or alcohol pad (do not rub)[9].\n\nRotate sites systematically (abdomen at least 2 inches from navel, outer thighs, upper arms) to avoid lipohypertrophy or scar tissue[9].\n\nAllow refrigerated solution to reach room temperature for 5–10 minutes before injection to reduce sting.\n\nDispose of used syringe immediately into puncture‑proof sharps container; do not recap needle[9].",
    "references": json.dumps([
        {"title": "Journal of Translational Medicine (2023)", "description": "Wan W, et al. Mitochondria‑derived peptide MOTS‑c: effects and mechanisms related to stress, metabolism and aging", "url": "https://translational-medicine.biomedcentral.com/articles/10.1186/s12967-023-04022-y"},
        {"title": "Cell Metabolism (2015)", "description": "Lee C, et al. The mitochondrial‑derived peptide MOTS‑c promotes metabolic homeostasis and reduces obesity and insulin resistance (PMID: 25738459)", "url": "https://pubmed.ncbi.nlm.nih.gov/25738459/"},
        {"title": "Nature Communications (2021)", "description": "Reynolds JC, et al. MOTS‑c is an exercise‑induced mitochondrial‑encoded regulator of age‑dependent physical decline and muscle homeostasis (DOI: 10.1038/s41467-020-20790-0)", "url": "https://www.nature.com/articles/s41467-020-20790-0"},
        {"title": "Cell Metabolism (2018)", "description": "Kim KH, et al. The Mitochondrial‑Encoded Peptide MOTS‑c Translocates to the Nucleus to Regulate Nuclear Gene Expression in Response to Metabolic Stress (PMID: 29983246)", "url": "https://pubmed.ncbi.nlm.nih.gov/29983246/"},
        {"title": "Rapid Communications in Mass Spectrometry (2019)", "description": "Knoop A, et al. Development of an MS‑based detection method for the mitochondrion‑derived peptide MOTS‑c in plasma for doping control (DOI: 10.1002/rcm.8337)", "url": "https://onlinelibrary.wiley.com/doi/abs/10.1002/rcm.8337"},
        {"title": "Alzheimer’s Drug Discovery Foundation (2021)", "description": "Cognitive Vitality Profile: MOTS‑c (evidence review detailing preclinical findings and safety)", "url": "https://www.alzdiscovery.org/cognitive-vitality/ratings/mots-c"},
        {"title": "CDC", "description": "Vaccine Administration: Administering Vaccines (subcutaneous route guidance; angle, site, no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "CDC", "description": "Subcutaneous Injection Technique (PDF diagram and site guidance)", "url": "https://www.cdc.gov/vaccines/pubs/pinkbook/downloads/appendices/D/injection-route.pdf"},
        {"title": "NCBI Bookshelf", "description": "Best Practices for Injections: asepsis, preparation, administration, and site rotation", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "PMC (Pharmacologic Review)", "description": "Pharmacologic considerations of the subcutaneous route for biologics and peptides", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Bachem", "description": "Handling and Storage Guidelines for Peptides (manufacturer best‑practices for lyophilized and reconstituted peptides)", "url": "https://www.bachem.com/service-support/peptide-handling-storage/"},
        {"title": "Peptide Crafters (2025)", "description": "Stability Study of MOTS‑c Peptide Following Reconstitution and Refrigerated Storage (lab report with purity data over 30 days)", "url": "https://peptidecrafters.com/mots-c-stability-study"},
        {"title": "GenScript", "description": "Peptide Storage and Handling Guidelines (freeze‑thaw considerations and best practices)", "url": "https://www.genscript.com/peptide-storage-and-handling-guidelines.html"},
        {"title": "Sigma‑Aldrich", "description": "Handling and Storage Guidelines for Peptides and Proteins (moisture control, temperature recommendations)", "url": "https://www.sigmaaldrich.com/technical-documents/articles/biology/peptide-storage-and-handling.html"},
        {"title": "Pure Lab Peptides", "description": "MOTS‑C (5 mg) product page (high‑purity research peptide with batch documentation)", "url": "https://purelabpeptides.com/products/mots-c-5mg"}
    ])
}

found = False
for i, p in enumerate(products):
    if p['slug'] == "mots-c-5mg":
        # Overwrite with new data, keeping original ID if necessary (but here we specify 48)
        products[i].update(new_mots_c)
        found = True
        break

if not found:
    products.append(new_mots_c)

with open(filepath, 'w') as f:
    json.dump(products, f, indent=2)

print(f"Successfully updated {new_mots_c['slug']} in products.json")
