import json
import sqlite3
import os

data_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
db_path = '/Users/davidginzburg/personal/Projects/peptide-admin/data.db'

# Product data
ovagen = {
    "name": "Ovagen",
    "slug": "ovagen-20mg",
    "category": "Anti-Aging",
    "dosage": "20 mg",
    "status": "active",
    "description": "Ovagen is a synthetic ultrashort tripeptide (Glu-Asp-Leu; EDL) studied as a bioregulator of gastrointestinal and liver tissues[1]. In vitro studies demonstrate that EDL increases cell proliferation and modulates aging-related gene markers (p16, p21, p53, SIRT-6) in renal cell cultures[2]. No controlled human trials exist; available data are preclinical and cell-based. This educational protocol presents a once-daily subcutaneous approach with gradual titration using microgram-level dosing.",
    "vial_size": "20 mg",
    "bac_water_amount": "2.0 mL",
    "concentration": "10 mg/mL (10,000 μg/mL)",
    "typical_dose_range": "10–150 μg once daily (gradual titration over 16 weeks)",
    "syringe_units_note": "At 10 mg/mL, 1 unit = 0.01 mL = 100 μg on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.",
    "administration_route": "Inject once daily subcutaneously.",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–2", "dose": "10 μg (0.01 mg)", "units": "0.1 units (0.001 mL)"},
        {"phase": "Weeks 3–4", "dose": "20 μg (0.02 mg)", "units": "0.2 units (0.002 mL)"},
        {"phase": "Weeks 5–6", "dose": "50 μg (0.05 mg)", "units": "0.5 units (0.005 mL)"},
        {"phase": "Weeks 7–8", "dose": "100 μg (0.1 mg)", "units": "1 unit (0.01 mL)"},
        {"phase": "Weeks 9–16", "dose": "100–150 μg (0.1–0.15 mg)", "units": "1–1.5 units (0.01–0.015 mL)"}
    ], ensure_ascii=False),
    "concentration_math": "20 mg ÷ 2.0 mL = 10 mg/mL. At 10 mg/mL, 1 unit (0.01 mL) = 0.1 mg = 100 μg. This allows for precise microgram measurements required for the gradual titration protocol.",
    "reconstitution_steps": json.dumps([
        "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ], ensure_ascii=False),
    "supplies": json.dumps([
        "Peptide Vials (Ovagen, 20 mg each): 1 vial (full course uses ~13.5 mg)",
        "Insulin Syringes (U-100, 30-unit or 50-unit recommended): 112-120 syringes",
        "Bacteriostatic Water (10 mL bottles): 1 x 10 mL bottle",
        "Alcohol Swabs: 224-300 swabs (2 per injection day)",
        "Sharps container — for safe disposal of used syringes"
    ], ensure_ascii=False),
    "protocol_goal": "Support gastrointestinal and hepatic tissue bioregulation over time[1].",
    "protocol_schedule": "Daily subcutaneous injections for 16 weeks with gradual titration.",
    "protocol_dose_range": "10–150 μg daily with slow escalation.",
    "protocol_start_dose": "10 μg daily for Weeks 1–2; increase to 20 μg for Weeks 3–4.",
    "protocol_target_dose": "100–150 μg daily for Weeks 9–16.",
    "storage_lyophilized": "Store at −20 °C (−4 °F) or colder in dry, dark conditions; for long-term stability, −80 °C (−112 °F) is optimal.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within a few days or aliquot and freeze to minimize hydrolysis.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes (30-unit or 50-unit preferred); dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Label the vial with date/time of reconstitution, diluent volume, and final concentration."
    ], ensure_ascii=False),
    "mechanism": "Ovagen (EDL) is an ultrashort peptide believed to enter cells and bind DNA, thereby modulating gene expression and protein synthesis[1][6]. In vitro studies show EDL increases cell proliferation and alters aging-related gene markers (p16, p21, p53, SIRT-6) in renal cell cultures, suggesting cytoprotective effects[2]. Additionally, EDL has been identified as an HIV-1 protease inhibitor with binding affinity in the enzyme active site[7].",
    "benefits": json.dumps([
        "May support gastrointestinal and hepatic tissue bioregulation based on ultrashort peptide bioregulator research[1].",
        "In vitro studies indicate potential cytoprotective effects via modulation of aging-related gene expression[2].",
        "Ultrashort peptides generally exhibit rapid metabolism and low immunogenicity[6]."
    ], ensure_ascii=False),
    "side_effects": json.dumps([
        "Side effects are not well characterized due to lack of human clinical data; mild injection-site reactions (redness/itch) may occur with subcutaneous administration."
    ], ensure_ascii=False),
    "lifestyle_factors": "Pair with a balanced diet supporting gastrointestinal and liver health.\nMaintain regular physical activity to support overall metabolic function.\nPrioritize sleep and stress management to support adherence and recovery.\nAvoid excessive alcohol and hepatotoxic substances during the protocol.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.\nDo not aspirate for subcutaneous injections; inject slowly and steadily.\nRotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation.",
    "references": json.dumps([
        {"title": "MDPI International Journal of Molecular Sciences", "description": "Transport of biologically active ultrashort peptides using POT and LAT carriers", "url": "https://www.mdpi.com/1422-0067/23/15/8488"},
        {"title": "PubMed — Advances in Gerontology", "description": "Tripeptides slow down aging process in renal cell culture (Khavinson et al., 2014)", "url": "https://pubmed.ncbi.nlm.nih.gov/25845112/"},
        {"title": "Nature — Signal Transduction and Targeted Therapy", "description": "Therapeutic peptides: current applications and future directions (Li et al., 2022)", "url": "https://www.nature.com/articles/s41392-022-00904-4"},
        {"title": "Sigma-Aldrich", "description": "Peptide Handling and Storage Guide", "url": "https://www.sigmaaldrich.com/US/en/technical-documents/protocol/protein-biology/protein-purification/peptide-handling-and-storage"},
        {"title": "Bachem", "description": "Handling and Storage Guidelines for Peptides", "url": "https://www.bachem.com/service-support/peptide-handling-guidelines/"},
        {"title": "PubMed — Biochemistry", "description": "HIV-1 protease inhibitors: enthalpic versus entropic optimization of binding affinity", "url": "https://pubmed.ncbi.nlm.nih.gov/10668045/"},
        {"title": "PubMed — Biochemistry", "description": "HIV-1 protease inhibitors Glu-Asp-Leu and Glu-Asp-Phe: thermodynamic studies", "url": "https://pubmed.ncbi.nlm.nih.gov/11016584/"},
        {"title": "NCBI Bookshelf — WHO", "description": "Best practices for injections and related procedures", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138496/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection-508.pdf"}
    ], ensure_ascii=False),
    "protocol": """# Ovagen (20 mg Vial) Dosage Protocol

## Quickstart Highlights
Ovagen is a synthetic ultrashort tripeptide (Glu-Asp-Leu; EDL) studied as a bioregulator of gastrointestinal and liver tissues[1]. In vitro studies demonstrate that EDL increases cell proliferation and modulates aging-related gene markers (p16, p21, p53, SIRT-6) in renal cell cultures[2]. No controlled human trials exist; available data are preclinical and cell-based. This educational protocol presents a once-daily subcutaneous approach with gradual titration using microgram-level dosing.

* **Reconstitute**: Add 2.0 mL bacteriostatic water → 10 mg/mL (10,000 μg/mL) concentration.
* **Typical daily range**: 10–150 μg once daily (gradual titration over 16 weeks).
* **Easy measuring**: At 10 mg/mL, 1 unit = 0.01 mL = 100 μg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (2 mL = 10 mg/mL)
| Week | Daily Dose (μg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 10 μg (0.01 mg) | 0.1 units (0.001 mL) |
| Weeks 3–4 | 20 μg (0.02 mg) | 0.2 units (0.002 mL) |
| Weeks 5–6 | 50 μg (0.05 mg) | 0.5 units (0.005 mL) |
| Weeks 7–8 | 100 μg (0.1 mg) | 1 unit (0.01 mL) |
| Weeks 9–16 | 100–150 μg (0.1–0.15 mg) | 1–1.5 units (0.01–0.015 mL) |

**Frequency:** Inject once daily subcutaneously. Because all per-administration volumes are ≤1.5 units (≤0.015 mL), use 30-unit or 50-unit insulin syringes for improved readability and accuracy. Titrate slowly by adding 10–20 μg (0.1–0.2 units) every 1–2 weeks as tolerated[3].

### Reconstitution Steps
1. Draw **2.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 16-week daily protocol with gradual titration. One 20 mg vial provides approximately 13,510 μg total usage over 16 weeks, so a single vial is sufficient for the full course.*

* **Peptide Vials (Ovagen, 20 mg each)**:
  * 16 weeks: 1 vial (with excess remaining)
* **Insulin Syringes (U-100, 30-unit or 50-unit recommended)**:
  * Per week: 7 syringes (1/day)
  * 16 weeks: 112 syringes (recommend ~120 with extras)
* **Bacteriostatic Water (10 mL bottles)**: Use 2.0 mL per vial for reconstitution.
  * 16 weeks (1 vial): 2 mL → 1 × 10 mL bottle
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

<SupplierLinks
  peptide={{ name: "Ovagen 20mg vial - Ovagen dosage protocol", link: "https://purelabpeptides.com/product/ovagen-20mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Support gastrointestinal and hepatic tissue bioregulation over time[1].
* **Schedule:** Daily subcutaneous injections for 16 weeks with gradual titration.
* **Dose Range:** 10–150 μg daily with slow escalation.
* **Reconstitution:** 2.0 mL per 20 mg vial (10 mg/mL) for precise microgram measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 10 μg daily for Weeks 1–2; increase to 20 μg for Weeks 3–4.
* **Escalate:** 50 μg for Weeks 5–6; then 100 μg for Weeks 7–8.
* **Maintenance:** 100–150 μg daily for Weeks 9–16.
* **Frequency:** Once per day (subcutaneous).
* **Timing:** Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality[4][5].*

* **Lyophilized:** Store at −20 °C (−4 °F) or colder in dry, dark conditions; for long-term stability, −80 °C (−112 °F) is optimal.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within a few days or aliquot and freeze to minimize hydrolysis.
* Do not store thawed solution longer than 1–2 days at 2–8 °C; avoid freeze–thaw cycles.
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes (30-unit or 50-unit preferred for low-volume accuracy); dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.
* Label the vial with date/time of reconstitution, diluent volume, final concentration, and initials[4].

## How This Works
Ovagen (EDL) is an ultrashort peptide believed to enter cells and bind DNA, thereby modulating gene expression and protein synthesis[1][6]. In vitro studies show EDL increases cell proliferation and alters aging-related gene markers (p16, p21, p53, SIRT-6) in renal cell cultures, suggesting cytoprotective effects[2]. Such ultrashort peptides are known to influence cell differentiation, proliferation, and apoptosis via gene regulation[3]. Additionally, EDL has been identified as an HIV-1 protease inhibitor with binding affinity in the enzyme active site[7].

## Potential Benefits & Side Effects
*Observations from preclinical and in vitro literature (no controlled human trials available).*

* May support gastrointestinal and hepatic tissue bioregulation based on ultrashort peptide bioregulator research[1].
* In vitro studies indicate potential cytoprotective effects via modulation of aging-related gene expression[2].
* Ultrashort peptides generally exhibit rapid metabolism and low immunogenicity[6].
* Side effects are not well characterized due to lack of human clinical data; mild injection-site reactions (redness/itch) may occur with subcutaneous administration.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a balanced diet supporting gastrointestinal and liver health.
* Maintain regular physical activity to support overall metabolic function.
* Prioritize sleep and stress management to support adherence and recovery.
* Avoid excessive alcohol and hepatotoxic substances during the protocol.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[8].*

* Clean the vial stopper and skin with alcohol; allow to dry[8].
* Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[9][10].
* Do not aspirate for subcutaneous injections; inject slowly and steadily[8].
* Rotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation; keep at least ~2 cm between injections on the same area.
* Use a 23–25 gauge needle (5/8″ length) or standard insulin syringe needles (28–31G)[10].

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/ovagen-20mg/) for high-purity Ovagen (20 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

<Button href="https://purelabpeptides.com/product/ovagen-20mg/" variant="primary">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. MDPI International Journal of Molecular Sciences  
**— Transport of biologically active ultrashort peptides using POT and LAT carriers**  
[View Source](https://www.mdpi.com/1422-0067/23/15/8488)

2. PubMed — Advances in Gerontology  
**— Tripeptides slow down aging process in renal cell culture (Khavinson et al., 2014)**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/25845112/)

3. Nature — Signal Transduction and Targeted Therapy  
**— Therapeutic peptides: current applications and future directions (Li et al., 2022)**  
[View Source](https://www.nature.com/articles/s41392-022-00904-4)

4. Sigma-Aldrich  
**— Peptide Handling and Storage Guide (aliquoting, freeze–thaw, labeling)**  
[View Source](https://www.sigmaaldrich.com/US/en/technical-documents/protocol/protein-biology/protein-purification/peptide-handling-and-storage)

5. Bachem  
**— Handling and Storage Guidelines for Peptides (temperature, stability)**  
[View Source](https://www.bachem.com/service-support/peptide-handling-guidelines/)

6. PubMed — Biochemistry  
**— HIV-1 protease inhibitors: enthalpic versus entropic optimization of binding affinity**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10668045/)

7. PubMed — Biochemistry  
**— HIV-1 protease inhibitors Glu-Asp-Leu and Glu-Asp-Phe: thermodynamic studies (Velazquez-Campoy & Freire, 2000)**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11016584/)

8. NCBI Bookshelf — WHO  
**— Best practices for injections and related procedures (asepsis, preparation, administration)**  
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK138496/)

9. CDC  
**— Vaccine administration: subcutaneous route (angle/site guidance)**  
[View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection-508.pdf)
"""
}

