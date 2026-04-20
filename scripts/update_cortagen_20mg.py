import json
import sqlite3
import os

def update_cortagen():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'cortagen-20mg'

    protocol_markdown = """# Cortagen dosage protocol
## Quickstart Highlights
Cortagen dosage protocols are designed around this synthetic tetrapeptide (Ala-Glu-Asp-Pro) that belongs to the Khavinson bioregulator class, studied for its neuroprotective and neuroregenerative properties[1][2]. Research indicates Cortagen may support peripheral nerve regeneration, enhance cognitive function, reduce oxidative stress in neural tissues, and promote cellular repair mechanisms without significant adverse effects at therapeutic doses[3][4]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → 6.67 mg/mL (6670 mcg/mL) concentration.
* **Typical daily range**: 1000–2000 mcg once daily (morning administration preferred).
* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard Approach (3 mL = 6.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 1000 mcg | 15 units (0.15 mL) |
| Weeks 3–4 | 2000 mcg | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously, preferably in the morning[5]. This schedule uses a practical dilution (3.0 mL) to ensure accurate measurement. For administrations requiring high precision, consider using 30-unit or 50-unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the inside wall of the vial; avoid spraying directly onto the powder to prevent foaming.
3. Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.
4. Label the vial with the date, compound name, and concentration (6.67 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 4-week or 8-week daily protocol with titration.*

* **Peptide Vials (Cortagen, 20 mg each)**:
  * 4 weeks ≈ 3 vials (at average 1500 mcg/day = 42 mg total)
  * 8 weeks ≈ 5 vials
* **Insulin Syringes (U-100, 30-unit or 50-unit recommended)**:
  * Per week: 7 syringes (1/day)
  * 4 weeks: 28 syringes
  * 8 weeks: 56 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
  * 4 weeks (3 vials): 9 mL → 1 × 10 mL bottle
  * 8 weeks (5 vials): 15 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 4 weeks: 56 swabs → recommend 1 × 100-count box
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
* **Sharps container** — for safe disposal of used syringes.

<SupplierLinks
  peptide={{ name: "Cortagen 20mg vial - Cortagen dosage protocol", link: "https://purelabpeptides.com/product/cortagen-20mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once-daily morning regimen.*

* **Goal:** Support neural regeneration, cognitive function, and cellular repair mechanisms over time[1][3].
* **Schedule:** Daily subcutaneous injections for 4 weeks (extend to 8 weeks if desired).
* **Dose Range:** 1000–2000 mcg daily with optional titration.
* **Reconstitution:** 3.0 mL per 20 mg vial (6.67 mg/mL) for clear unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested titration approach.*

* **Start:** 1000 mcg (1 mg) daily for Weeks 1–2 to assess individual tolerance.
* **Target:** 2000 mcg (2 mg) daily by Weeks 3–4.
* **Frequency:** Once per day (subcutaneous).
* **Cycle Length:** 4–8 weeks; consider a break after the cycle.
* **Timing:** Morning administration preferred to align with daily cognitive demand; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) for long-term; 2–8 °C acceptable for short-term[10].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days and avoid freeze–thaw.
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use a new sterile insulin syringe for each administration. Dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to minimize local tissue irritation[8].
* Inject slowly and steadily; a mild stinging sensation may occur briefly.
* Document each dose including amount, site, and time to maintain consistency.
* Allow refrigerated vials to warm slightly (1–2 minutes) before drawing to reduce discomfort.

## How This Works
Cortagen (Ala-Glu-Asp-Pro) is a synthetic tetrapeptide derived from amino acid analysis of the natural brain cortex preparation Cortexin[3]. It acts as a gene expression modulator and epigenetic regulator, influencing the synthesis of proteins involved in neuronal growth, differentiation, and stress resistance[6][7]. Preclinical studies demonstrate that Cortagen can upregulate neurotrophic factors, reduce oxidative stress markers, and accelerate peripheral nerve regeneration—increasing nerve fiber growth rate and conduction velocity by 27–40% in injury models[1]. In chronic cerebral ischemia models, Cortagen improved behavioral recovery and protected against oxidative damage[2].

## Potential Benefits & Side Effects
*Observations from preclinical and clinical literature.*

* Supports peripheral nerve regeneration and recovery from nerve injury[1].
* Demonstrates neuroprotective effects in ischemia and oxidative stress models[2].
* May enhance cognitive function and memory through synaptic plasticity promotion[4][5].
* Shows regulatory effects on gene expression in neural and cardiac tissues[3][6].
* **Safety Profile:** Generally well tolerated at therapeutic research doses with no significant adverse effects reported[5]. Occasional mild injection-site reactions (redness/itch) may occur.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Maintain a nutrient-rich diet with adequate protein, omega-3 fatty acids, and antioxidants to support neural health.
* Engage in regular physical activity and cognitive exercises to reinforce neuroplasticity.
* Prioritize quality sleep and stress management to support cellular repair and recovery.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[8][9].*

1. Clean the vial stopper and skin with alcohol; allow to air dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.
3. Do not aspirate for subcutaneous injections; inject slowly and steadily.
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy.

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/cortagen-20mg/) for high-purity Cortagen (20 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

<Button href=\"https://purelabpeptides.com/product/cortagen-20mg/\" variant=\"primary\">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. PubMed  
**— Effect of tetrapeptide cortagen on regeneration of sciatic nerve (nerve growth rate and conduction velocity improvements)**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

2. PubMed  
**— Cortexin and cortagen as correcting agents in functional and metabolic disorders in the brain in chronic ischemia**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

3. PubMed (Neuroendocrinology Letters)  
**— Elucidation of the effect of brain cortex tetrapeptide Cortagen on gene expression in mouse heart by microarray**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

4. PubMed (Biogerontology)  
**— Peptide bioregulation of aging: results and prospects (lifespan extension and biomarker modulation)**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

5. Bentham Open (Open Neuropsychopharmacology Journal)  
**— Modulatory effects of Cortexin and Cortagen on locomotor activity and anxiety-related behavior in mice**  
[View Source](https://benthamopen.com/)

6. MDPI (Molecules)  
**— Peptide Regulation of Gene Expression: A Systematic Review (epigenetic mechanisms)**  
[View Source](https://www.mdpi.com/)

7. Springer (Bulletin of Experimental Biology and Medicine)  
**— Mechanisms Underlying Geroprotective Effects of Peptides**  
[View Source](https://link.springer.com/)

8. MedlinePlus  
**— Subcutaneous (SQ) injections: technique, site selection, and procedure**  
[View Source](https://medlineplus.gov/ency/patientinstructions/000430.htm)

9. CDC (Subcut Injection PDF)  
**— Vaccine Administration: Subcutaneous (SUBCUT) Injection technique and guidance**  
[View Source](https://www.cdc.gov/vaccines/hcp/admin/techniques.html)

10. Bachem  
**— Handling and Storage Guidelines for Peptides (stability and storage conditions)**  
[View Source](https://www.bachem.com/)

11. MDPI (International Journal of Molecular Sciences)  
**— Short Peptides Protect Fibroblast-Derived Induced Neurons from Age-Related Changes**  
[View Source](https://www.mdpi.com/journal/ijms)

12. Wikipedia  
**— Cortagen (tetrapeptide overview and background)**  
[View Source](https://en.wikipedia.org/wiki/Cortagen)

13. Pure Lab Peptides  
**— Cortagen (20 mg) product page (quality and batch documentation)**  
[View Source](https://purelabpeptides.com/product/cortagen-20mg/)
"""

    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "1000 mcg (1 mg)", "units": "15 units", "volume": "0.15 mL"},
        {"phase": "Weeks 3–4", "dose": "2000 mcg (2 mg)", "units": "30 units", "volume": "0.30 mL"}
    ]
    
    supplies = [
        "Peptide Vials (Cortagen, 20 mg each): 4 weeks ≈ 3 vials (at average 1500 mcg/day = 42 mg total), 8 weeks ≈ 5 vials",
        "Insulin Syringes (U-100, 30-unit or 50-unit recommended): Per week: 7 syringes (1/day), 4 weeks: 28 syringes, 8 weeks: 56 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 4 weeks (3 vials): 9 mL → 1 × 10 mL bottle, 8 weeks (5 vials): 15 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 4 weeks: 56 swabs → recommend 1 × 100-count box, 8 weeks: 112 swabs → recommend 2 × 100-count boxes",
        "Sharps container — for safe disposal of used syringes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the inside wall of the vial; avoid spraying directly onto the powder.",
        "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
        "Label the vial with the date, compound name, and concentration (6.67 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "PubMed", "description": "Effect of tetrapeptide cortagen on regeneration of sciatic nerve (nerve growth rate and conduction velocity improvements)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PubMed", "description": "Cortexin and cortagen as correcting agents in functional and metabolic disorders in the brain in chronic ischemia", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PubMed (Neuroendocrinology Letters)", "description": "Elucidation of the effect of brain cortex tetrapeptide Cortagen on gene expression in mouse heart by microarray", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PubMed (Biogerontology)", "description": "Peptide bioregulation of aging: results and prospects (lifespan extension and biomarker modulation)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Bentham Open (Open Neuropsychopharmacology Journal)", "description": "Modulatory effects of Cortexin and Cortagen on locomotor activity and anxiety-related behavior in mice", "url": "https://benthamopen.com/"},
        {"title": "MDPI (Molecules)", "description": "Peptide Regulation of Gene Expression: A Systematic Review (epigenetic mechanisms)", "url": "https://www.mdpi.com/"},
        {"title": "Springer (Bulletin of Experimental Biology and Medicine)", "description": "Mechanisms Underlying Geroprotective Effects of Peptides", "url": "https://link.springer.com/"},
        {"title": "MedlinePlus", "description": "Subcutaneous (SQ) injections: technique, site selection, and procedure", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "CDC (Subcut Injection PDF)", "description": "Vaccine Administration: Subcutaneous (SUBCUT) Injection technique and guidance", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "Bachem", "description": "Handling and Storage Guidelines for Peptides (stability and storage conditions)", "url": "https://www.bachem.com/"},
        {"title": "MDPI (International Journal of Molecular Sciences)", "description": "Short Peptides Protect Fibroblast-Derived Induced Neurons from Age-Related Changes", "url": "https://www.mdpi.com/journal/ijms"},
        {"title": "Wikipedia", "description": "Cortagen (tetrapeptide overview and background)", "url": "https://en.wikipedia.org/wiki/Cortagen"},
        {"title": "Pure Lab Peptides", "description": "Cortagen (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/cortagen-20mg/"}
    ]

    benefits = [
        "Supports peripheral nerve regeneration and recovery from nerve injury[1].",
        "Demonstrates neuroprotective effects in ischemia and oxidative stress models[2].",
        "May enhance cognitive function and memory through synaptic plasticity promotion[4][5].",
        "Shows regulatory effects on gene expression in neural and cardiac tissues[3][6]."
    ]
    
    side_effects = [
        "Generally well tolerated at therapeutic research doses with no significant adverse effects reported[5].",
        "Occasional mild injection-site reactions (redness, itching) may occur with subcutaneous administration."
    ]

    important_notes = [
        "Use a new sterile insulin syringe for each administration. Dispose of used syringes in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to minimize local tissue irritation.",
        "Inject slowly and steadily. A mild stinging or burning sensation may occur briefly.",
        "Document each dose including the amount, injection site, time, and any observations.",
        "Allow refrigerated vials to warm slightly (1–2 minutes) before drawing to reduce injection discomfort."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Cortagen is a synthetic tetrapeptide (Ala-Glu-Asp-Pro) that belongs to the Khavinson bioregulator class, studied for its neuroprotective and neuroregenerative properties[1][2]. Research indicates Cortagen may support peripheral nerve regeneration, enhance cognitive function, reduce oxidative stress in neural tissues, and promote cellular repair mechanisms without significant adverse effects at therapeutic doses[3][4]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "6.67 mg/mL"
            p['typical_dose_range'] = "1000–2000 mcg once daily"
            p['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "20 mg ÷ 3.0 mL = 6.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support neural regeneration, cognitive function, and cellular repair mechanisms over time[1][3]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 4 weeks (extend to 8 weeks if desired)."
            p['protocol_dose_range'] = "1000–2000 mcg daily with optional titration."
            p['protocol_start_dose'] = "1000 mcg (1 mg) daily for Weeks 1–2."
            p['protocol_target_dose'] = "2000 mcg (2 mg) daily by Weeks 3–4."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) for long-term; 2–8 °C acceptable for short-term. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days and avoid freeze–thaw."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Cortagen (Ala-Glu-Asp-Pro) is a synthetic tetrapeptide derived from amino acid analysis of the natural brain cortex preparation Cortexin[3]. It acts as a gene expression modulator and epigenetic regulator, influencing the synthesis of proteins involved in neuronal growth, differentiation, and stress resistance[6][7]. Preclinical studies demonstrate that Cortagen can upregulate neurotrophic factors, reduce oxidative stress markers, and accelerate peripheral nerve regeneration—increasing nerve fiber growth rate and conduction velocity by 27–40% in injury models[1]. In chronic cerebral ischemia models, Cortagen improved behavioral recovery and protected against oxidative damage[2]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Maintain a nutrient-rich diet with adequate protein, omega-3 fatty acids, and antioxidants to support neural health.\nEngage in regular physical activity and cognitive exercises to reinforce neuroplasticity.\nPrioritize quality sleep and stress management to support cellular repair and recovery."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.\nDo not aspirate for subcutaneous injections; inject slowly and steadily.\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_markdown
            
            item_data = p
            break
    else:
        print("Cortagen 20mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        # Check if 'protocol' column exists (it doesn't in schema.ts, but let's be sure or skip)
        # Based on my check earlier, it doesn't.
        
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
            "references" = ?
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
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_cortagen()
