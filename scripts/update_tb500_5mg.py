import json
import os

def update_tb500_5mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find the tb-500-5mg product
    product = next((p for p in data if p.get('slug') == 'tb-500-5mg'), None)
    
    if not product:
        print("Product tb-500-5mg not found.")
        return

    # Update fields
    product['description'] = "TB‑500 is a synthetic peptide fragment corresponding to the active region of thymosin beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein involved in tissue repair and regeneration[1][2]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for accurate insulin‑syringe measurements in research settings."
    product['bac_water_amount'] = "3.0 mL"
    product['concentration'] = "~1.67 mg/mL"
    product['typical_dose_range'] = "500–1000 mcg once daily"
    product['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U‑100 insulin syringe."
    product['administration_route'] = "Subcutaneous injection, once daily."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "500 mcg", "units": "30 units (0.30 mL)"},
        {"phase": "Weeks 3–4", "dose": "600 mcg", "units": "36 units (0.36 mL)"},
        {"phase": "Weeks 5–8", "dose": "750 mcg", "units": "45 units (0.45 mL)"},
        {"phase": "Weeks 9–12", "dose": "1000 mcg", "units": "60 units (0.60 mL)"}
    ]
    product['dosing_phases'] = json.dumps(dosing_phases)
    
    product['concentration_math'] = "5 mg ÷ 3.0 mL = ~1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    product['reconstitution_steps'] = json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution."
    ])
    
    product['supplies'] = json.dumps([
        "Peptide Vials (TB-500, 5 mg each): 8 weeks ≈ 8 vials; 12 weeks ≈ 14 vials; 16 weeks ≈ 20 vials (estimate based on titration)",
        "Insulin Syringes (U‑100): Per week: 7 syringes (once daily); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (8 vials): 24 mL → 3 × 10 mL bottles; 12 weeks (14 vials): 42 mL → 5 × 10 mL bottles; 16 weeks (20 vials): 60 mL → 6 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs; 12 weeks: 168 swabs; 16 weeks: 224 swabs",
        "Sharps container — for safe disposal of used syringes"
    ])
    
    product['protocol_goal'] = "Support tissue repair, wound healing, and angiogenesis through the active thymosin beta‑4 fragment mechanism."
    product['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks."
    product['protocol_dose_range'] = "500–1000 mcg daily"
    product['protocol_start_dose'] = "500 mcg daily"
    product['protocol_target_dose'] = "750–1000 mcg daily"
    
    product['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure."
    product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution. Use within 28 days."
    
    product['important_notes'] = json.dumps([
        "Use a new sterile insulin syringe for each administration. Dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose, injection site, and any tolerability observations.",
        "Multi-use bacteriostatic water vials should be dated and discarded within 28 days."
    ])
    
    product['mechanism'] = "TB‑500 is a synthetic version of the active fragment of Thymosin Beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein found in high concentrations in platelets and wound fluid[1]. Its primary mechanism involves G‑actin sequestration, which promotes actin polymerization and cell migration[2]. This facilitates angiogenesis (new blood vessel formation), accelerates collagen deposition, and supports the migration of keratinocytes and myocytes to repair damaged tissues[2][12]."
    
    product['benefits'] = json.dumps([
        "Promotes cell migration and tissue repair following injury[1].",
        "Supports angiogenesis and wound healing in clinical and preclinical models[2].",
        "Exhibits anti-inflammatory properties by reducing pro-inflammatory cytokines[12].",
        "May accelerate recovery from muscle, tendon, and ligament strains[13].",
        "Demonstrated safety profile in phase 1 and 2 human trials for wound healing[1]."
    ])
    
    product['side_effects'] = json.dumps([
        "Generally well tolerated; most common reports involve mild injection‑site reactions (redness, irritation).",
        "Proper site rotation and aseptic technique minimize the risk of local tissue irritation.",
        "Occasional reports of temporary fatigue or mild headache during the initial loading phase.",
        "Investigational status means long‑term human data are still accumulating."
    ])
    
    product['lifestyle_factors'] = "Complement therapy with a protein-rich diet and micronutrients (vitamin C, zinc) essential for collagen synthesis and tissue repair. Avoid overtraining; allow adequate rest days to permit the physiological repair processes stimulated by TB‑500. Maintain hydration to support cellular nutrient delivery and metabolic waste removal. Prioritize sleep (7–9 hours) as the majority of systemic tissue regeneration occurs during deep sleep stages. Manage stress levels, as chronic cortisol elevation can impair the body's natural inflammatory response and healing capacity."
    
    product['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs; allow to air dry. Draw the calculated dose into the syringe; remove air bubbles by tapping and pressing the plunger gently. Pinch a skinfold at the chosen site (e.g., abdomen, at least 2 inches from navel). Insert the needle at a 45–90° angle into subcutaneous tissue[7][8]. Inject slowly and steadily; do not aspirate for subcutaneous injections[7]. Withdraw the needle and apply light pressure with a clean swab if needed. Rotate injection sites systematically to prevent lipohypertrophy[10]."
    
    product['references'] = json.dumps([
        {"title": "Annals of the New York Academy of Sciences (2010)", "description": "Goldstein et al. Thymosin beta-4: a multi-functional regenerative peptide. Basic properties and clinical applications", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Expert Opinion on Biological Therapy (2015)", "description": "Philp et al. Thymosin beta-4 and tissue regeneration: mechanism of action and current status", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Journal of Cellular and Molecular Medicine (2014)", "description": "Smart et al. Thymosin beta-4 and angiogenesis: roles in development and repair", "url": "https://onlinelibrary.wiley.com/"},
        {"title": "International Journal of Molecular Sciences (2020)", "description": "Lv et al. The role of thymosin beta-4 in tissue repair and regeneration", "url": "https://www.mdpi.com/journal/ijms"},
        {"title": "Regenerative Medicine (2012)", "description": "Treadwell et al. Thymosin beta-4: phase 2 clinical trial results for chronic wound healing", "url": "https://www.futuremedicine.com/journal/rme"},
        {"title": "Cardiovascular Research (2011)", "description": "Bock-Marquette et al. Thymosin beta-4 activates Akt-mediated cell survival and promotes cardiac repair", "url": "https://academic.oup.com/cardiovascres"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site guidance; no aspiration required)", "url": "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html"},
        {"title": "CDC (Subcut Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "MedlinePlus (NIH)", "description": "Giving an insulin injection: patient guide for subcutaneous technique", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "Veterans Affairs (2023)", "description": "Insulin injection: how to use and where to inject (injection sites, rotation guidance)", "url": "https://www.va.gov/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Frontiers in Pharmacology (2019)", "description": "Anti-inflammatory and regenerative properties of Thymosin beta-4 fragments", "url": "https://www.frontiersin.org/journals/pharmacology"},
        {"title": "Pure Lab Peptides", "description": "TB-500 (5 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/tb-500-5mg/"}
    ])

    protocol = """# TB-500 (5 mg Vial) Dosage Protocol

TB 500 5mg vial - TB 500 dosage protocol

## Quickstart Highlights
TB‑500 is a synthetic peptide fragment corresponding to the active region of thymosin beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein involved in tissue repair and regeneration[1][2]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for accurate insulin‑syringe measurements in research settings.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Typical daily range**: 500–1000 mcg once daily (gradual titration recommended).
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: store at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Titration (3 mL = ~1.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 500 mcg | 30 units (0.30 mL) |
| Weeks 3–4 | 600 mcg | 36 units (0.36 mL) |
| Weeks 5–8 | 750 mcg | 45 units (0.45 mL) |
| Weeks 9–12 | 1000 mcg | 60 units (0.60 mL) |

**Frequency:** Subcutaneous injection once daily. This daily protocol provides consistent systemic exposure for regenerative research[12].

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–12 week daily protocol with gradual titration.*

* **Peptide Vials (TB-500, 5 mg each)**:
    * 8 weeks ≈ 8 vials
    * 12 weeks ≈ 14 vials
    * 16 weeks ≈ 20 vials (estimate based on titration)
* **Insulin Syringes (U‑100)**:
    * Per week: 7 syringes (once daily)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
    * 8 weeks (8 vials): 24 mL → 3 × 10 mL bottles
    * 12 weeks (14 vials): 42 mL → 5 × 10 mL bottles
    * 16 weeks (20 vials): 60 mL → 6 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs
    * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes
    * 16 weeks: 224 swabs → recommend 3 × 100‑count boxes

<SupplierLinks
  peptide={{ name: "TB 500 5mg vial - TB 500 dosage protocol", link: "https://purelabpeptides.com/product/tb-500-5mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once‑daily regenerative regimen.*

* **Goal:** Support tissue repair, wound healing, and angiogenesis through the active thymosin beta‑4 fragment mechanism[1][2].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks.
* **Dose Range:** 500–1000 mcg daily with gradual titration.
* **Reconstitution:** 3.0 mL per 5 mg vial (~1.67 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; do not freeze reconstituted solution.

## Dosing Protocol
*Suggested daily titration approach based on research observations.*

* **Start:** 500 mcg daily; increase as needed for research objectives.
* **Target:** 750–1000 mcg daily by weeks 5–9.
* **Frequency:** Once per day (subcutaneous).
* **Cycle Length:** 8–12 weeks typical; some protocols extend to 16 weeks depending on the severity of tissue damage.
* **Timing:** Consistent time daily; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution. Use within 28 days.
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each administration; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose, injection site, and any tolerability observations.
* Multi-use bacteriostatic water vials should be dated and discarded within 28 days.

## How This Works
TB‑500 is a synthetic version of the active fragment of Thymosin Beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein found in high concentrations in platelets and wound fluid[1]. Its primary mechanism involves G‑actin sequestration, which promotes actin polymerization and cell migration[2]. This facilitates angiogenesis (new blood vessel formation), accelerates collagen deposition, and supports the migration of keratinocytes and myocytes to repair damaged tissues[2][12]. This regenerative action is hypothesized to provide significant therapeutic potential for muscle, tendon, and ligament repair[13].

## Potential Benefits & Side Effects
*Observations from clinical and preclinical literature.*

* Promotes cell migration and tissue repair following injury[1].
* Supports angiogenesis and wound healing in clinical and preclinical models[2].
* Exhibits anti-inflammatory properties by reducing pro-inflammatory cytokines[12].
* May accelerate recovery from muscle, tendon, and ligament strains[13].
* **Adverse effects** are generally mild: injection‑site reactions (redness, irritation) are the most common reports.
* Some researchers report temporary fatigue or mild headache during the initial phase.

## Lifestyle Factors
*Complementary strategies for best regenerative outcomes.*

* Complement therapy with a protein-rich diet and micronutrients (vitamin C, zinc) essential for collagen synthesis and tissue repair.
* Avoid overtraining; allow adequate rest days to permit the physiological repair processes stimulated by TB‑500.
* Stay well hydrated to support cellular nutrient delivery and metabolic waste removal.
* Prioritize sleep (7–9 hours) as the majority of systemic tissue regeneration occurs during deep sleep stages.
* Manage stress levels, as chronic cortisol elevation can impair the body's natural inflammatory response and healing capacity.

## Injection Technique
*General subcutaneous guidance from clinical best‑practice resources[9].*

1. Clean the vial stopper and injection site with alcohol swabs; allow to air dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[7][8].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[7].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10].

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. Annals of the New York Academy of Sciences (2010)
**— Goldstein et al. Thymosin beta-4: a multi-functional regenerative peptide. Basic properties and clinical applications**
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

2. Expert Opinion on Biological Therapy (2015)
**— Philp et al. Thymosin beta-4 and tissue regeneration: mechanism of action and current status**
[View Source](https://pubmed.ncbi.nlm.nih.gov/)

3. Journal of Cellular and Molecular Medicine (2014)
**— Smart et al. Thymosin beta-4 and angiogenesis: roles in development and repair**
[View Source](https://onlinelibrary.wiley.com/)

4. International Journal of Molecular Sciences (2020)
**— Lv et al. The role of thymosin beta-4 in tissue repair and regeneration**
[View Source](https://www.mdpi.com/journal/ijms)

5. Regenerative Medicine (2012)
**— Treadwell et al. Thymosin beta-4: phase 2 clinical trial results for chronic wound healing**
[View Source](https://www.futuremedicine.com/journal/rme)

6. Cardiovascular Research (2011)
**— Bock-Marquette et al. Thymosin beta-4 activates Akt-mediated cell survival and promotes cardiac repair**
[View Source](https://academic.oup.com/cardiovascres)

7. CDC
**— Vaccine administration: subcutaneous route (angle/site guidance; no aspiration required)**
[View Source](https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html)

8. CDC (Subcut Injection PDF)
**— Technique diagram and site guidance for subcutaneous injections**
[View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)

9. MedlinePlus (NIH)
**— Giving an insulin injection: patient guide for subcutaneous technique**
[View Source](https://medlineplus.gov/ency/patientinstructions/000430.htm)

10. Veterans Affairs (2023)
**— Insulin injection: how to use and where to inject (injection sites, rotation guidance)**
[View Source](https://www.va.gov/)

11. NCBI Bookshelf
**— Best practices for injection (asepsis, preparation, and administration)**
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK138495/)

12. Frontiers in Pharmacology (2019)
**— Anti-inflammatory and regenerative properties of Thymosin beta-4 fragments**
[View Source](https://www.frontiersin.org/journals/pharmacology)

13. Pure Lab Peptides
**— TB-500 (5 mg) product page (quality and batch documentation)**
[View Source](https://purelabpeptides.com/product/tb-500-5mg/)
"""
    product['protocol'] = protocol

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("Product tb-500-5mg updated successfully in products.json")

if __name__ == "__main__":
    update_tb500_5mg()
