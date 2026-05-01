import json
import os

def update_tesamorelin_5mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find the tesamorelin-5mg product
    product = next((p for p in data if p.get('slug') == 'tesamorelin-5mg'), None)
    
    if not product:
        print("Product tesamorelin-5mg not found.")
        return

    # Update fields
    product['description'] = "Tesamorelin is a synthetic 44-amino-acid peptide analog of Growth Hormone-Releasing Hormone (GHRH)[1]. It stimulates endogenous growth hormone release and raises IGF-1 levels, leading to enhanced lipolysis and metabolic benefits[2]. Tesamorelin is FDA-approved for reducing visceral adipose tissue in HIV-associated lipodystrophy and is studied for metabolic disorders and aging research[3][4]."
    product['bac_water_amount'] = "2.5 mL"
    product['concentration'] = "2.0 mg/mL"
    product['typical_dose_range'] = "2 mg (2000 mcg) once daily"
    product['syringe_units_note'] = "At 2.0 mg/mL, 1 unit = 0.01 mL = 20 mcg on a U-100 insulin syringe."
    product['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C (35.6–46.4 °F); reconstituted: refrigerate and use within 7 days with bacteriostatic water."
    
    dosing_phases = [
        {"phase": "Week 1", "dose": "1 mg / 1000 mcg", "units": "50 units (0.50 mL)"},
        {"phase": "Weeks 2–12+", "dose": "2 mg / 2000 mcg", "units": "100 units (1.00 mL)"}
    ]
    product['dosing_phases'] = json.dumps(dosing_phases)
    
    product['concentration_math'] = "5 mg ÷ 2.5 mL = 2.0 mg/mL. At 2.0 mg/mL, 1 unit = 20 mcg."
    
    product['reconstitution_steps'] = json.dumps([
        "Draw 2.5 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Use within 7 days when reconstituted with bacteriostatic water[1]."
    ])
    
    product['supplies'] = json.dumps([
        "Peptide Vials (Tesamorelin, 5 mg each): 8 weeks ≈ 23 vials (112 mg total); 12 weeks ≈ 34 vials (168 mg total); 16 weeks ≈ 45 vials (224 mg total)",
        "Insulin Syringes (U-100, 1 mL capacity): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 2.5 mL per vial for reconstitution. 8 weeks (23 vials): 57.5 mL → 6 × 10 mL bottles; 12 weeks (34 vials): 85 mL → 9 × 10 mL bottles; 16 weeks (45 vials): 112.5 mL → 12 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100-count boxes; 12 weeks: 168 swabs → recommend 2 × 100-count boxes; 16 weeks: 224 swabs → recommend 3 × 100-count boxes"
    ])
    
    product['protocol_goal'] = "Reduce visceral adipose tissue and improve lipid profiles through sustained GH/IGF-1 elevation[3][4]."
    product['protocol_schedule'] = "Daily subcutaneous injections for 12–26 weeks (extendable to 52 weeks with medical supervision)[3]."
    product['protocol_dose_range'] = "2 mg (2000 mcg) daily after Week 1 titration."
    product['protocol_start_dose'] = "1 mg (1000 mcg) once daily to assess tolerability."
    product['protocol_target_dose'] = "2 mg (2000 mcg) once daily (standard FDA-approved dose)[7][8]."
    
    product['storage_lyophilized'] = "Store at 2–8 °C (35.6–46.4 °F); newer formulations (Egrifta SV) stable at 20–25 °C (68–77 °F) before reconstitution[1]."
    product['storage_reconstituted'] = "Reconstituted (with bacteriostatic water): Refrigerate at 2–8 °C (35.6–46.4 °F); use within 7 days[1]. Reconstituted (with sterile water): Use immediately; discard any unused portion[1]. Do not freeze."
    
    product['important_notes'] = json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[10].",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[6][10].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Monitor IGF-1 levels periodically due to potent GH stimulation; observe blood glucose in diabetic patients[9].",
        "Document daily dose and site rotation to maintain consistency."
    ])
    
    product['mechanism'] = "Tesamorelin mimics natural human GHRH by binding to pituitary GHRH receptors, triggering pulsatile growth hormone secretion and consequent IGF-1 elevation[2]. This cascade promotes lipolysis (fat breakdown), protein synthesis, and favorable metabolic shifts. In HIV-associated lipodystrophy, daily tesamorelin significantly reduces visceral adipose tissue and improves lipid profiles over 6–12 months[3][4]. Research also explores tesamorelin’s potential to reduce liver fat in NAFLD patients and enhance cognitive function in older adults by restoring age-related GH/IGF-1 declines[4]."
    
    product['benefits'] = json.dumps([
        "Significant reduction in visceral adipose tissue (measurable after 3–6 months)[3].",
        "Improved lipid profiles and potential liver fat reduction in NAFLD[4].",
        "Enhanced cognitive function in older adults (research ongoing)[4].",
        "Well-tolerated with maintained benefits during continuous use up to 52 weeks[3]."
    ])
    
    product['side_effects'] = json.dumps([
        "Injection-site reactions: Mild redness, itching, pain, or bruising at injection area[9].",
        "Musculoskeletal symptoms: Joint pain (arthralgia), muscle aches, peripheral edema (mild swelling)[9].",
        "Carpal tunnel symptoms: Occasional tingling or numbness in extremities (dose-dependent, reversible).",
        "Metabolic monitoring: IGF-1 elevation requires monitoring; small increases in HbA1c observed in some patients[9]."
    ])
    
    product['lifestyle_factors'] = "Combine with a balanced, protein-forward diet to support GH/IGF-1 anabolic effects. Integrate resistance training and aerobic activity to maximize fat loss and metabolic benefits. Prioritize 7–9 hours of quality sleep to optimize natural GH pulsatility. Manage stress through mindfulness or relaxation techniques to support adherence and recovery."
    
    product['injection_technique'] = "Clean the vial stopper and skin with alcohol swabs; allow to air-dry completely. Pinch a skinfold at the injection site (abdomen preferred, at least 2 inches from navel). Insert the needle at 90° (if adequate subcutaneous fat) or 45° (if lean). Release the pinch, then inject slowly; wait 2–3 seconds before withdrawing. Rotate injection sites systematically (left/right abdomen, thighs, upper arms) to prevent lipohypertrophy. Dispose of used syringes immediately in a puncture-proof sharps container."
    
    product['references'] = json.dumps([
        {"title": "NIH NIDDK (2018)", "description": "Tesamorelin – LiverTox: Clinical and Research Information", "url": "https://www.ncbi.nlm.nih.gov/books/NBK548545/"},
        {"title": "Mayo Clinic (2025)", "description": "Tesamorelin (Subcutaneous route) – Drug Information", "url": "https://www.mayoclinic.org/drugs-supplements/tesamorelin-subcutaneous-route/description/drg-20074697"},
        {"title": "J. Clin. Endocrinol. Metab. (2010)", "description": "Effects of tesamorelin in HIV-infected patients", "url": "https://academic.oup.com/jcem/article/95/9/4291/2835154"},
        {"title": "PLoS ONE (2017)", "description": "Safety and metabolic effects of tesamorelin in T2D", "url": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0179538"},
        {"title": "Nature Reviews Endocrinology (2012)", "description": "Tesamorelin can improve cognitive function", "url": "https://www.nature.com/articles/nrendo.2012.158"},
        {"title": "MedlinePlus (2025)", "description": "Tesamorelin Injection Information", "url": "https://medlineplus.gov/druginfo/meds/a611002.html"},
        {"title": "Theratechnologies (2024)", "description": "EGRIFTA SV (tesamorelin) – Full Prescribing Information", "url": "https://www.egriftasv.com/prescribing-information.pdf"},
        {"title": "Drugs.com (2025)", "description": "Tesamorelin: Uses, Dosage, Side Effects, Warnings", "url": "https://www.drugs.com/mtm/tesamorelin.html"},
        {"title": "NIH NIDDK (2018)", "description": "Tesamorelin – LiverTox (Safety Profile)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK548545/"},
        {"title": "Open RN (2023)", "description": "Administration of Parenteral Medications – Nursing Skills", "url": "https://wtcs.pressbooks.pub/nursingskills/chapter/18-2-administration-of-parenteral-medications/"},
        {"title": "Pure Lab Peptides", "description": "Tesamorelin 5 mg Product Page", "url": "https://purelabpeptides.com/product/tesamorelin-5mg/"}
    ])

    protocol = """# Tesamorelin (5 mg Vial) Dosage Protocol

Tesamorelin 5mg vial - Tesamorelin dosage protocol

## Quickstart Highlights
Tesamorelin is a synthetic 44-amino-acid peptide analog of Growth Hormone-Releasing Hormone (GHRH)[1]. It stimulates endogenous growth hormone release and raises IGF-1 levels, leading to enhanced lipolysis and metabolic benefits[2]. Tesamorelin is FDA-approved for reducing visceral adipose tissue in HIV-associated lipodystrophy and is studied for metabolic disorders and aging research[3][4].

* **Reconstitute**: Add 2.5 mL bacteriostatic water per 5 mg vial → 2.0 mg/mL concentration.
* **Standard daily dose**: 2 mg (2000 mcg) once daily subcutaneously (FDA-approved protocol).
* **Easy measuring**: At 2.0 mg/mL, 1 unit = 0.01 mL = 20 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: refrigerate at 2–8 °C (35.6–46.4 °F); reconstituted: refrigerate and use within 7 days with bacteriostatic water.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard FDA-Approved Protocol (2.5 mL = 2.0 mg/mL)
| Week | Daily Dose (mg / mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Week 1 | 1 mg / 1000 mcg | 50 units (0.50 mL) |
| Weeks 2–12+ | 2 mg / 2000 mcg | 100 units (1.00 mL) |

**Frequency:** Inject once daily subcutaneously, preferably in the evening to coincide with nocturnal GH release[5][6]. The 2 mg daily dose is the standard FDA-approved regimen for HIV lipodystrophy[7][8]. A one-week titration at 1 mg may improve tolerability before advancing to the full 2 mg dose.

### Reconstitution Steps
1. Draw 2.5 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. Use within 7 days when reconstituted with bacteriostatic water[1].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week daily protocol at the standard 2 mg dose (after Week 1 titration).*

* **Peptide Vials (Tesamorelin, 5 mg each)**:
    * 8 weeks ≈ 23 vials (112 mg total)
    * 12 weeks ≈ 34 vials (168 mg total)
    * 16 weeks ≈ 45 vials (224 mg total)
* **Insulin Syringes (U-100, 1 mL capacity)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 2.5 mL per vial for reconstitution.
    * 8 weeks (23 vials): 57.5 mL → 6 × 10 mL bottles
    * 12 weeks (34 vials): 85 mL → 9 × 10 mL bottles
    * 16 weeks (45 vials): 112.5 mL → 12 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
    * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

## Protocol Overview
*Concise summary of the FDA-approved once-daily regimen.*

* **Goal**: Reduce visceral adipose tissue and improve lipid profiles through sustained GH/IGF-1 elevation[3][4].
* **Schedule**: Daily subcutaneous injections for 12–26 weeks (extendable to 52 weeks with medical supervision)[3].
* **Dose**: 2 mg (2000 mcg) daily after Week 1 titration.
* **Reconstitution**: 2.5 mL per 5 mg vial (2.0 mg/mL) for accurate measurement.
* **Storage**: Lyophilized refrigerated; reconstituted refrigerated up to 7 days; avoid freeze-thaw.

## Dosing Protocol
*FDA-approved daily dosing approach with tolerability titration.*

* **Week 1**: 1 mg (1000 mcg) once daily to assess tolerability.
* **Weeks 2+**: 2 mg (2000 mcg) once daily (standard FDA-approved dose)[7][8].
* **Frequency**: Once per day (subcutaneous), preferably in the evening.
* **Cycle Length**: 12–26 weeks; clinical trials support up to 52 weeks with monitoring[3].
* **Timing**: Evening administration recommended; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality and efficacy.*

* **Lyophilized**: Store at 2–8 °C (35.6–46.4 °F); newer formulations (Egrifta SV) stable at 20–25 °C (68–77 °F) before reconstitution[1].
* **Reconstituted (with bacteriostatic water)**: Refrigerate at 2–8 °C (35.6–46.4 °F); use within 7 days[1].
* **Reconstituted (with sterile water)**: Use immediately; discard any unused portion[1].
* **Do not freeze** reconstituted solution; avoid repeated freeze-thaw cycles.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container[10].
* Rotate injection sites (abdomen at least 2 inches from navel, thighs, upper arms) to reduce local irritation[6][10].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Monitor IGF-1 levels periodically due to potent GH stimulation; observe blood glucose in diabetic patients[9].
* Document daily dose and site rotation to maintain consistency.

## How This Works
Tesamorelin mimics natural human GHRH by binding to pituitary GHRH receptors, triggering pulsatile growth hormone secretion and consequent IGF-1 elevation[2]. This cascade promotes lipolysis (fat breakdown), protein synthesis, and favorable metabolic shifts. In HIV-associated lipodystrophy, daily tesamorelin significantly reduces visceral adipose tissue and improves lipid profiles over 6–12 months[3][4]. Research also explores tesamorelin’s potential to reduce liver fat in NAFLD patients and enhance cognitive function in older adults by restoring age-related GH/IGF-1 declines[4].

## Potential Benefits & Side Effects
*Observations from clinical trials and FDA-approved use.*

**Potential Benefits:**
* Significant reduction in visceral adipose tissue (measurable after 3–6 months)[3].
* Improved lipid profiles and potential liver fat reduction in NAFLD[4].
* Enhanced cognitive function in older adults (research ongoing)[4].
* Well-tolerated with maintained benefits during continuous use up to 52 weeks[3].

**Common Side Effects:**
* Injection-site reactions: Mild redness, itching, pain, or bruising at injection area[9].
* Musculoskeletal symptoms: Joint pain (arthralgia), muscle aches, peripheral edema (mild swelling)[9].
* Carpal tunnel symptoms: Occasional tingling or numbness in extremities (dose-dependent, reversible).
* Metabolic monitoring: IGF-1 elevation requires monitoring; small increases in HbA1c observed in some patients[9].

**Contraindications:**
* Active malignancies (tesamorelin may accelerate growth of latent tumors)[9].
* Pregnancy (may harm fetus)[9].
* Known hypersensitivity to tesamorelin or mannitol[9].

## Lifestyle Factors
*Complementary strategies for optimal outcomes.*

* Combine with a balanced, protein-forward diet to support GH/IGF-1 anabolic effects.
* Integrate resistance training and aerobic activity to maximize fat loss and metabolic benefits.
* Prioritize 7–9 hours of quality sleep to optimize natural GH pulsatility.
* Manage stress through mindfulness or relaxation techniques to support adherence and recovery.

## Injection Technique
*Subcutaneous injection best practices from clinical guidelines[10].*

1. Clean the vial stopper and skin with alcohol swabs; allow to air-dry completely.
2. Pinch a skinfold at the injection site (abdomen preferred, at least 2 inches from navel)[6].
3. Insert the needle at 90° (if adequate subcutaneous fat) or 45° (if lean)[10].
4. Release the pinch, then inject slowly; wait 2–3 seconds before withdrawing.
5. Rotate injection sites systematically (left/right abdomen, thighs, upper arms) to prevent lipohypertrophy[6].
6. Dispose of used syringes immediately in a puncture-proof sharps container[10].

**Recommended Source**
We recommend Pure Lab Peptides for high-purity Tesamorelin (5 mg).

**Why Pure Lab Peptides?**
* High-purity, third-party-tested lots with batch COAs (≥99% purity).
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.
* Dedicated customer support for research applications.
[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/tesamorelin-5mg/)

> **Important Note**
> This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. Tesamorelin is a prescription medication (FDA-approved as Egrifta®) for HIV-related lipodystrophy. Any off-label research use should comply with applicable laws and be conducted under appropriate supervision. This product is provided for laboratory research purposes only and is not intended for human or veterinary use. Consult a qualified medical professional before considering any therapeutic use of tesamorelin.

## References

1. **NIH NIDDK (2018)** — Tesamorelin – LiverTox: Clinical and Research Information [View Source](https://www.ncbi.nlm.nih.gov/books/NBK548545/)
2. **Mayo Clinic (2025)** — Tesamorelin (Subcutaneous route) – Drug Information [View Source](https://www.mayoclinic.org/drugs-supplements/tesamorelin-subcutaneous-route/description/drg-20074697)
3. **J. Clin. Endocrinol. Metab. (2010)** — Effects of tesamorelin in HIV-infected patients [View Source](https://academic.oup.com/jcem/article/95/9/4291/2835154)
4. **PLoS ONE (2017)** — Safety and metabolic effects of tesamorelin in T2D [View Source](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0179538)
5. **Nature Reviews Endocrinology (2012)** — Tesamorelin can improve cognitive function [View Source](https://www.nature.com/articles/nrendo.2012.158)
6. **MedlinePlus (2025)** — Tesamorelin Injection Information [View Source](https://medlineplus.gov/druginfo/meds/a611002.html)
7. **Theratechnologies (2024)** — EGRIFTA SV (tesamorelin) – Full Prescribing Information [View Source](https://www.egriftasv.com/prescribing-information.pdf)
8. **Drugs.com (2025)** — Tesamorelin: Uses, Dosage, Side Effects, Warnings [View Source](https://www.drugs.com/mtm/tesamorelin.html)
9. **NIH NIDDK (2018)** — Tesamorelin – LiverTox (Safety Profile) [View Source](https://www.ncbi.nlm.nih.gov/books/NBK548545/)
10. **Open RN (2023)** — Administration of Parenteral Medications – Nursing Skills [View Source](https://wtcs.pressbooks.pub/nursingskills/chapter/18-2-administration-of-parenteral-medications/)
11. **Pure Lab Peptides** — Tesamorelin 5 mg Product Page [View Source](https://purelabpeptides.com/product/tesamorelin-5mg/)
"""
    product['protocol'] = protocol

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("Product tesamorelin-5mg updated successfully in products.json")

if __name__ == "__main__":
    update_tesamorelin_5mg()