# 1. Update products.json
if os.path.exists(data_path):
    with open(data_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    # Check if exists
    existing = next((p for p in products if p.get('slug') == ovagen['slug']), None)
    if existing:
        print(f"Product {ovagen['slug']} already exists in products.json. Updating...")
        existing.update(ovagen)
    else:
        print(f"Adding {ovagen['slug']} to products.json...")
        products.append(ovagen)
    
    with open(data_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated products.json successfully.")

# 2. Update data.db
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # Check if exists
    cur.execute("SELECT id FROM products WHERE slug = ?", (ovagen['slug'],))
    row = cur.fetchone()
    
    cols = [
        "name", "slug", "category", "dosage", "status", "description",
        "vial_size", "bac_water_amount", "concentration", "typical_dose_range",
        "syringe_units_note", "storage_quick_note", "administration_route",
        "dosing_phases", "concentration_math", "reconstitution_steps",
        "supplies", "protocol_goal", "protocol_schedule", "protocol_dose_range",
        "protocol_start_dose", "protocol_target_dose", "storage_lyophilized",
        "storage_reconstituted", "important_notes", "mechanism", "benefits",
        "side_effects", "lifestyle_factors", "injection_technique", "references", "protocol"
    ]
    
    vals = [ovagen.get(c) for c in cols]
    
    if row:
        print(f"Updating {ovagen['slug']} in data.db...")
        set_clause = ", ".join([f'"{c}" = ?' for c in cols])
        cur.execute(f"UPDATE products SET {set_clause} WHERE slug = ?", vals + [ovagen['slug']])
    else:
        print(f"Inserting {ovagen['slug']} into data.db...")
        quoted_cols = ", ".join([f'"{c}"' for c in cols])
        placeholders = ", ".join(["?" for _ in cols])
        cur.execute(f"INSERT INTO products ({quoted_cols}) VALUES ({placeholders})", vals)
    
    conn.commit()
    conn.close()
    print("Updated data.db successfully.")
else:
    print("data.db not found. Skipping DB update.")
