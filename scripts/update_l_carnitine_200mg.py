import json
import sqlite3
import os

def update_l_carnitine_200mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'l-carnitine-200mg'

    # New data from user
    description = "L-Carnitine is an amino acid derivative essential for fatty acid transport into mitochondria, where it facilitates β-oxidation and energy production[1]. Subcutaneous administration bypasses intestinal conversion to trimethylamine-N-oxide (TMAO), a metabolite associated with cardiovascular concerns[4], while providing 100% bioavailability compared to 5–18% for large oral doses[3]."
    
    dosing_phases = [
        {"week": "Weeks 1–2", "dose": "50 mg", "units": "50 units"},
        {"week": "Weeks 3–8", "dose": "100 mg", "units": "100 units"},
        {"week": "Weeks 9–12", "dose": "100 mg", "units": "100 units"}
    ]
    
    supplies = [
        "Peptide Vials (L-Carnitine, 200 mg each): 8 weeks (28 vials); 12 weeks (42 vials); 16 weeks (56 vials)",
        "Insulin Syringes (U-100, 1 mL capacity): 1 per day (56–112 total)",
        "Bacteriostatic Water (10 mL bottles): 2.0 mL per vial (6–12 bottles)",
        "Alcohol Swabs: 2 per day (112–224 total)",
        "Sharps Container: For safe disposal of used syringes and needles."
    ]

    reconstitution_steps = [
        "Draw 2.0 mL bacteriostatic water (0.9% benzyl alcohol) with a sterile syringe.",
        "Inject slowly down the vial wall to minimize foaming; avoid direct stream onto powder.",
        "Gently swirl or roll the vial until powder is fully dissolved (do not shake vigorously).",
        "Label vial with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Use within 2–4 weeks; bacteriostatic water preservative inhibits microbial growth[6]."
    ]

    references = [
        {"title": "Journal of the International Society of Sports Nutrition (2020)", "description": "The bright and the dark sides of L-carnitine supplementation", "url": "https://jissn.biomedcentral.com/articles/10.1186/s12970-020-00377-2"},
        {"title": "Clinical Nutrition ESPEN (2020)", "description": "Meta-analysis of 37 RCTs: L-carnitine weight loss effects", "url": "https://pubmed.ncbi.nlm.nih.gov/32359762/"},
        {"title": "Clinical Pharmacokinetics (2003)", "description": "Pharmacokinetics of L-carnitine: bioavailability comparison", "url": "https://pubmed.ncbi.nlm.nih.gov/12908852/"},
        {"title": "Molecular Nutrition & Food Research (2018)", "description": "Parenteral L-carnitine bypasses TMAO production", "url": "https://pubmed.ncbi.nlm.nih.gov/29178259/"},
        {"title": "American Journal of Kidney Diseases (2001)", "description": "Clinical safety and efficacy of parentral L-carnitine", "url": "https://pubmed.ncbi.nlm.nih.gov/11325685/"},
        {"title": "Advances in Therapy (2019)", "description": "Subcutaneous injection review and pain minimization", "url": "https://pubmed.ncbi.nlm.nih.gov/31529256/"},
        {"title": "CDC Pink Book (14th Edition)", "description": "Subcutaneous injection technique (Chapter 6)", "url": "https://www.cdc.gov/vaccines/pubs/pinkbook/vac-admin.html"},
        {"title": "Drugs.com (2024)", "description": "Levocarnitine (Carnitor) clinical dosing guide", "url": "https://www.drugs.com/dosage/levocarnitine.html"},
        {"title": "NIH Office of Dietary Supplements (2022)", "description": "Carnitine Health Professional Fact Sheet", "url": "https://ods.od.nih.gov/factsheets/Carnitine-HealthProfessional/"},
        {"title": "Linus Pauling Institute (2022)", "description": "L-Carnitine Micronutrient Information Center", "url": "https://lpi.oregonstate.edu/mic/dietary-factors/L-carnitine"},
        {"title": "CDC Vaccine Administration Guidelines", "description": "Best practices for injection site rotation", "url": "https://www.cdc.gov/vaccines/hcp/admin/administration-protocols.html"},
        {"title": "Pure Lab Peptides", "description": "L-Carnitine (200 mg) Product Page", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Enhanced fat metabolism: Facilitates mitochondrial fatty acid oxidation[1].",
        "Weight management: Supports reduction in BMI and weight loss (~1.2 kg average)[2].",
        "Exercise performance: May improve capacity and reduce fatigue[5].",
        "Avoids TMAO production: Bypasses gut bacterial conversion, reducing CV risk[4][9].",
        "Energy support: Clinical studies show reduced fatigue and improved well-being[5]."
    ]

    side_effects = [
        "Injection-site reactions: Mild redness, swelling, or irritation (typically transient).",
        "Gastrointestinal effects (rare): Subcutaneous route minimizes GI upset seen with oral dosing.",
        "Generally well-tolerated: Good safety profile even at high doses (up to 50 mg/kg daily)."
    ]

    important_notes = [
        "Sterile technique: Use new sterile insulin syringes for each injection.",
        "Site rotation: Rotate sites systematically (abdomen, thighs, upper arms) to prevent tissue damage.",
        "Injection speed: Inject slowly over several seconds to minimize discomfort.",
        "Room temperature: Allow solution to reach room temperature before injecting to reduce pain.",
        "Documentation: Keep a log of daily dose and injection site.",
        "Sharps disposal: Immediately dispose of used needles in an approved sharps container."
    ]

    # Protocol Markdown
    protocol_md = """# L-Carnitine (200 mg Vial) Dosage Protocol

## L Carnitine 200mg vial - L Carnitine dosage protocol
### Quickstart Highlights
L-Carnitine is an amino acid derivative essential for fatty acid transport into mitochondria, where it facilitates β-oxidation and energy production[1]. Subcutaneous administration bypasses intestinal conversion to trimethylamine-N-oxide (TMAO), a metabolite associated with cardiovascular concerns[4], while providing 100% bioavailability compared to 5–18% for large oral doses[3]. This educational protocol presents a once-daily subcutaneous approach optimized for insulin-syringe measurements.

* **Reconstitute**: Add 2.0 mL bacteriostatic water → 100 mg/mL concentration (1 unit = 1 mg).
* **Typical daily range**: 50–100 mg once daily (gradual titration); advanced protocols may use up to 200 mg.
* **Easy measuring**: At 100 mg/mL, 1 unit = 0.01 mL = 1 mg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 2–4 weeks; do not freeze reconstituted solution.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (2.0 mL = 100 mg/mL)
| Week | Daily Dose | Units (per injection) |
| :--- | :--- | :--- |
| Weeks 1–2 | 50 mg | 50 units |
| Weeks 3–8 | 100 mg | 100 units |
| Weeks 9–12 | 100 mg | 100 units |

**Frequency:** Inject once daily subcutaneously. This 2.0 mL reconstitution provides optimal concentration for convenient dosing: 100 mg maintenance dose = exactly 1.0 mL (100 units)[8]. For advanced protocols requiring 150–200 mg daily, doses above 1.0 mL may be split into two injections at different sites to improve comfort.

### Reconstitution Steps
1. Draw **2.0 mL** bacteriostatic water (0.9% benzyl alcohol) with a sterile syringe.
2. Inject slowly down the vial wall to minimize foaming; avoid direct stream onto powder.
3. Gently swirl or roll the vial until powder is fully dissolved (do not shake vigorously).
4. Label vial with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. Use within 2–4 weeks; bacteriostatic water preservative inhibits microbial growth during multi-dose use[6].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week daily protocol using 100 mg maintenance dose.*

* **Peptide Vials (L-Carnitine, 200 mg each)**:
  * 8 weeks (56 days @ 100 mg/day) ≈ 28 vials
  * 12 weeks (84 days @ 100 mg/day) ≈ 42 vials
  * 16 weeks (112 days @ 100 mg/day) ≈ 56 vials
* **Insulin Syringes (U-100, 1 mL capacity)**: 1 per day (56–112 total)
* **Bacteriostatic Water (10 mL bottles)**: 2.0 mL per vial for reconstitution (6–12 bottles)
* **Alcohol Swabs**: 2 swabs per day (112–224 total)
* **Sharps Container**: For safe disposal of used syringes and needles.

<SupplierLinks
  peptide={{ name: "L-Carnitine 200mg vial - L Carnitine dosage protocol", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the once-daily subcutaneous regimen.*

* **Goal:** Support mitochondrial fatty acid oxidation and energy metabolism while avoiding TMAO production associated with oral dosing[4].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks.
* **Dose Range:** 50–100 mg daily with gradual titration.
* **Reconstitution:** 2.0 mL per 200 mg vial (100 mg/mL) for precise 1:1 unit-to-milligram measurement.
* **Storage:** Lyophilized frozen; reconstituted refrigerated.

## Dosing Protocol
*Suggested daily titration approach based on clinical literature.*

* **Start:** 50 mg daily for Weeks 1–2 to assess tolerance.
* **Maintenance:** Increase to 100 mg daily from Week 3 onward.
* **Advanced:** Up to 200 mg daily for robust experimental protocols.
* **Frequency:** Once per day subcutaneously (morning or pre-exercise commonly used).
* **Cycle Length:** 8–12 weeks; optional extension to 16 weeks.
* **Site Rotation:** Rotate injection sites systematically (abdomen, thighs, upper arms).

## Storage Instructions
*Proper storage preserves peptide stability and potency.*

* **Lyophilized (unreconstituted):** Store at −20 °C (−4 °F) or below; stable for months to years when frozen[13].
* **Reconstituted solution:** Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze.
* **Stability timeline:** With bacteriostatic water, remains usable for 2–4 weeks when refrigerated.

## Important Notes
*Practical considerations for consistency, safety, and optimal results.*

* Use new sterile insulin syringes for each injection; rotate sites systematically.
* Inject slowly (over several seconds) and wait 5–10 seconds before withdrawing needle.
* Allow solution to reach room temperature before injecting to reduce pain.
* Dispose of used needles in an approved sharps container.

## How This Works
L-Carnitine acts as an obligate cofactor for the carnitine palmitoyltransferase (CPT) enzyme system, shuttling long-chain fatty acids into mitochondria for β-oxidation[1]. Subcutaneous administration provides 100% bioavailability and bypasses gut bacterial conversion to TMAO, a metabolite linked to cardiovascular risk[4][9].

## Potential Benefits & Side Effects
*Observations from clinical and preclinical literature.*

### Potential Benefits
* Enhanced fat metabolism and mitochondrial ATP production.
* Modest weight loss and reduction in BMI (~1.2 kg average).
* Improved exercise capacity and reduced fatigue.
* Avoids TMAO production associated with oral dosing.

### Potential Side Effects
* Mild injection-site reactions (redness, swelling).
* Generally well-tolerated with a wide therapeutic margin.

## Lifestyle Factors
*Complementary strategies to optimize effects.*

* Pair with protein-forward nutrition and regular resistance/aerobic training.
* Maintain a modest caloric deficit (300–500 kcal/day) for fat loss goals.
* Prioritize 7–9 hours of quality sleep and maintain adequate hydration.

## Injection Technique
*Proper subcutaneous injection technique based on clinical best practices.*

1. Wash hands and gather sterile supplies.
2. Swab vial stopper with alcohol; allow to dry.
3. Draw prescribed dose (e.g., 100 units = 100 mg) and expel air bubbles.
4. Clean injection site (abdomen, thigh, or triceps) with alcohol.
5. Pinch skin and insert needle at 45–90° angle.
6. Inject steadily over 3–5 seconds; wait 10 seconds before withdrawing.
7. Dispose of syringe in sharps container and record dose in log.

---
**Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. L-Carnitine is provided for research purposes only and is not intended for human consumption.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the product
    found = False
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['bac_water_amount'] = "2.0 mL"
            p['concentration'] = "100 mg/mL"
            p['typical_dose_range'] = "50–100 mg once daily"
            p['syringe_units_note'] = "At 100 mg/mL, 1 unit = 0.01 mL = 1 mg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 2–4 weeks; do not freeze reconstituted solution."
            p['administration_route'] = "Subcutaneous injection, once daily."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "Reconstitute 200 mg vial with 2.0 mL bacteriostatic water to achieve a concentration of 100 mg/mL. At this concentration, 1 unit on a U-100 insulin syringe (0.01 mL) equals exactly 1 mg of L-Carnitine."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support mitochondrial fatty acid oxidation and energy metabolism while avoiding TMAO production associated with oral dosing[4]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks."
            p['protocol_dose_range'] = "50–100 mg daily with gradual titration."
            p['protocol_start_dose'] = "50 mg daily for Weeks 1–2 to assess tolerance."
            p['protocol_target_dose'] = "Increase to 100 mg daily from Week 3 onward."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) or below in dry, dark conditions; stable for months to years when frozen[13]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F) immediately after mixing. Use within 2–4 weeks. Do not freeze reconstituted solution."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "L-Carnitine plays a critical role in energy metabolism by shuttling long-chain fatty acids into mitochondria for β-oxidation. Subcutaneous administration provides 100% bioavailability and bypasses gut bacterial metabolism into TMAO, which is linked to cardiovascular risk."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Pair with protein-forward nutrition, regular exercise, modest caloric deficit for fat loss, adquate sleep, and optimal hydration."
            p['injection_technique'] = "Wash hands, swab vial/site, draw dose (1 unit = 1 mg), inject slowly SC at 45–90°, wait before withdrawal, dispose in sharps container, and log dose."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            p_data = p
            found = True
            break
            
    if not found:
        print(f"Product with slug {target_slug} not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated src/data/products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        update_query = """
        UPDATE products SET
            description = ?, bac_water_amount = ?, concentration = ?,
            typical_dose_range = ?, syringe_units_note = ?, storage_quick_note = ?,
            administration_route = ?, dosing_phases = ?, concentration_math = ?,
            reconstitution_steps = ?, supplies = ?, protocol_goal = ?,
            protocol_schedule = ?, protocol_dose_range = ?, protocol_start_dose = ?,
            protocol_target_dose = ?, storage_lyophilized = ?, storage_reconstituted = ?,
            important_notes = ?, mechanism = ?, benefits = ?, side_effects = ?,
            lifestyle_factors = ?, injection_technique = ?, "references" = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            p_data['description'], p_data['bac_water_amount'], p_data['concentration'],
            p_data['typical_dose_range'], p_data['syringe_units_note'], p_data['storage_quick_note'],
            p_data['administration_route'], p_data['dosing_phases'], p_data['concentration_math'],
            p_data['reconstitution_steps'], p_data['supplies'], p_data['protocol_goal'],
            p_data['protocol_schedule'], p_data['protocol_dose_range'], p_data['protocol_start_dose'],
            p_data['protocol_target_dose'], p_data['storage_lyophilized'], p_data['storage_reconstituted'],
            p_data['important_notes'], p_data['mechanism'], p_data['benefits'], p_data['side_effects'],
            p_data['lifestyle_factors'], p_data['injection_technique'], p_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_l_carnitine_200mg()
