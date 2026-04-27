import json

def update_product():
    with open('/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json', 'r') as f:
        products = json.load(f)

    # Find Tesamorelin 20mg
    target_product = None
    for p in products:
        if p.get('id') == 87 or p.get('slug') == 'tesamorelin-20mg':
            target_product = p
            break
    
    if not target_product:
        print("Product not found")
        return

    # Update fields
    target_product['description'] = "Tesamorelin is a synthetic 44-amino-acid peptide analog of Growth Hormone-Releasing Hormone (GHRH)[1]. It stimulates endogenous growth hormone release and raises IGF-1 levels, leading to enhanced lipolysis and metabolic benefits[2]. Tesamorelin is FDA-approved for reducing visceral adipose tissue in HIV-associated lipodystrophy and is studied for metabolic disorders and aging research[3][4]."
    target_product['vial_size'] = "20 mg"
    target_product['bac_water_amount'] = "3.0 mL"
    target_product['concentration'] = "~6.67 mg/mL"
    target_product['typical_dose_range'] = "1 mg \u2013 2 mg daily"
    target_product['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg on a U-100 insulin syringe."
    target_product['storage_quick_note'] = "Lyophilized: refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); reconstituted: refrigerate and use within 7 days with bacteriostatic water."
    target_product['administration_route'] = "Subcutaneous injection, once daily, preferably in the evening."
    
    target_product['dosing_phases'] = json.dumps([
        {"phase": "Week 1", "dose": "1 mg", "per_injection": "1000 mcg", "volume": "15 units (0.15 mL)"},
        {"phase": "Weeks 2\u201312+", "dose": "2 mg", "per_injection": "2000 mcg", "volume": "30 units (0.30 mL)"}
    ])
    
    target_product['concentration_math'] = "20 mg \u00f7 3.0 mL = ~6.67 mg/mL. At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg on a U-100 insulin syringe. To find injection volume: desired dose \u00f7 concentration = mL to draw. Multiply mL \u00d7 100 for units on a U-100 syringe."
    
    target_product['reconstitution_steps'] = json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl until dissolved (do not shake).",
        "Label and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light.",
        "Use within 7 days when reconstituted with bacteriostatic water[1]."
    ])
    
    target_product['supplies'] = json.dumps([
        "Peptide Vials (Tesamorelin, 20 mg each): 8 weeks \u2248 6 vials (105 mg total), 12 weeks \u2248 9 vials (161 mg total), 16 weeks \u2248 11 vials (217 mg total)",
        "Insulin Syringes (U-100, 1 mL capacity): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (6 vials): 18 mL \u2192 2 \u00d7 10 mL bottles, 12 weeks (9 vials): 27 mL \u2192 3 \u00d7 10 mL bottles, 16 weeks (11 vials): 33 mL \u2192 4 \u00d7 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day), 8 weeks: 112 swabs \u2192 recommend 2 \u00d7 100-count boxes, 12 weeks: 168 swabs \u2192 recommend 2 \u00d7 100-count boxes, 16 weeks: 224 swabs \u2192 recommend 3 \u00d7 100-count boxes"
    ])
    
    target_product['protocol_goal'] = "Reduce visceral adipose tissue and improve lipid profiles through sustained GH/IGF-1 elevation[3][4]."
    target_product['protocol_schedule'] = "Daily subcutaneous injections for 12\u201326 weeks (extendable to 52 weeks with medical supervision)[3]."
    target_product['protocol_dose_range'] = "2 mg (2000 mcg) daily after Week 1 titration."
    target_product['protocol_start_dose'] = "1 mg (1000 mcg) once daily (Week 1 titration)."
    target_product['protocol_target_dose'] = "2 mg (2000 mcg) once daily (standard FDA-approved dose)."
    
    target_product['storage_lyophilized'] = "Store at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); newer formulations (Egrifta SV) stable at 20\u201325 \u00b0C (68\u201377 \u00b0F) before reconstitution[1]."
    target_product['storage_reconstituted'] = "Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 7 days[1]. Do not freeze reconstituted solution; avoid repeated freeze-thaw cycles."
    
    target_product['important_notes'] = json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[10].",
        "Rotate injection sites (abdomen at least 2 inches from navel, thighs, upper arms) to reduce local irritation[6][10].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Monitor IGF-1 levels periodically due to potent GH stimulation; observe blood glucose in diabetic patients[9].",
        "Document daily dose and site rotation to maintain consistency."
    ])
    
    target_product['mechanism'] = "Tesamorelin mimics natural human GHRH by binding to pituitary GHRH receptors, triggering pulsatile growth hormone secretion and consequent IGF-1 elevation[2]. This cascade promotes lipolysis (fat breakdown), protein synthesis, and favorable metabolic shifts. In HIV-associated lipodystrophy, daily tesamorelin significantly reduces visceral adipose tissue and improves lipid profiles over 6\u201312 months[3][4]. Research also explores tesamorelin\u2019s potential to reduce liver fat in NAFLD patients and enhance cognitive function in older adults by restoring age-related GH/IGF-1 declines[4]."
    
    target_product['benefits'] = json.dumps([
        "Significant reduction in visceral adipose tissue (measurable after 3\u20136 months)[3].",
        "Improved lipid profiles and potential liver fat reduction in NAFLD[4].",
        "Enhanced cognitive function in older adults (research ongoing)[4].",
        "Well-tolerated with maintained benefits during continuous use up to 52 weeks[3]."
    ])
    
    target_product['side_effects'] = json.dumps([
        "Injection-site reactions: Mild redness, itching, pain, or bruising at injection area[9].",
        "Musculoskeletal symptoms: Joint pain (arthralgia), muscle aches, peripheral edema (mild swelling)[9].",
        "Carpal tunnel symptoms: Occasional tingling or numbness in extremities (dose-dependent, reversible).",
        "Metabolic monitoring: IGF-1 elevation requires monitoring; small increases in HbA1c observed in some patients[9]."
    ])
    
    target_product['lifestyle_factors'] = "Combine with a balanced, protein-forward diet to support GH/IGF-1 anabolic effects. Integrate resistance training and aerobic activity to maximize fat loss and metabolic benefits. Prioritize 7\u20139 hours of quality sleep to optimize natural GH pulsatility. Manage stress through mindfulness or relaxation techniques to support adherence and recovery."
    
    target_product['injection_technique'] = "Clean the vial stopper and skin with alcohol swabs; allow to air-dry completely. Pinch a skinfold at the injection site (abdomen preferred, at least 2 inches from navel)[6]. Insert the needle at 90\u00b0 (if adequate subcutaneous fat) or 45\u00b0 (if lean)[10]. Release the pinch, then inject slowly; wait 2\u20133 seconds before withdrawing. Rotate injection sites systematically (left/right abdomen, thighs, upper arms) to prevent lipohypertrophy[6]. Dispose of used syringes immediately in a puncture-proof sharps container[10]."
    
    references = [
        {"title": "NIH LIVERTOX", "description": "Tesamorelin - Clinical and Research Information on Drug-Induced Liver Injury (2018)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK548234/"},
        {"title": "Mayo Clinic", "description": "Tesamorelin (Subcutaneous route) - Drug Information (2025)", "url": "https://www.mayoclinic.org/drugs-supplements/tesamorelin-subcutaneous-route/description/drg-20074211/"},
        {"title": "J. Clin. Endocrinol. Metab.", "description": "Effects of tesamorelin in HIV-infected patients with excess abdominal fat: a pooled analysis (2010)", "url": "https://pubmed.ncbi.nlm.nih.gov/20562429/"},
        {"title": "PLoS ONE", "description": "Safety and metabolic effects of tesamorelin in patients with type 2 diabetes (2017)", "url": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0179538"},
        {"title": "Nature Reviews Endocrinology", "description": "Tesamorelin can improve cognitive function (Research Highlight) (2012)", "url": "https://www.nature.com/articles/nrendo.2012.155"},
        {"title": "MedlinePlus", "description": "Tesamorelin Injection - Drug Information (2025)", "url": "https://medlineplus.gov/druginfo/meds/a611001.html"},
        {"title": "FDA Label", "description": "EGRIFTA SV (tesamorelin) - Full Prescribing Information (2024)", "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/201277s000lbl.pdf"},
        {"title": "Drugs.com", "description": "Tesamorelin: Uses, Dosage, Side Effects, Warnings (2025)", "url": "https://www.drugs.com/mtm/tesamorelin.html"},
        {"title": "NIH LIVERTOX", "description": "Tesamorelin - Safety Profile (2018)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK548234/"},
        {"title": "Open RN", "description": "Administration of Parenteral Medications - Nursing Skills (2023)", "url": "https://wtcs.pressbooks.pub/nursingskills/chapter/18-3-administration-of-parenteral-medications/"},
        {"title": "Pure Lab Peptides", "description": "Tesamorelin 20 mg Product Page (Quality and batch documentation)", "url": "https://purelabpeptides.com/product/tesamorelin-20mg/"}
    ]
    target_product['references'] = json.dumps(references)
    
    protocol_markdown = """# Tesamorelin (20 mg Vial) Dosage Protocol

Tesamorelin 20mg vial - tesamorelin dosage protocol

## Quickstart Highlights
Tesamorelin is a synthetic 44-amino-acid peptide analog of Growth Hormone-Releasing Hormone (GHRH)[1]. It stimulates endogenous growth hormone release and raises IGF-1 levels, leading to enhanced lipolysis and metabolic benefits[2]. Tesamorelin is FDA-approved for reducing visceral adipose tissue in HIV-associated lipodystrophy and is studied for metabolic disorders and aging research[3][4].

* **Reconstitute**: Add 3.0 mL bacteriostatic water per 20 mg vial \u2192 ~6.67 mg/mL concentration.
* **Standard daily dose**: 2 mg (2000 mcg) once daily subcutaneously (FDA-approved protocol).
* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); reconstituted: refrigerate and use within 7 days with bacteriostatic water.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard FDA-Approved Protocol (3.0 mL = ~6.67 mg/mL)
| Week | Daily Dose (mg / mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Week 1 | 1 mg / 1000 mcg | 15 units (0.15 mL) |
| Weeks 2\u201312+ | 2 mg / 2000 mcg | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously, preferably in the evening to coincide with nocturnal GH release[5][6]. The 2 mg daily dose is the standard FDA-approved regimen for HIV lipodystrophy[7][8]. A one-week titration at 1 mg may improve tolerability before advancing to the full 2 mg dose.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl until dissolved (do not shake).
4. Label and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light.
5. Use within 7 days when reconstituted with bacteriostatic water[1].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8\u201316 week daily protocol at the standard 2 mg dose (after Week 1 titration).*

* **Peptide Vials (Tesamorelin, 20 mg each)**:
  * 8 weeks \u2248 6 vials (105 mg total)
  * 12 weeks \u2248 9 vials (161 mg total)
  * 16 weeks \u2248 11 vials (217 mg total)
* **Insulin Syringes (U-100, 1 mL capacity)**:
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
  * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
  * 8 weeks (6 vials): 18 mL \u2192 2 \u00d7 10 mL bottles
  * 12 weeks (9 vials): 27 mL \u2192 3 \u00d7 10 mL bottles
  * 16 weeks (11 vials): 33 mL \u2192 4 \u00d7 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs \u2192 recommend 2 \u00d7 100-count boxes
  * 12 weeks: 168 swabs \u2192 recommend 2 \u00d7 100-count boxes
  * 16 weeks: 224 swabs \u2192 recommend 3 \u00d7 100-count boxes

<SupplierLinks
  peptide={{ name: "Tesamorelin 20mg vial - tesamorelin dosage protocol", link: "https://purelabpeptides.com/product/tesamorelin-20mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100" }}
/>

## Protocol Overview
*Concise summary of the FDA-approved once-daily regimen.*

* **Goal:** Reduce visceral adipose tissue and improve lipid profiles through sustained GH/IGF-1 elevation[3][4].
* **Schedule:** Daily subcutaneous injections for 12\u201326 weeks (extendable to 52 weeks with medical supervision)[3].
* **Dose:** 2 mg (2000 mcg) daily after Week 1 titration.
* **Reconstitution:** 3.0 mL per 20 mg vial (~6.67 mg/mL) for accurate measurement.
* **Storage:** Lyophilized refrigerated; reconstituted refrigerated up to 7 days; avoid freeze-thaw.

## Dosing Protocol
*FDA-approved daily dosing approach with tolerability titration.*

* **Week 1**: 1 mg (1000 mcg) once daily to assess tolerability.
* **Weeks 2+**: 2 mg (2000 mcg) once daily (standard FDA-approved dose)[7][8].
* **Frequency**: Once per day (subcutaneous), preferably in the evening.
* **Cycle Length**: 12\u201326 weeks; clinical trials support up to 52 weeks with monitoring[3].
* **Timing**: Evening administration recommended; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality and efficacy.*

* **Lyophilized**: Store at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); newer formulations (Egrifta SV) stable at 20\u201325 \u00b0C (68\u201377 \u00b0F) before reconstitution[1].
* **Reconstituted (with bacteriostatic water)**: Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 7 days[1].
* **Reconstituted (with sterile water)**: Use immediately; discard any unused portion[1].
* **Do not freeze reconstituted solution; avoid repeated freeze-thaw cycles.**

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container[10].
* Rotate injection sites (abdomen at least 2 inches from navel, thighs, upper arms) to reduce local irritation[6][10].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Monitor IGF-1 levels periodically due to potent GH stimulation; observe blood glucose in diabetic patients[9].
* Document daily dose and site rotation to maintain consistency.

## How This Works
Tesamorelin mimics natural human GHRH by binding to pituitary GHRH receptors, triggering pulsatile growth hormone secretion and consequent IGF-1 elevation[2]. This cascade promotes lipolysis (fat breakdown), protein synthesis, and favorable metabolic shifts. In HIV-associated lipodystrophy, daily tesamorelin significantly reduces visceral adipose tissue and improves lipid profiles over 6\u201312 months[3][4]. Research also explores tesamorelin\u2019s potential to reduce liver fat in NAFLD patients and enhance cognitive function in older adults by restoring age-related GH/IGF-1 declines[4].

## Potential Benefits & Side Effects
*Observations from clinical trials and FDA-approved use.*

### Potential Benefits:
* Significant reduction in visceral adipose tissue (measurable after 3\u20136 months)[3].
* Improved lipid profiles and potential liver fat reduction in NAFLD[4].
* Enhanced cognitive function in older adults (research ongoing)[4].
* Well-tolerated with maintained benefits during continuous use up to 52 weeks[3].

### Common Side Effects:
* Injection-site reactions: Mild redness, itching, pain, or bruising at injection area[9].
* Musculoskeletal symptoms: Joint pain (arthralgia), muscle aches, peripheral edema (mild swelling)[9].
* Carpal tunnel symptoms: Occasional tingling or numbness in extremities (dose-dependent, reversible).
* Metabolic monitoring: IGF-1 elevation requires monitoring; small increases in HbA1c observed in some patients[9].

### Contraindications:
* Active malignancies (tesamorelin may accelerate growth of latent tumors)[9].
* Pregnancy (may harm fetus)[9].
* Known hypersensitivity to tesamorelin or mannitol[9].

## Lifestyle Factors
*Complementary strategies for optimal outcomes.*

* Combine with a balanced, protein-forward diet to support GH/IGF-1 anabolic effects.
* Integrate resistance training and aerobic activity to maximize fat loss and metabolic benefits.
* Prioritize 7\u20139 hours of quality sleep to optimize natural GH pulsatility.
* Manage stress through mindfulness or relaxation techniques to support adherence and recovery.

## Injection Technique
*Subcutaneous injection best practices from clinical guidelines[10].*

1. Clean the vial stopper and skin with alcohol swabs; allow to air-dry completely.
2. Pinch a skinfold at the injection site (abdomen preferred, at least 2 inches from navel)[6].
3. Insert the needle at 90\u00b0 (if adequate subcutaneous fat) or 45\u00b0 (if lean)[10].
4. Release the pinch, then inject slowly; wait 2\u20133 seconds before withdrawing.
5. Rotate injection sites systematically (left/right abdomen, thighs, upper arms) to prevent lipohypertrophy[6].
6. Dispose of used syringes immediately in a puncture-proof sharps container[10].

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. Tesamorelin is a prescription medication (FDA-approved as Egrifta\u00ae) for HIV-related lipodystrophy. Any off-label research use should comply with applicable laws and be conducted under appropriate supervision. This product is provided for laboratory research purposes only and is not intended for human or veterinary use. Consult a qualified medical professional before considering any therapeutic use of tesamorelin.

## References
1. **NIH LIVERTOX**. Tesamorelin - Clinical and Research Information on Drug-Induced Liver Injury.
2. **Mayo Clinic**. Tesamorelin (Subcutaneous route) - Drug Information.
3. **J. Clin. Endocrinol. Metab.** Effects of tesamorelin in HIV-infected patients with excess abdominal fat: a pooled analysis.
4. **PLoS ONE**. Safety and metabolic effects of tesamorelin in patients with type 2 diabetes.
5. **Nature Reviews Endocrinology**. Tesamorelin can improve cognitive function (Research Highlight).
6. **MedlinePlus**. Tesamorelin Injection - Drug Information.
7. **FDA Label**. EGRIFTA SV (tesamorelin) - Full Prescribing Information.
8. **Drugs.com**. Tesamorelin: Uses, Dosage, Side Effects, Warnings.
9. **NIH LIVERTOX**. Tesamorelin - Safety Profile.
10. **Open RN**. Administration of Parenteral Medications - Nursing Skills.
11. **Pure Lab Peptides**. Tesamorelin 20 mg Product Page."""
    
    target_product['protocol'] = protocol_markdown.strip()

    with open('/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json', 'w') as f:
        json.dump(products, f, indent=2)
    
    print("Successfully updated Tesamorelin 20mg")

if __name__ == "__main__":
    update_product()
