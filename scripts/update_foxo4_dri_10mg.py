import json
import sqlite3
import os

def update_foxo4_dri_10mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'foxo4-dri-10mg'

    dosing_phases = [
        {"phase": "Weeks 1–4", "dose": "250 mcg", "units": "7.5 units", "volume": "0.075 mL"},
        {"phase": "Weeks 5–8", "dose": "375 mcg", "units": "11 units", "volume": "0.11 mL"},
        {"phase": "Weeks 9–12", "dose": "500 mcg", "units": "15 units", "volume": "0.15 mL"},
        {"phase": "Weeks 13–16", "dose": "500 mcg", "units": "15 units", "volume": "0.15 mL"}
    ]
    
    supplies = [
        "Peptide Vials (FOXO4-DRI, 10 mg each): 8 weeks ≈ 3 vials, 12 weeks ≈ 4 vials, 16 weeks ≈ 5 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day). 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle, 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles, 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day). 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes, 16 weeks: 224 swabs → recommend 3 × 100-count boxes",
        "Sharps container — for safe disposal of used syringes"
    ]

    reconstitution_steps = [
        "1. Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "2. Inject slowly down the vial wall; avoid foaming.",
        "3. Gently swirl/roll until dissolved (do not shake)[8].",
        "4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Nature Communications Biology", "description": "FOXO4-DRI induces keloid senescent fibroblast apoptosis by promoting nuclear exclusion of upregulated p53-serine 15 phosphorylation", "url": "https://www.nature.com/articles/s42003-024-06132-z"},
        {"title": "Nature Cell", "description": "Targeted apoptosis of senescent cells restores tissue homeostasis in response to chemotoxicity and aging (original FOXO4-DRI discovery)", "url": "https://www.nature.com/articles/ncb3500"},
        {"title": "Aging (Albany NY)", "description": "FOXO4-DRI alleviates age-related testosterone secretion insufficiency by targeting senescent Leydig cells in aged mice", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5361678/"},
        {"title": "Journal of Cellular and Molecular Medicine", "description": "FOXO4 peptide targets myofibroblast ameliorates bleomycin-induced pulmonary fibrosis in mice", "url": "https://onlinelibrary.wiley.com/doi/full/10.1111/jcmm.17185"},
        {"title": "Cell", "description": "Clearance of senescent cells by ABT263 rejuvenates aged hematopoietic stem cells in mice (senolytic mechanism context)", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4712658/"},
        {"title": "Aging (Albany NY) — Methods & Protocols", "description": "FOXO4-DRI safety note: no human clinical dosing data exist yet", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5361678/"},
        {"title": "PubMed", "description": "A liquid chromatography high-resolution mass spectrometry in vitro assay to assess metabolism at the injection site of subcutaneously administered therapeutic peptides", "url": "https://pubmed.ncbi.nlm.nih.gov/30044814/"},
        {"title": "Bachem", "description": "Care and Handling of Peptides (storage, reconstitution, stability guidance)", "url": "https://www.bachem.com/wp-content/uploads/2021/04/Care_and_Handling_of_Peptides.pdf"},
        {"title": "MedlinePlus", "description": "Subcutaneous (SQ) injections: technique, site selection, and safety", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "American Diabetes Association", "description": "Insulin injection site rotation and lipohypertrophy prevention", "url": "https://diabetesjournals.org/care/article/39/Supplement_1/S41/30922/Standards-of-Medical-Care-in-Diabetes-2016"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle, site; so aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "CDC (Subcutaneous Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "PMC", "description": "Subcutaneous drug injection Review: pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides", "description": "FOXO4-DRI (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/foxo4-dri-10mg-vial/"}
    ]

    benefits = [
        "Promotes selective clearance of senescent cells in various tissues, including aged organs and pathological conditions[3][4][5]",
        "Animal studies show improvements in tissue regeneration, reduced inflammation, and enhanced organ function following senescent cell clearance[3][5]",
        "In aged mice, FOXO4-DRI treatment improved testosterone levels and markers of cellular health[3]"
    ]
    
    side_effects = [
        "No human clinical safety or efficacy data currently exist[6]; tolerability in humans remains uncharacterized",
        "Injection-site reactions: Mild redness or irritation may occur with subcutaneous administration[10]"
    ]

    important_notes = [
        "Use new sterile insulin syringes (typically 29–31 gauge, 0.5 inch needle) for each injection[9]; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) at least 1 inch apart to reduce local irritation[10].",
        "Clean the injection site with an alcohol swab and allow to dry before injecting[9].",
        "Inject slowly and steadily; no need to aspirate for subcutaneous injections[11].",
        "Document daily dose and site rotation to maintain consistency throughout the protocol."
    ]

    protocol_md = """# FOXO4-DRI (10 mg Vial) Dosage Protocol

## Quickstart Highlights
FOXO4-DRI (also known as Proxofim) is a synthetic D-retro-inverso peptide designed to selectively induce apoptosis in senescent cells by disrupting the FOXO4–p53 protein interaction[1][2]. When this interaction is blocked, p53 translocates to the mitochondria in senescent cells, triggering their programmed death while sparing healthy cells[1]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for precise insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 250–500 mcg (7.5–15 units) once daily.
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Phase | Daily Dose (mcg) | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–4 | 250 mcg | 7.5 units (0.075 mL) |
| Weeks 5–8 | 375 mcg | 11 units (0.11 mL) |
| Weeks 9–12 | 500 mcg | 15 units (0.15 mL) |
| Weeks 13–16 | 500 mcg | 15 units (0.15 mL) |

**Frequency:** Inject once daily subcutaneously. This once-daily schedule balances efficacy with receptor recovery time. For ≤10-unit (≤0.10 mL) administrations, consider 30- or 50-unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (FOXO4-DRI, 10 mg each)**:
  * 8 weeks ≈ 3 vials
  * 12 weeks ≈ 4 vials
  * 16 weeks ≈ 5 vials
* **Insulin Syringes (U-100)**:
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
  * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
  * 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle
  * 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles
  * 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
  * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

<SupplierLinks
  peptide={{ name: "FOXO4-DRI 10mg vial - FOXO4-DRI dosage protocol", link: "https://purelabpeptides.com/product/foxo4-dri-10mg-vial/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Selectively clear senescent cells via disruption of FOXO4–p53 binding[1][2].
* **Schedule:** Daily subcutaneous injections for 8–16 weeks with gradual dose escalation.
* **Dose Range:** 250–500 mcg (7.5–15 units) daily; starting low and titrating upward over time.
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for precise unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 250 mcg (7.5 units) daily for the first 4 weeks; this starting dose allows for tolerance assessment.
* **Escalate:** Increase gradually as tolerated to 375 mcg (11 units) daily (Weeks 5–8).
* **Target:** 500 mcg (15 units) daily by Weeks 9–16.
* **Frequency:** Once per day (subcutaneous).
* **Cycle Length:** 8–16 weeks; consider a break after the cycle.
* **Timing:** Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) or below in dry, dark conditions; minimize moisture exposure[8].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within 1 month when using bacteriostatic water[8].
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes (typically 29–31 gauge, 0.5 inch needle) for each injection[9]; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) at least 1 inch apart to reduce local irritation[10].
* Clean the injection site with an alcohol swab and allow to dry before injecting[9].
* Inject slowly and steadily; no need to aspirate for subcutaneous injections[11].
* Document daily dose and site rotation to maintain consistency throughout the protocol.

## How This Works
FOXO4-DRI is a synthetic peptide that selectively targets senescent cells by blocking the FOXO4–p53 protein interaction[1][2]. In normal cells, FOXO4 binds to p53 and sequesters it in the nucleus. In senescent cells, disrupting this interaction causes p53 to translocate to the mitochondria, triggering apoptotic cell death specifically in aged, dysfunctional cells while sparing healthy ones[1]. Animal studies have demonstrated that FOXO4-DRI can reduce senescent cell burden, improve tissue function, and mitigate age-related pathologies[3][4][5]. The peptide’s D-retro-inverso configuration enhances its stability and resistance to proteolytic degradation[2].

## Potential Benefits & Side Effects
*Observations from preclinical research.*

* **Promotes selective clearance of senescent cells in various tissues, including aged organs and pathological conditions[3][4][5]**
* **Animal studies show improvements in tissue regeneration, reduced inflammation, and enhanced organ function following senescent cell clearance[3][5]**
* **In aged mice, FOXO4-DRI treatment improved testosterone levels and markers of cellular health[3]**
* **Safety Note:** No human clinical safety or efficacy data currently exist[6]; tolerability in humans remains uncharacterized.
* **Injection-site reactions:** Mild redness or irritation may occur with subcutaneous administration[10].

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Maintain a balanced, nutrient-dense diet rich in antioxidants and anti-inflammatory compounds.
* Combine regular resistance training and cardiovascular activity to support cellular health and metabolic function.
* Prioritize sleep quality and stress management, both of which influence cellular senescence pathways. Resveratrol and Quercetin may offer complementary senolytic support.
* Stay well-hydrated and avoid excessive alcohol consumption or smoking, which can accelerate cellular aging.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[9][11].*

1. Clean the vial stopper and skin with alcohol; allow to dry[9].
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[11][12].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[11].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy and local irritation[10].
5. Release the pinch and withdraw the needle; apply gentle pressure with gauze if slight bleeding occurs.

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/foxo4-dri-10mg-vial/) for high-purity FOXO4-DRI (10 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

<Button href=\"https://purelabpeptides.com/product/foxo4-dri-10mg-vial/\" variant=\"primary\">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. **Nature Communications Biology** — FOXO4-DRI induces keloid senescent fibroblast apoptosis by promoting nuclear exclusion of upregulated p53-serine 15 phosphorylation [View Source](https://www.nature.com/articles/s42003-024-06132-z)
2. **Nature Cell** — Targeted apoptosis of senescent cells restores tissue homeostasis in response to chemotoxicity and aging (original FOXO4-DRI discovery) [View Source](https://www.nature.com/articles/ncb3500)
3. **Aging (Albany NY)** — FOXO4-DRI alleviates age-related testosterone secretion insufficiency by targeting senescent Leydig cells in aged mice [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5361678/)
4. **Journal of Cellular and Molecular Medicine** — FOXO4 peptide targets myofibroblast ameliorates bleomycin-induced pulmonary fibrosis in mice [View Source](https://onlinelibrary.wiley.com/doi/full/10.1111/jcmm.17185)
5. **Cell** — Clearance of senescent cells by ABT263 rejuvenates aged hematopoietic stem cells in mice (senolytic mechanism context) [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4712658/)
6. **Aging (Albany NY) — Methods & Protocols** — FOXO4-DRI safety note: no human clinical dosing data exist yet [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5361678/)
7. **PubMed** — A liquid chromatography high-resolution mass spectrometry in vitro assay to assess metabolism at the injection site of subcutaneously administered therapeutic peptides [View Source](https://pubmed.ncbi.nlm.nih.gov/30044814/)
8. **Bachem** — Care and Handling of Peptides (storage, reconstitution, stability guidance) [View Source](https://www.bachem.com/wp-content/uploads/2021/04/Care_and_Handling_of_Peptides.pdf)
9. **MedlinePlus** — Subcutaneous (SQ) injections: technique, site selection, and safety [View Source](https://medlineplus.gov/ency/patientinstructions/000430.htm)
10. **American Diabetes Association** — Insulin injection site rotation and lipohypertrophy prevention [View Source](https://diabetesjournals.org/care/article/39/Supplement_1/S41/30922/Standards-of-Medical-Care-in-Diabetes-2016)
11. **CDC** — Vaccine administration: subcutaneous route (angle, site; so aspiration) [View Source](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html)
12. **CDC (Subcutaneous Injection PDF)** — Technique diagram and site guidance for subcutaneous injections [View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)
13. **NCBI Bookshelf** — Best practices for injection (asepsis, preparation, and administration) [View Source](https://www.ncbi.nlm.nih.gov/books/NBK138495/)
14. **PMC** — Subcutaneous drug injection Review: pharmacologic considerations of the subcutaneous route [View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/)
15. **Pure Lab Peptides** — FOXO4-DRI (10 mg) product page (quality and batch documentation) [View Source](https://purelabpeptides.com/product/foxo4-dri-10mg-vial/)
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "FOXO4-DRI (also known as Proxofim) is a synthetic D-retro-inverso peptide designed to selectively induce apoptosis in senescent cells by disrupting the FOXO4–p53 protein interaction[1][2]. When this interaction is blocked, p53 translocates to the mitochondria in senescent cells, triggering their programmed death while sparing healthy cells[1]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for precise insulin-syringe measurements."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~3.33 mg/mL"
            p['typical_dose_range'] = "250–500 mcg"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles[8]."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "10 mg ÷ 3.0 mL = ~3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Selectively clear senescent cells via disruption of FOXO4–p53 binding[1][2]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–16 weeks with gradual dose escalation."
            p['protocol_dose_range'] = "250–500 mcg (7.5–15 units) daily; starting low and titrating upward over time."
            p['protocol_start_dose'] = "250 mcg (7.5 units) daily for the first 4 weeks; increase gradually as tolerated."
            p['protocol_target_dose'] = "500 mcg (15 units) daily by Weeks 9–16."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) or below in dry, dark conditions; minimize moisture exposure[8]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 1 month when using bacteriostatic water[8]. Allow vials to reach room temperature before opening to reduce condensation uptake. If long-term storage of reconstituted solution is needed, aliquot into single-use vials and freeze to minimize degradation[8]."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "FOXO4-DRI is a synthetic peptide that selectively targets senescent cells by blocking the FOXO4–p53 protein interaction[1][2]. In normal cells, FOXO4 binds to p53 and sequesters it in the nucleus. In senescent cells, disrupting this interaction causes p53 to translocate to the mitochondria, triggering apoptotic cell death specifically in aged, dysfunctional cells while sparing healthy ones[1]. Animal studies have demonstrated that FOXO4-DRI can reduce senescent cell burden, improve tissue function, and mitigate age-related pathologies[3][4][5]. The peptide’s D-retro-inverso configuration enhances its stability and resistance to proteolytic degradation[2]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Maintain a balanced, nutrient-dense diet rich in antioxidants and anti-inflammatory compounds. Combine regular resistance training and cardiovascular activity to support cellular health and metabolic function. Prioritize sleep quality and stress management, both of which influence cellular senescence pathways. Resveratrol and Quercetin may offer complementary senolytic support. Stay well-hydrated and avoid excessive alcohol consumption or smoking, which can accelerate cellular aging."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry[9]. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[11][12]. Do not aspirate for subcutaneous injections; inject slowly and steadily[11]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy and local irritation[10]. Release the pinch and withdraw the needle; apply gentle pressure with gauze if slight bleeding occurs."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            item_data = p
            break
    else:
        print("FOXO4-DRI 10mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        update_query = """
        UPDATE products SET
            description = ?,
            bac_water_amount = ?,
            concentration = ?,
            typical_dose_range = ?,
            syringe_units_note = ?,
            storage_quick_note = ?,
            dosing_phases = ?,
            concentration_math = ?,
            reconstitution_steps = ?,
            supplies = ?,
            protocol_goal = ?,
            protocol_schedule = ?,
            protocol_dose_range = ?,
            protocol_start_dose = ?,
            protocol_target_dose = ?,
            storage_lyophilized = ?,
            storage_reconstituted = ?,
            important_notes = ?,
            mechanism = ?,
            benefits = ?,
            side_effects = ?,
            lifestyle_factors = ?,
            injection_technique = ?,
            "references" = ?,
            protocol = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            item_data.get('description', ''),
            item_data.get('bac_water_amount', ''),
            item_data.get('concentration', ''),
            item_data.get('typical_dose_range', ''),
            item_data.get('syringe_units_note', ''),
            item_data.get('storage_quick_note', ''),
            item_data.get('dosing_phases', ''),
            item_data.get('concentration_math', ''),
            item_data.get('reconstitution_steps', ''),
            item_data.get('supplies', ''),
            item_data.get('protocol_goal', ''),
            item_data.get('protocol_schedule', ''),
            item_data.get('protocol_dose_range', ''),
            item_data.get('protocol_start_dose', ''),
            item_data.get('protocol_target_dose', ''),
            item_data.get('storage_lyophilized', ''),
            item_data.get('storage_reconstituted', ''),
            item_data.get('important_notes', ''),
            item_data.get('mechanism', ''),
            item_data.get('benefits', ''),
            item_data.get('side_effects', ''),
            item_data.get('lifestyle_factors', ''),
            item_data.get('injection_technique', ''),
            item_data.get('references', ''),
            item_data.get('protocol', ''),
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_foxo4_dri_10mg()
