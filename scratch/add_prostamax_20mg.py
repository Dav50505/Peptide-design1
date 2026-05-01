# -*- coding: utf-8 -*-
import json
import os

new_product = {
    "id": 117,
    "name": "Prostamax",
    "slug": "prostamax-20mg",
    "category": "Bioregulatory Peptide",
    "dosage": "20 mg vial",
    "price": None,
    "status": "active",
    "description": "Prostamax is a synthetic tetrapeptide bioregulator (Lys-Glu-Asp-Pro / KEDP) derived from prostate tissue peptide complex research. Short peptides of this class have been studied for their ability to modulate gene expression through epigenetic interactions with chromatin and histones. Preclinical rat models of prostatitis showed that IM administration of KEDP reduced inflammatory markers and helped prevent fibrotic changes in prostate tissue.",
    "image_url": None,
    "vial_size": "20 mg",
    "bac_water_amount": "2.0 mL",
    "concentration": "10 mg/mL",
    "typical_dose_range": "500 mcg–1 mg",
    "syringe_units_note": "At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg (0.1 mg) on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: refrigerate at 4 °C (39.2 °F) short-term or freeze at −20 °C (−4 °F) long-term; after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 2 weeks.",
    "administration_route": "Intramuscular (IM), once daily",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–2", "dose": "500 mcg (0.5 mg)", "volume": "5 units (0.05 mL)"},
        {"phase": "Weeks 3–4", "dose": "750 mcg (0.75 mg)", "volume": "7.5 units (0.075 mL)"},
        {"phase": "Weeks 5–8", "dose": "1,000 mcg (1 mg)", "volume": "10 units (0.10 mL)"},
        {"phase": "Weeks 9–12 (optional extension)", "dose": "1,000 mcg (1 mg)", "volume": "10 units (0.10 mL)"}
    ]),
    "concentration_math": "20 mg ÷ 2.0 mL = 10 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 2 weeks."
    ]),
    "supplies": json.dumps([
        "Peptide Vials (Prostamax, 20 mg each): 8 weeks ≈ 2 vials (~40 mg total at ~0.7 mg/day average); 12 weeks ≈ 3 vials (~60 mg total); 16 weeks ≈ 4 vials (~80 mg total at ~1 mg/day maintenance)",
        "Insulin Syringes (U-100, 30- or 50-unit recommended for precision): 1/day; 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 2.0 mL per vial for reconstitution. 8 weeks (2 vials): 4 mL → 1 × 10 mL bottle; 12 weeks (3 vials): 6 mL → 1 × 10 mL bottle; 16 weeks (4 vials): 8 mL → 1 × 10 mL bottle",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day); 8 weeks: 112 swabs → recommend 2 × 100-count boxes; 12 weeks: 168 swabs → recommend 2 × 100-count boxes; 16 weeks: 224 swabs → recommend 3 × 100-count boxes"
    ]),
    "protocol_goal": "Support prostate tissue health and function through bioregulatory peptide signaling[1][2].",
    "protocol_schedule": "Daily intramuscular injections for 8–12 weeks (extend to 16 weeks if desired).",
    "protocol_dose_range": "500 mcg–1 mg daily with gradual titration.",
    "protocol_start_dose": "500 mcg (0.5 mg) daily; increase by ~250 mcg every 2 weeks as tolerated.",
    "protocol_target_dose": "1 mg daily by Weeks 5–8.",
    "storage_lyophilized": "Short-term: Refrigerate at 4 °C (39.2 °F) in dry, dark conditions. Long-term: Store at −20 °C (−4 °F) for extended stability.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within approximately 2 weeks and avoid freeze–thaw cycles.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes or appropriate IM syringes; dispose in a sharps container.",
        "Rotate injection sites among large muscle groups (deltoid, vastus lateralis, gluteus) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "For volumes ≤10 units, use 30- or 50-unit syringes for better precision.",
        "Document daily dose and site rotation to maintain consistency."
    ]),
    "mechanism": "Prostamax (KEDP) belongs to the class of short bioregulatory peptides studied by Khavinson and colleagues. These tetrapeptides are proposed to modulate gene expression through epigenetic mechanisms, interacting with chromatin structure and histone proteins[3][4]. In aged human lymphocytes, KEDP has been observed to cause pericentromeric chromatin decondensation, potentially reactivating suppressed genes[3]. Preclinical rat models of prostatitis showed that IM administration of KEDP reduced inflammatory markers and helped prevent fibrotic changes in prostate tissue[1][2].",
    "benefits": json.dumps([
        "In rat prostatitis models, IM KEDP administration reduced inflammation and supported tissue normalization over treatment periods of 15–60 days[1]",
        "Studies in benign prostatic hyperplasia (BPH) models showed favorable effects on prostate weight and histological parameters[2]",
        "Short bioregulatory peptides of this class generally show favorable tolerability profiles in preclinical work[4]"
    ]),
    "side_effects": json.dumps([
        "Potential for mild injection-site reactions (redness, tenderness) as with any IM administration; rotate sites to minimize",
        "Note: Human clinical trial data are not yet published; dosing is extrapolated from animal models"
    ]),
    "lifestyle_factors": "Maintain a balanced diet rich in vegetables, healthy fats, and adequate protein.\n\nRegular physical activity supports circulation and overall metabolic health.\n\nAdequate hydration and limiting alcohol/caffeine may support urinary function.\n\nPrioritize sleep and stress management to support immune and hormonal balance.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry completely.\nFor IM injection, use a 22–25 gauge, 1–1.5 inch needle inserted at 90° into a large muscle (deltoid, vastus lateralis, or gluteus)[5].\nAspiration before IM injection is no longer routinely recommended for most sites[7].\nInject slowly and steadily; wait briefly before withdrawing.\nRotate sites systematically to avoid muscle irritation or fibrosis[9].\nAlternative (SC): If subcutaneous route is preferred, use a 23–25 gauge, 5/8 inch needle at 45° into fatty tissue[6].",
    "references": json.dumps([
        {"title": "Modern Research in Inflammation (2013)", "description": "Experimental study of Prostamax efficiency in chronic aseptic prostatitis therapy and complications", "url": "https://www.scirp.org/journal/mri/"},
        {"title": "Modern Research in Inflammation (2014)", "description": "Experimental study of tetrapeptide Lysyl-Glutamyl-Aspartyl-Proline in benign prostatic hyperplasia model", "url": "https://www.scirp.org/journal/mri/"},
        {"title": "Bulletin of Experimental Biology and Medicine (2004)", "description": "Effects of short peptides on lymphocyte chromatin in senile subjects (KEDP and chromatin decondensation)", "url": "https://pubmed.ncbi.nlm.nih.gov/15514758/"},
        {"title": "Stem Cell Reviews and Reports (2020)", "description": "Peptide regulation of cell differentiation: epigenetic mechanisms of short bioregulatory peptides", "url": "https://pubmed.ncbi.nlm.nih.gov/32638272/"},
        {"title": "CDC", "description": "Vaccine administration: Intramuscular (IM) injection guidelines for adults", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "CDC (Subcut Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "CDC", "description": "Vaccine administration: During vaccination (aspiration guidance, aseptic technique)", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "NIBSC (MHRA)", "description": "Peptide handling, dissolution, and storage best practices", "url": "https://www.nibsc.org/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "CDC", "description": "General best practices for immunization: injection technique and safety", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides", "description": "Prostamax (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]),
    "protocol": "# Prostamax (20 mg Vial) Dosage Protocol\n\n## Quickstart Highlights\nProstamax is a synthetic tetrapeptide bioregulator (Lys-Glu-Asp-Pro / KEDP) derived from prostate tissue peptide complex research[1][2]. Short peptides of this class have been studied for their ability to modulate gene expression through epigenetic interactions with chromatin and histones[3][4]. This educational protocol presents a once‑daily intramuscular approach using a practical dilution for clear insulin‑syringe measurements.\n\n* **Reconstitute**: Add 2.0 mL bacteriostatic water → 10 mg/mL concentration.\n* **Typical daily range**: 500 mcg–1 mg once daily (gradual titration).\n* **Easy measuring**: At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg (0.1 mg) on a U‑100 insulin syringe.\n* **Storage**: Lyophilized: refrigerate at 4 °C (39.2 °F) short‑term or freeze at −20 °C (−4 °F) long‑term; after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 2 weeks.\n\n## Dosing & Reconstitution Guide\n*Educational guide for reconstitution and daily dosing*\n\n### Standard / Gradual Approach (2 mL = 10 mg/mL)\n| Phase / Week | Daily Dose (mcg / mg) | Units (per injection) (mL) |\n| :--- | :--- | :--- |\n| Weeks 1–2 | 500 mcg (0.5 mg) | 5 units (0.05 mL) |\n| Weeks 3–4 | 750 mcg (0.75 mg) | 7.5 units (0.075 mL) |\n| Weeks 5–8 | 1,000 mcg (1 mg) | 10 units (0.10 mL) |\n| Weeks 9–12 (optional extension) | 1,000 mcg (1 mg) | 10 units (0.10 mL) |\n\n**Frequency:** Inject once daily intramuscularly. Preclinical studies used daily IM administration for 15–60 days[1][2]. For administrations ≤10 units (≤0.10 mL), consider 30‑ or 50‑unit insulin syringes for improved readability.\n\n### Reconstitution Steps\n1. Draw **2.0 mL** bacteriostatic water with a sterile syringe.\n2. Inject slowly down the vial wall; avoid foaming.\n3. Gently swirl/roll until dissolved (do not shake).\n4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 2 weeks.\n\n> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.\n\n## Supplies Needed\n*Plan based on an 8–16 week daily protocol with gradual titration.*\n\n* **Peptide Vials (Prostamax, 20 mg each)**:\n  * 8 weeks ≈ 2 vials (~40 mg total at ~0.7 mg/day average)\n  * 12 weeks ≈ 3 vials (~60 mg total)\n  * 16 weeks ≈ 4 vials (~80 mg total at ~1 mg/day maintenance)\n* **Insulin Syringes (U‑100, 30‑ or 50‑unit recommended for precision)**:\n  * Per week: 7 syringes (1/day)\n  * 8 weeks: 56 syringes\n  * 12 weeks: 84 syringes\n  * 16 weeks: 112 syringes\n* **Bacteriostatic Water (10 mL bottles)**: Use 2.0 mL per vial for reconstitution.\n  * 8 weeks (2 vials): 4 mL → 1 × 10 mL bottle\n  * 12 weeks (3 vials): 6 mL → 1 × 10 mL bottle\n  * 16 weeks (4 vials): 8 mL → 1 × 10 mL bottle\n* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.\n  * Per week: 14 swabs (2/day)\n  * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes\n  * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes\n  * 16 weeks: 224 swabs → recommend 3 × 100‑count boxes\n\n<SupplierLinks\n  peptide={{ name: \"Prostamax 20mg vial - Prostamax dosage protocol\", link: \"https://purelabpeptides.com/product/prostamax-20mg/?wpam_id=14\" }}\n  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}\n  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}\n  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}\n/>\n\n## Protocol Overview\n*Concise summary of the once‑daily regimen.*\n\n* **Goal:** Support prostate tissue health and function through bioregulatory peptide signaling[1][2].\n* **Schedule:** Daily intramuscular injections for 8–12 weeks (extend to 16 weeks if desired).\n* **Dose Range:** 500 mcg–1 mg daily with gradual titration.\n* **Reconstitution:** 2.0 mL per 20 mg vial (10 mg/mL) for accurate unit measurements.\n* **Storage:** Lyophilized refrigerated or frozen; reconstituted refrigerated; use within 2 weeks.\n\n## Dosing Protocol\n*Suggested daily titration approach.*\n\n* **Start:** 500 mcg (0.5 mg) daily; increase by ~250 mcg every 2 weeks as tolerated.\n* **Target:** 1 mg daily by Weeks 5–8.\n* **Frequency:** Once per day (intramuscular).\n* **Cycle Length:** 8–12 weeks; optional extension to 16 weeks.\n* **Timing:** Any consistent time; rotate injection sites among large muscle groups.\n\n## Storage Instructions\n*Proper storage preserves peptide quality[8].*\n\n* **Lyophilized (short‑term):** Refrigerate at 4 °C (39.2 °F) in dry, dark conditions.\n* **Lyophilized (long‑term):** Store at −20 °C (−4 °F) for extended stability.\n* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within ~2 weeks and avoid freeze–thaw cycles.\n* *Allow vials to reach room temperature before opening to reduce condensation uptake.*\n\n## Important Notes\n*Practical considerations for consistency and safety.*\n\n* Use new sterile insulin syringes or appropriate IM syringes; dispose in a sharps container.\n* Rotate injection sites among large muscle groups (deltoid, vastus lateralis, gluteus) to reduce local irritation[5].\n* Inject slowly; wait a few seconds before withdrawing the needle.\n* For volumes ≤10 units, use 30‑ or 50‑unit syringes for better precision.\n* Document daily dose and site rotation to maintain consistency.\n\n## How This Works\nProstamax (KEDP) belongs to the class of short bioregulatory peptides studied by Khavinson and colleagues. These tetrapeptides are proposed to modulate gene expression through epigenetic mechanisms, interacting with chromatin structure and histone proteins[3][4]. In aged human lymphocytes, KEDP has been observed to cause pericentromeric chromatin decondensation, potentially reactivating suppressed genes[3]. Preclinical rat models of prostatitis showed that IM administration of KEDP reduced inflammatory markers and helped prevent fibrotic changes in prostate tissue[1][2].\n\n## Potential Benefits & Side Effects\n*Observations from preclinical literature (no published human trials).*\n\n* In rat prostatitis models, IM KEDP administration reduced inflammation and supported tissue normalization over treatment periods of 15–60 days[1].\n* Studies in benign prostatic hyperplasia (BPH) models showed favorable effects on prostate weight and histological parameters[2].\n* Short bioregulatory peptides of this class generally show favorable tolerability profiles in preclinical work[4].\n* Potential for mild injection‑site reactions (redness, tenderness) as with any IM administration; rotate sites to minimize.\n* Note: Human clinical trial data are not yet published; dosing is extrapolated from animal models.\n\n## Lifestyle Factors\n*Complementary strategies for prostate health.*\n\n* Maintain a balanced diet rich in vegetables, healthy fats, and adequate protein.\n* Regular physical activity supports circulation and overall metabolic health.\n* Adequate hydration and limiting alcohol/caffeine may support urinary function.\n* Prioritize sleep and stress management to support immune and hormonal balance.\n\n## Injection Technique\n*Intramuscular administration guidance from clinical best‑practice resources[5][10].*\n\n* Clean the vial stopper and skin with alcohol; allow to dry completely.\n* For IM injection, use a 22–25 gauge, 1–1.5 inch needle inserted at 90° into a large muscle (deltoid, vastus lateralis, or gluteus)[5].\n* Aspiration before IM injection is no longer routinely recommended for most sites[7].\n* Inject slowly and steadily; wait briefly before withdrawing.\n* Rotate sites systematically to avoid muscle irritation or fibrosis[9].\n* Alternative (SC): If subcutaneous route is preferred, use a 23–25 gauge, 5/8 inch needle at 45° into fatty tissue[6].\n\n## Recommended Source\nWe recommend **Pure Lab Peptides** for high‑purity Prostamax (20 mg).\n\n### Why Pure Lab Peptides?\n* High‑purity, third‑party‑tested lots with batch COAs.\n* Consistent, ISO‑aligned handling and documentation.\n* Reliable fulfillment to maintain cold‑chain integrity.\n\n[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/prostamax-20mg/?wpam_id=14)\n\n***\n\n**Important Note:** This content is for educational purposes only and is not medical advice. No human clinical trials have been published for Prostamax; all dosing is extrapolated from preclinical research.\n"
}

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
with open(file_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

# Check for duplicate slug
existing_slugs = [p['slug'] for p in products]
if 'prostamax-20mg' in existing_slugs:
    print("WARNING: prostamax-20mg already exists! Aborting.")
    exit(1)

# Append the new product
products.append(new_product)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Successfully added {new_product['name']} (ID {new_product['id']}) to products.json")
print(f"Total products now: {len(products)}")
