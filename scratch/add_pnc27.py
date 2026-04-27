# -*- coding: utf-8 -*-
import json
import os

new_product = {
    "id": 114,
    "name": "PNC-27",
    "slug": "pnc-27-30mg",
    "category": "Anticancer Peptide",
    "dosage": "30 mg vial",
    "price": None,
    "status": "active",
    "description": "PNC-27 is a synthetic 32-amino-acid peptide containing an HDM-2-binding domain linked to a membrane-penetrating sequence, studied preclinically for its selective cytotoxicity toward cancer cells expressing abnormal p53/HDM-2 complexes[1][2]. No human clinical trials exist, and the FDA explicitly warns that PNC-27 products are unapproved and lack established safety data[3].",
    "image_url": None,
    "vial_size": "30 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "10 mg/mL",
    "typical_dose_range": "100–500 mcg",
    "syringe_units_note": "At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.",
    "administration_route": "Subcutaneous, once daily",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–2", "dose": "100 mcg (0.10 mg)", "volume": "1 unit (0.01 mL)"},
        {"phase": "Weeks 3–4", "dose": "200 mcg (0.20 mg)", "volume": "2 units (0.02 mL)"},
        {"phase": "Weeks 5–8", "dose": "300 mcg (0.30 mg)", "volume": "3 units (0.03 mL)"},
        {"phase": "Weeks 9–12", "dose": "400 mcg (0.40 mg)", "volume": "4 units (0.04 mL)"},
        {"phase": "Weeks 13–16", "dose": "500 mcg (0.50 mg)", "volume": "5 units (0.05 mL)"}
    ]),
    "concentration_math": "30 mg ÷ 3.0 mL = 10 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]),
    "supplies": json.dumps([
        "PNC-27 Vials (30 mg each): 8 weeks ≈ 1 vial, 12 weeks ≈ 1 vial, 16 weeks ≈ 2 vials",
        "Insulin Syringes (U-100 or 30/50-unit for precision): 1/day",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day.",
        "Sharps container — for safe disposal of used syringes"
    ]),
    "protocol_goal": "Educational exploration of a p53-derived peptide studied preclinically for selective cancer-cell membrane disruption[1][2].",
    "protocol_schedule": "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).",
    "protocol_dose_range": "100–500 mcg daily with gradual titration.",
    "protocol_start_dose": "100 mcg daily for 1–2 weeks; increase by ~100 mcg every 2 weeks as tolerated.",
    "protocol_target_dose": "300–500 mcg daily by Weeks 5–16.",
    "storage_lyophilized": "Store at −20 °C (−4 °F) or colder (−80 °C / −112 °F ideal) in dry, dark conditions; short-term refrigeration at 2–8 °C (35.6–46.4 °F) is acceptable for days to weeks.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within approximately 30 days and avoid freeze-thaw.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Regulatory Warning: PNC-27 has no FDA approval and no established human safety data[3]."
    ]),
    "mechanism": "PNC-27 is a chimeric peptide consisting of a segment derived from the p53 tumor suppressor protein (residues 12–26) fused to a membrane-penetrating leader sequence[1]. Preclinical studies indicate that PNC-27 selectively binds to HDM-2 expressed on the surface of cancer cells, inducing membrane destabilization and necrotic cell death while sparing normal cells[2][6]. Research in mouse tumor models has demonstrated inhibition of cancer cell growth via intraperitoneal administration[4]. No human clinical studies have been conducted, and all dosing protocols remain theoretical extrapolations from preclinical work.",
    "benefits": json.dumps([
        "Preclinical studies suggest selective cytotoxicity toward cancer cells expressing abnormal p53/HDM-2 while sparing normal cells[2][6]",
        "Mechanism involves direct membrane lysis rather than apoptosis in affected cells[7]"
    ]),
    "side_effects": json.dumps([
        "No human safety data: The FDA explicitly warns that PNC-27 safety and efficacy have not been established[3]",
        "Possible injection-site reactions (redness, irritation) may occur with subcutaneous administration"
    ]),
    "lifestyle_factors": "Maintain a balanced, nutrient-dense diet to support overall metabolic function.\n\nPrioritize adequate sleep and stress management for immune and recovery support.\n\nConsult qualified healthcare professionals before any experimental peptide use.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[8].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[9].\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10].",
    "references": json.dumps([
        {"title": "Journal of Biomedical Science (2017)", "description": "Review of therapeutic peptides; PNC-27 mechanism and cancer cell selectivity", "url": "https://jbiomedsci.biomedcentral.com/articles/10.1186/s12929-017-0328-2"},
        {"title": "Cancer Chemotherapy and Pharmacology (2010)", "description": "PNC-27 induces tumor cell membrane lysis; preclinical mechanism study", "url": "https://pubmed.ncbi.nlm.nih.gov/20300762/"},
        {"title": "FDA Drug Safety Communication (2015)", "description": "Warning: PNC-27 is unapproved; safety not established", "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-warns-consumers-not-use-pnc-27-products"},
        {"title": "International Journal of Cancer (2006)", "description": "PNC-28 (related peptide) blocks pancreatic cancer growth in vivo", "url": "https://pubmed.ncbi.nlm.nih.gov/16281206/"},
        {"title": "Peptide Sciences", "description": "Peptide storage guidelines: lyophilized and reconstituted stability", "url": "https://www.peptidesciences.com/blog/peptide-storage/"},
        {"title": "BMC Cancer (2008)", "description": "PNC-27 selectively kills cancer cells via HDM-2 binding and membrane disruption", "url": "https://bmccancer.biomedcentral.com/articles/10.1186/1471-2407-8-154"},
        {"title": "PubMed (2012)", "description": "PNC-27 peptide induces necrosis via direct membrane lysis mechanism", "url": "https://pubmed.ncbi.nlm.nih.gov/22460627/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site guidance)", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "National Hemophilia Foundation (2021)", "description": "Subcutaneous injection guidelines: needle length, angle, site preparation", "url": "https://www.hemophilia.org/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides", "description": "PNC-27 (30 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]),
    "protocol": "# PNC-27 (30 mg Vial) Dosage Protocol\n\n## Quickstart Highlights\nPNC-27 is a synthetic 32‑amino‑acid peptide containing an HDM‑2‑binding domain linked to a membrane‑penetrating sequence, studied preclinically for its selective cytotoxicity toward cancer cells expressing abnormal p53/HDM‑2 complexes[1][2]. No human clinical trials exist, and the FDA explicitly warns that PNC-27 products are unapproved and lack established safety data[3]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements.\n\n* **Reconstitute**: Add 3.0 mL bacteriostatic water → 10 mg/mL concentration.\n* **Typical daily range**: 100–500 mcg once daily (gradual titration).\n* **Easy measuring**: At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U‑100 insulin syringe.\n* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.\n\n## Dosing & Reconstitution Guide\n*Educational guide for reconstitution and daily dosing*\n\n### Standard / Gradual Approach (3 mL = 10 mg/mL)\n| Week | Daily Dose (mcg) | Units (per injection) (mL) |\n| :--- | :--- | :--- |\n| Weeks 1–2 | 100 mcg (0.10 mg) | 1 unit (0.01 mL) |\n| Weeks 3–4 | 200 mcg (0.20 mg) | 2 units (0.02 mL) |\n| Weeks 5–8 | 300 mcg (0.30 mg) | 3 units (0.03 mL) |\n| Weeks 9–12 | 400 mcg (0.40 mg) | 4 units (0.04 mL) |\n| Weeks 13–16 | 500 mcg (0.50 mg) | 5 units (0.05 mL) |\n\n**Frequency:** Inject once daily subcutaneously. For ≤10‑unit (≤0.10 mL) administrations, consider 30‑ or 50‑unit insulin syringes for improved readability.\n\n**Critical Note:** No authoritative human dosing exists for PNC-27. The FDA warns that PNC-27 safety has not been established[3]. Any dosing above a few hundred micrograms per day is purely speculative[4].\n\n### Reconstitution Steps\n1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.\n2. Inject slowly down the vial wall; avoid foaming.\n3. Gently swirl/roll until dissolved (do not shake).\n4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.\n\n> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.\n\n## Supplies Needed\n*Plan based on an 8–16 week daily protocol with gradual titration.*\n\n* **Peptide Vials (PNC-27, 30 mg each)**:\n  * 8 weeks ≈ 1 vial (~15–20 mg total used)\n  * 12 weeks ≈ 1 vial (~25 mg total used)\n  * 16 weeks ≈ 2 vials (~35–40 mg total used)\n* **Insulin Syringes (U‑100 or 30/50‑unit for precision)**:\n  * Per week: 7 syringes (1/day)\n  * 8 weeks: 56 syringes\n  * 12 weeks: 84 syringes\n  * 16 weeks: 112 syringes\n* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.\n  * 8 weeks (1 vial): 3 mL → 1 × 10 mL bottle\n  * 12 weeks (1 vial): 3 mL → 1 × 10 mL bottle\n  * 16 weeks (2 vials): 6 mL → 1 × 10 mL bottle\n* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.\n  * Per week: 14 swabs (2/day)\n  * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes\n  * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes\n  * 16 weeks: 224 swabs → recommend 3 × 100‑count boxes\n\n<SupplierLinks\n  peptide={{ name: \"PNC 27 30mg vial - PNC 27 dosage protocol\", link: \"https://purelabpeptides.com/product/pnc-27-30mg/?wpam_id=14\" }}\n  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}\n  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}\n  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}\n/>\n\n## Protocol Overview\n*Concise summary of the once‑daily regimen.*\n\n* **Goal:** Educational exploration of a p53‑derived peptide studied preclinically for selective cancer‑cell membrane disruption[1][2].\n* **Schedule:** Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).\n* **Dose Range:** 100–500 mcg daily with gradual titration.\n* **Reconstitution:** 3.0 mL per 30 mg vial (10 mg/mL) for simplified unit measurements.\n* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.\n\n## Dosing Protocol\n*Suggested daily titration approach.*\n\n* **Start:** 100 mcg daily for 1–2 weeks; increase by ~100 mcg every 2 weeks as tolerated.\n* **Target:** 300–500 mcg daily by Weeks 5–16.\n* **Frequency:** Once per day (subcutaneous).\n* **Cycle Length:** 8–12 weeks; optional extension to 16 weeks.\n* **Timing:** Any consistent time; rotate injection sites.\n\n## Storage Instructions\n*Proper storage preserves peptide quality[5].*\n\n* **Lyophilized:** Store at −20 °C (−4 °F) or colder (−80 °C / −112 °F ideal) in dry, dark conditions; short‑term refrigeration at 2–8 °C (35.6–46.4 °F) is acceptable for days to weeks.\n* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within approximately 30 days and avoid freeze–thaw.\n* *Allow vials to reach room temperature before opening to reduce condensation uptake.*\n\n## Important Notes\n*Practical considerations for consistency and safety.*\n\n* Use new sterile insulin syringes; dispose in a sharps container.\n* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.\n* Inject slowly; wait a few seconds before withdrawing the needle.\n* Document daily dose and site rotation to maintain consistency.\n* **Regulatory Warning:** PNC-27 has no FDA approval and no established human safety data[3]. This information is strictly educational.\n\n## How This Works\nPNC-27 is a chimeric peptide consisting of a segment derived from the p53 tumor suppressor protein (residues 12–26) fused to a membrane‑penetrating leader sequence[1]. Preclinical studies indicate that PNC-27 selectively binds to HDM‑2 expressed on the surface of cancer cells, inducing membrane destabilization and necrotic cell death while sparing normal cells[2][6]. Research in mouse tumor models has demonstrated inhibition of cancer cell growth via intraperitoneal administration[4]. No human clinical studies have been conducted, and all dosing protocols remain theoretical extrapolations from preclinical work.\n\n## Potential Benefits & Side Effects\n*Observations from preclinical literature only—no human data available.*\n\n* Preclinical studies suggest selective cytotoxicity toward cancer cells expressing abnormal p53/HDM‑2 while sparing normal cells[2][6].\n* Mechanism involves direct membrane lysis rather than apoptosis in affected cells[7].\n* **No human safety data:** The FDA explicitly warns that PNC-27 safety and efficacy have not been established[3].\n* Possible injection‑site reactions (redness, irritation) may occur with subcutaneous administration.\n\n## Lifestyle Factors\n*General supportive strategies (not specific to PNC-27).*\n\n* Maintain a balanced, nutrient‑dense diet to support overall metabolic function.\n* Prioritize adequate sleep and stress management for immune and recovery support.\n* Consult qualified healthcare professionals before any experimental peptide use.\n\n## Injection Technique\n*General subcutaneous guidance from clinical best‑practice resources[8][9].*\n\n* Clean the vial stopper and skin with alcohol; allow to dry.\n* Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[8].\n* Do not aspirate for subcutaneous injections; inject slowly and steadily[9].\n* Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10].\n\n## Recommended Source\nWe recommend **Pure Lab Peptides** for high‑purity PNC-27 (30 mg).\n\n### Why Pure Lab Peptides?\n* High‑purity, third‑party‑tested lots with batch COAs.\n* Consistent, ISO‑aligned handling and documentation.\n* Reliable fulfillment to maintain cold‑chain integrity.\n\n[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/pnc-27-30mg/?wpam_id=14)\n\n***\n\n**Important Note:** This content is for educational purposes only and is not medical advice. PNC-27 is an unapproved experimental compound with no established human safety or efficacy data[3].\n"
}

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
with open(file_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

# Append the new product
products.append(new_product)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Successfully added {new_product['name']} to products.json")
