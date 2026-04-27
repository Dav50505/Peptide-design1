import json
import os

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(file_path, 'r') as f:
    products = json.load(f)

# Find Testagen (20 mg) entry
testagen = next((p for p in products if p['slug'] == 'testagen-20mg'), None)

if testagen:
    testagen['bac_water_amount'] = "3.0 mL"
    testagen['concentration'] = "~6.67 mg/mL"
    testagen['typical_dose_range'] = "100–300 mcg once daily"
    testagen['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U-100 insulin syringe."
    testagen['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
    
    testagen['dosing_phases'] = json.dumps([
        {"phase": "Weeks 1–2", "dose": "100 mcg (0.1 mg)", "volume": "1.5 units (0.015 mL)"},
        {"phase": "Weeks 3–4", "dose": "150 mcg (0.15 mg)", "volume": "2.25 units (0.0225 mL)"},
        {"phase": "Weeks 5–8", "dose": "200 mcg (0.2 mg)", "volume": "3 units (0.03 mL)"},
        {"phase": "Weeks 9–12", "dose": "250–300 mcg (0.25–0.3 mg)", "volume": "3.75–4.5 units (0.0375–0.045 mL)"}
    ])
    
    testagen['concentration_math'] = "20 mg ÷ 3.0 mL = ~6.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    testagen['reconstitution_steps'] = json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ])
    
    testagen['supplies'] = json.dumps([
        "Peptide Vials (Testagen, 20 mg each): 8 weeks (~14 mg used) ≈ 1 vial, 12 weeks (~25 mg used) ≈ 2 vials, 16 weeks (~36 mg used) ≈ 2 vials",
        "Insulin Syringes (30- or 50-unit recommended for low-volume accuracy): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs, 16 weeks: 224 swabs"
    ])
    
    testagen['protocol_goal'] = "Support endocrine function research, particularly pituitary–gonadal axis modulation[1][2]."
    testagen['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
    testagen['protocol_dose_range'] = "100–300 mcg daily with gradual titration."
    testagen['protocol_start_dose'] = "100 mcg daily."
    testagen['protocol_target_dose'] = "200–300 mcg daily by Weeks 5–12."
    
    testagen['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure."
    testagen['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
    
    testagen['important_notes'] = json.dumps([
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Due to very low injection volumes (≤5 units), a 30- or 50-unit syringe is recommended for precision."
    ])
    
    testagen['mechanism'] = "Testagen (Lys‑Glu‑Asp‑Gly) belongs to a class of short bioregulatory peptides derived from anterior pituitary extracts[1]. Preclinical research in avian models demonstrates that this tetrapeptide can normalize thyroid hormone levels in hypophysectomized subjects and modulate endocrine signaling along the pituitary–gonadal axis[3][4]. These peptides are hypothesized to act through gene‑regulatory mechanisms influencing hormone synthesis and secretion[2]. No human clinical trials exist; current understanding is extrapolated from preclinical and in vitro studies."
    
    testagen['benefits'] = json.dumps([
        "Preclinical studies suggest normalization of thyroid hormone parameters in hypophysectomized models[3][4].",
        "Research indicates potential modulation of male reproductive hormones via pituitary pathways[2]."
    ])
    
    testagen['side_effects'] = json.dumps([
        "No published human safety or efficacy data; side-effect profile in humans remains unknown.",
        "Occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration."
    ])
    
    testagen['lifestyle_factors'] = "Maintain a balanced, nutrient-dense diet supporting endocrine health.\nEngage in regular physical activity to support hormonal balance.\nPrioritize quality sleep (7–9 hours) to optimize endogenous hormone rhythms.\nManage stress through mindfulness or other techniques to reduce cortisol interference."
    
    testagen['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.\nDo not aspirate for subcutaneous injections; inject slowly and steadily.\nRotate sites systematically (abdomen avoiding 2″ around navel, thighs, upper arms) to avoid tissue damage.\nUse a fine gauge needle (23–25 G, ½–⅝″) for comfort."
    
    testagen['references'] = json.dumps([
        {"title": "MDPI Molecules", "description": "The Inhibitory Effect and Adsorption Properties of Testagen Peptide on Copper Surfaces (structural characterization)", "url": "https://www.mdpi.com/1420-3049/27/15/4862"},
        {"title": "MDPI Molecules", "description": "Peptide Regulation of Gene Expression: A Systematic Review (bioregulatory peptide mechanisms)", "url": "https://www.mdpi.com/1420-3049/22/12/2201"},
        {"title": "PubMed", "description": "Effects of hypophyseal Lys‑Glu‑Asp‑Gly peptide on immunity, hemostasis, and thyroid function in hypophysectomized chickens", "url": "https://pubmed.ncbi.nlm.nih.gov/11252136/"},
        {"title": "PubMed", "description": "Effects of Lys‑Glu‑Asp‑Gly peptide on hormonal activity and thyroid morphology in hypophysectomized mature and old birds", "url": "https://pubmed.ncbi.nlm.nih.gov/11252137/"},
        {"title": "GenScript", "description": "Peptide Storage and Handling Guidelines (reconstitution and stability best practices)", "url": "https://www.genscript.com/peptide-storage-and-handling.html"},
        {"title": "JPT Peptide Technologies", "description": "How Long Do Peptides Last? (stability and storage considerations)", "url": "https://www.jpt.com/support/peptide-handling-and-storage/"},
        {"title": "CDC", "description": "Vaccine Administration: Subcutaneous Injection Technique (angle, site, no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "MedlinePlus", "description": "Subcutaneous (SQ) Injections: Patient Instructions (site rotation and technique)", "url": "https://medlineplus.gov/ency/patientinstructions/000630.htm"},
        {"title": "PMC", "description": "Subcutaneous Drug Delivery: Pharmacologic Considerations and Clinical Practice", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5689437/"},
        {"title": "PMC", "description": "Subcutaneous Injection Route: Pharmacokinetics and Clinical Applications Review", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10141639/"},
        {"title": "NCBI Bookshelf", "description": "Best Practices for Injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Pure Lab Peptides", "description": "Testagen (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/testagen-20mg/"}
    ])
    
    protocol_md = """# Testagen (20 mg Vial) Dosage Protocol


Testagen 20mg vial - Testagen dosage protocol
Quickstart Highlights
Testagen is a synthetic tetrapeptide with the sequence Lys‑Glu‑Asp‑Gly (KEDG), an anterior pituitary‑derived bioregulator studied for its role in modulating endocrine function, particularly the pituitary–gonadal axis[1][2]. Preclinical research indicates effects on thyroid hormone normalization and male reproductive hormone modulation[3][4]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water \u2192 ~6.67 mg/mL concentration.
* **Typical daily range**: 100–300 mcg once daily (gradual titration).
* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*


### Standard / Gradual Approach (3 mL = ~6.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg (0.1 mg) | 1.5 units (0.015 mL) |
| Weeks 3–4 | 150 mcg (0.15 mg) | 2.25 units (0.0225 mL) |
| Weeks 5–8 | 200 mcg (0.2 mg) | 3 units (0.03 mL) |
| Weeks 9–12 (optional) | 250–300 mcg (0.25–0.3 mg) | 3.75–4.5 units (0.0375–0.045 mL) |

**Frequency:** Inject once daily subcutaneously, consistent with preclinical study protocols[3][4]. For \u226410\u2011unit (\u22640.10 mL) administrations, consider 30\u2011 or 50\u2011unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake)[5].
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.


## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (Testagen, 20 mg each)**:
    * 8 weeks (~14 mg used) \u2248 1 vial
    * 12 weeks (~25 mg used) \u2248 2 vials
    * 16 weeks (~36 mg used) \u2248 2 vials
* **Insulin Syringes (30\u2011 or 50\u2011unit recommended for low\u2011volume accuracy)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
    * 8 weeks (1 vial): 3 mL \u2192 1 \u00d7 10 mL bottle
    * 12 weeks (2 vials): 6 mL \u2192 1 \u00d7 10 mL bottle
    * 16 weeks (2 vials): 6 mL \u2192 1 \u00d7 10 mL bottle
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs \u2192 recommend 2 \u00d7 100\u2011count boxes
    * 12 weeks: 168 swabs \u2192 recommend 2 \u00d7 100\u2011count boxes
    * 16 weeks: 224 swabs \u2192 recommend 3 \u00d7 100\u2011count boxes

<SupplierLinks
  peptide={{ name: "Testagen 20mg vial - Testagen dosage protocol", link: "https://purelabpeptides.com/product/testagen-20mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>


## Protocol Overview
*Concise summary of the once\u2011daily regimen.*

* **Goal**: Support endocrine function research, particularly pituitary\u2011gonadal axis modulation[1][2].
* **Schedule**: Daily subcutaneous injections for 8\u201312 weeks (extend to 16 weeks if desired).
* **Dose Range**: 100\u2013300 mcg daily with gradual titration.
* **Reconstitution**: 3.0 mL per 20 mg vial (~6.67 mg/mL) for accurate unit measurements.
* **Storage**: Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze\u2013thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start**: 100 mcg daily; increase by ~50 mcg every 2 weeks as tolerated.
* **Target**: 200\u2013300 mcg daily by Weeks 5\u201312.
* **Frequency**: Once per day (subcutaneous).
* **Cycle Length**: 8\u201312 weeks; optional extension to 16 weeks.
* **Timing**: Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality[5][6].*

* **Lyophilized**: Store at \u221220 \u00b0C (\u22124 \u00b0F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted**: Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); prepare aliquots if needed and avoid freeze\u2013thaw.
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes; dispose in a sharps container[7].
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[8].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.
* Due to very low injection volumes (\u22645 units), a 30\u2011 or 50\u2011unit syringe is recommended for precision.

## How This Works
Testagen (Lys\u2011Glu\u2011Asp\u2011Gly) belongs to a class of short bioregulatory peptides derived from anterior pituitary extracts[1]. Preclinical research in avian models demonstrates that this tetrapeptide can normalize thyroid hormone levels in hypophysectomized subjects and modulate endocrine signaling along the pituitary\u2011gonadal axis[3][4]. These peptides are hypothesized to act through gene\u2011regulatory mechanisms influencing hormone synthesis and secretion[2]. No human clinical trials exist; current understanding is extrapolated from preclinical and in vitro studies.


## Potential Benefits & Side Effects
*Observations from preclinical literature (no human trials available).*

* Preclinical studies suggest normalization of thyroid hormone parameters in hypophysectomized models[3][4].
* Research indicates potential modulation of male reproductive hormones via pituitary pathways[2].
* No published human safety or efficacy data; side\u2011effect profile in humans remains unknown.
* Occasional mild injection\u2011site reactions (redness/itch) may occur with subcutaneous administration.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Maintain a balanced, nutrient\u2011dense diet supporting endocrine health.
* Engage in regular physical activity to support hormonal balance.
* Prioritize quality sleep (7\u20139 hours) to optimize endogenous hormone rhythms.
* Manage stress through mindfulness or other techniques to reduce cortisol interference.

## Injection Technique
*General subcutaneous guidance from clinical best\u2011practice resources[9].*

1. Clean the vial stopper and skin with alcohol; allow to dry[7].
2. Pinch a skinfold; insert the needle at 45\u201390\u00b0 into subcutaneous tissue[7][8].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[7].
4. Rotate sites systematically (abdomen avoiding 2\u2033 around navel, thighs, upper arms) to avoid tissue damage[8].
5. Use a fine gauge needle (23\u201325 G, \u00bd\u2013\u21dd\u2033) for comfort[7].

## Recommended Source
We recommend **Pure Lab Peptides** for high\u2011purity Testagen (20 mg).

### Why Pure Lab Peptides?
* High\u2011purity (\u226599%), third\u2011party\u2011tested lots with batch COAs.
* Consistent, ISO\u2011aligned handling and documentation.
* Reliable fulfillment to maintain cold\u2011chain integrity.

[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/testagen-20mg/?wpam_id=14)


---
**Important Note**: This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. No human clinical trials exist for Testagen; all information is derived from preclinical research.


## References

1. **MDPI Molecules** \u2014 The Inhibitory Effect and Adsorption Properties of Testagen Peptide on Copper Surfaces (structural characterization) [View Source](https://www.mdpi.com/1420-3049/27/15/4862)
2. **MDPI Molecules** \u2014 Peptide Regulation of Gene Expression: A Systematic Review (bioregulatory peptide mechanisms) [View Source](https://www.mdpi.com/1420-3049/22/12/2201)
3. **PubMed** \u2014 Effects of hypophyseal Lys\u2011Glu\u2011Asp\u2011Gly peptide on immunity, hemostasis, and thyroid function in hypophysectomized chickens [View Source](https://pubmed.ncbi.nlm.nih.gov/11252136/)
4. **PubMed** \u2014 Effects of Lys\u2011Glu\u2011Asp\u2011Gly peptide on hormonal activity and thyroid morphology in hypophysectomized mature and old birds [View Source](https://pubmed.ncbi.nlm.nih.gov/11252137/)
5. **GenScript** \u2014 Peptide Storage and Handling Guidelines (reconstitution and stability best practices) [View Source](https://www.genscript.com/peptide-storage-and-handling.html)
6. **JPT Peptide Technologies** \u2014 How Long Do Peptides Last? (stability and storage considerations) [View Source](https://www.jpt.com/support/peptide-handling-and-storage/)
7. **CDC** \u2014 Vaccine Administration: Subcutaneous Injection Technique (angle, site, no aspiration) [View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)
8. **MedlinePlus** \u2014 Subcutaneous (SQ) Injections: Patient Instructions (site rotation and technique) [View Source](https://medlineplus.gov/ency/patientinstructions/000630.htm)
9. **PMC** \u2014 Subcutaneous Drug Delivery: Pharmacologic Considerations and Clinical Practice [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5689437/)
10. **PMC** \u2014 Subcutaneous Injection Route: Pharmacokinetics and Clinical Applications Review [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10141639/)
11. **NCBI Bookshelf** \u2014 Best Practices for Injection (asepsis, preparation, and administration) [View Source](https://www.ncbi.nlm.nih.gov/books/NBK138495/)
12. **Pure Lab Peptides** \u2014 Testagen (20 mg) product page (quality and batch documentation) [View Source](https://purelabpeptides.com/product/testagen-20mg/)
"""
    testagen['protocol'] = protocol_md.strip()

    with open(file_path, 'w') as f:
        json.dump(products, f, indent=2)
    print("Testagen updated successfully in products.json")
else:
    print("Testagen not found in products.json")
