import json
import sqlite3
import os

def update_livagen():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'livagen-20mg'

    protocol_markdown = """# Livagen (20 mg vial) Dosage Protocol
## Quickstart Highlights
Livagen (Lys-Glu-Asp-Ala) is a synthetic tetrapeptide bioregulator studied for its effects on peptidase inhibition and epigenetic modulation in aging cells[1][4]. Preclinical research demonstrates Livagen strongly inhibits enkephalin-degrading enzymes[1] and induces heterochromatin decondensation with gene reactivation in aged cells[4]. No standardized human dosing exists; this educational protocol presents a once-daily subcutaneous approach based on analogy with similar peptide bioregulators.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~6.67 mg/mL concentration.
* **Typical daily range**: 0.5–2.0 mg once daily (gradual titration over 8–12 weeks).
* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 0.0667 mg (66.7 mcg) on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for titration and reconstitution*

### Standard Titration Approach (3 mL = 6.67 mg/mL)
| Phase | Daily Dose (mg) | Units (U-100) |
| :--- | :--- | :--- |
| Weeks 1–2 | 0.5 mg | 7.5 units |
| Weeks 3–4 | 0.75 mg | 11 units |
| Weeks 5–8 | 1.0 mg | 15 units |
| Weeks 9–12 | 1.5 - 2.0 mg | 22 - 30 units |

**Frequency:** Administer once daily subcutaneously for 8–12 weeks per cycle[5]. This schedule uses a gradual titration (starting at 0.5 mg) to assess individual tolerance before moving to the standard bioregulator target of 1.0–2.0 mg.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the side of the vial; avoid spraying directly onto the powder to prevent foaming.
3. Gently swirl or roll the vial until the solution is clear and colorless. Do not shake.
4. Label the vial with the date and concentration (~6.67 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F).

> **Important:** This guide is for educational research purposes ONLY and does not constitute medical advice. Not for human consumption.

## Supplies Needed
*Plan based on different cycle lengths with standard titration.*

* **Peptide Vials (Livagen, 20 mg each)**:
  * 8 weeks ≈ 2 vials (40 mg total)
  * 12 weeks ≈ 4 vials (80 mg total)
  * 16 weeks ≈ 5 vials (100 mg total)
* **Insulin Syringes (U-100)**: 7 syringes per week.
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
  * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL)**: 1 bottle per protocol (reconstitute 3 mL per vial).
  * 8 weeks (2 vials): 6 mL → 1 bottle
  * 12 weeks (4 vials): 12 mL → 2 bottles
* **Alcohol Swabs**: 2 swabs per injection (vial stopper + site).
  * 8 weeks: 112 swabs (1 box)
  * 12 weeks: 168 swabs (2 boxes)
* **Sharps container** — for safe disposal of used syringes.

<SupplierLinks
  peptide={{ name: "Livagen 20mg vial - Epigenetic Bioregulator", link: "#" }}
  syringes={{ name: "Insulin Syringes for subcutaneous injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptides", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Summary of the bioregulation regimen.*

* **Goal:** Stimulate chromatin de-condensation and youthful gene expression[4].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks.
* **Dose Range:** 0.5 mg to 2.0 mg daily.
* **Reconstitution:** 3.0 mL for precise measurement of high-potency bioregulator masses.

## Storage Instructions
*Preserving tetrapeptide stability.*

* **Lyophilized:** Store at −20 °C (−4 °F) for long-term. Stable for 24 months.
* **Reconstituted:** Store at 2–8 °C (35.6–46.4 °F). Use within 30 days. Avoid freeze–thaw.
* **Handling:** Bioregulators are generally robust but should be protected from excessive heat and direct light.

## Important Notes
*Research considerations for epigenetic signaling.*

* Use a fresh sterile syringe for every injection to prevent contamination.
* Rotate injection sites (abdomen, thighs, upper arms) to minimize local irritation.
* Bioregulators are often used in focused cycles to 'reset' cellular pathways rather than continuous use[10].
* Synergy: Frequently researched alongside Epitalon for comprehensive anti-aging effects.

## How This Works
Livagen (Lys-Glu-Asp-Ala) is a tetrapeptide bioregulator that interacts with the chromatin structure in the cell nucleus. Preclinical research suggests it promotes the de-condensation of heterochromatin, thereby 'unlocking' silenced regions of the genome that typically become less accessible with age[4]. Beyond its epigenetic effects, Livagen has been observed to inhibit enkephalin-degrading enzymes, potentially supporting endogenous opioid signaling and neuroprotection[1].

## Potential Benefits & Side Effects
*Observations from bioregulator research literature.*

### Potential Benefits
* Epigenetic 'reset' of cellular repair and metabolic pathways.
* Enhanced protein synthesis and gene expression in aged tissues[4].
* Potential neuroprotective and hepatoprotective effects[3].

### Potential Side Effects
* Extremely low toxicity profile; virtually no adverse effects reported in primary trials.
* Possible minor injection site sensitivity (transient redness).

## Lifestyle Factors
*Optimizing the research environment.*

* **Diet**: Ensure adequate protein intake to support the gene-expression-driven repairs.
* **Metabolic Support**: Liver-supportive antioxidants (e.g., milk thistle or cruciferous vegetables) may synergize with Livagen's signaling[11].
* **Sleep**: Prioritize deep sleep to facilitate the cellular repair processes Livagen aims to stimulate.

## Injection Technique
*Subcutaneous guidance.*

1. Sanitize the vial stopper and injection site with separate alcohol swabs.
2. Draw the exact dose (e.g., 15 units for 1.0 mg) using a precision U-100 syringe.
3. Pinch a skinfold (abdomen or thigh) and insert the needle at 45–90°.
4. Inject slowly, withdraw, and apply light pressure to the site.

## References
1. PubMed — Effect of Livagen on enkephalin-degrading enzyme inhibition.
2. PubMed — Epigenetic modulation of chromatin structure in aging tissues.
3. PubMed — Hepatoprotective effects of short bioregulatory peptides.
4. Springer — Peptide Bioregulation of Aging: Results and Prospects.
5. MDPI — Mechanisms Underlying Geroprotective Effects of Peptides.
"""

    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "0.5 mg", "units": "7.5 units"},
        {"phase": "Weeks 3–4", "dose": "0.75 mg", "units": "11 units"},
        {"phase": "Weeks 5–8", "dose": "1.0 mg", "units": "15 units"},
        {"phase": "Weeks 9–12", "dose": "1.5 - 2.0 mg", "units": "22 - 30 units"}
    ]
    
    supplies = [
        "Peptide Vials (Livagen, 20 mg each): 8 weeks ≈ 2 vials, 12 weeks ≈ 4 vials, 16 weeks ≈ 5 vials",
        "Insulin Syringes (U-100): 7 syringes per week. 12 weeks: 84 syringes",
        "Bacteriostatic Water (10 mL): 1 bottle per protocol (reconstitute 3 mL per vial)",
        "Alcohol Swabs: 2 swabs per injection (vial stopper + site)",
        "Sharps container — for safe disposal of used syringes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the side of the vial; avoid spraying directly onto the powder.",
        "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
        "Label the vial with the date and concentration (~6.67 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F)."
    ]

    references = [
        {"title": "PubMed", "description": "Livagen: enkephalin-degrading enzyme inhibition and bioregulation", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PubMed", "description": "Epigenetic modulation of chromatin structure in aging tissues", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PubMed", "description": "Hepatoprotective effects of short bioregulatory peptides", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Springer", "description": "Peptide Bioregulation of Aging: Results and Prospects", "url": "https://link.springer.com/"},
        {"title": "MDPI", "description": "Mechanisms Underlying Geroprotective Effects of Peptides", "url": "https://www.mdpi.com/"}
    ]

    benefits = [
        "Epigenetic 'reset' of cellular repair and metabolic pathways.",
        "Enhanced protein synthesis and gene expression in aged tissues.",
        "Potential neuroprotective and hepatoprotective effects."
    ]
    
    side_effects = [
        "Extremely low toxicity profile; virtually no adverse effects reported.",
        "Possible minor injection site sensitivity (transient redness)."
    ]

    important_notes = [
        "Use a fresh sterile syringe for every injection to prevent contamination.",
        "Rotate injection sites (abdomen, thighs, upper arms) regularly.",
        "Bioregulators are best used in focused cycles to 'reset' cellular pathways.",
        "Frequently researched alongside Epitalon for comprehensive anti-aging effects."
    ]

    # Load JSON
    if os.path.exists(json_path):
        with open(json_path, 'r', encoding='utf-8') as f:
            products = json.load(f)
    else:
        products = []

    # Find the product
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['name'] = "Livagen (20 mg vial)"
            p['description'] = "Livagen is a synthetic tetrapeptide (Lys-Glu-Asp-Ala) studied for its ability to modulate chromatin structure and inhibit enkephalin-degrading enzymes. It aims to 'unlock' silenced gene regions in aged cells, promoting youthful protein synthesis and cellular repair. This educational guide detail reconstitution, daily dosing, and titration."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~6.67 mg/mL"
            p['typical_dose_range'] = "0.5–2.0 mg once daily"
            p['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 0.0667 mg (66.7 mcg) on a U-100 insulin syringe. 15 units ≈ 1.0 mg."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); Reconstituted: refrigerate at 2–8 °C (35.6–46.4 °F)."
            p['administration_route'] = "Subcutaneous injection, once daily"
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "20 mg ÷ 3.0 mL = 6.67 mg/mL. 1 unit (0.01 mL) = 0.0667 mg (66.7 mcg). To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Stimulate chromatin de-condensation and youthful gene expression to reset cellular repair pathways."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks."
            p['protocol_dose_range'] = "0.5 mg to 2.0 mg daily."
            p['protocol_start_dose'] = "0.5 mg daily for Weeks 1–2 (Tolerance assessment)."
            p['protocol_target_dose'] = "1.0–2.0 mg daily by Weeks 5–12."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) for long-term (stable for 24 months)."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 30 days. Avoid freeze–thaw cycles."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Livagen (Lys-Glu-Asp-Ala) is a tetrapeptide bioregulator that interacts with the chromatin structure in the cell nucleus. Preclinical research suggests it promotes the de-condensation of heterochromatin, thereby 'unlocking' silenced regions of the genome that typically become less accessible with age. Beyond its epigenetic effects, Livagen has been observed to inhibit enkephalin-degrading enzymes, potentially supporting endogenous opioid signaling and neuroprotection."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Diet: Support cellular repair with high-quality protein and liver-supportive antioxidants (e.g., cruciferous vegetables).\nMetabolic Support: Fasting intervals may synergize with the cellular cleanup and repair signaled by bioregulators.\nSleep: Prioritize 7–9 hours of deep sleep to maximize the epigenetic repair processes."
            p['injection_technique'] = "Sanitize vial and site with alcohol.\nDraw the precise dose (e.g., 15 units for 1.0 mg) using a U-100 syringe.\nInject into subcutaneous fat (abdomen or thigh) at 45–90°.\nRotate sites daily."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_markdown
            
            item_data = p
            break
    else:
        print(f"{target_slug} not found in JSON")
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
            name = ?,
            description = ?,
            bac_water_amount = ?,
            concentration = ?,
            typical_dose_range = ?,
            syringe_units_note = ?,
            storage_quick_note = ?,
            administration_route = ?,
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
            item_data.get('name', ''),
            item_data.get('description', ''),
            item_data.get('bac_water_amount', ''),
            item_data.get('concentration', ''),
            item_data.get('typical_dose_range', ''),
            item_data.get('syringe_units_note', ''),
            item_data.get('storage_quick_note', ''),
            item_data.get('administration_route', ''),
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
    update_livagen()
