import json
import os

def update_mazdutide_10mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    for p in products:
        if p['slug'] == 'mazdutide-10mg':
            p['vial_size'] = "10 mg"
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~3.33 mg/mL"
            p['typical_dose_range'] = "2.5–5 mg weekly (up to 10 mg advanced)"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C; avoid freeze–thaw cycles.[7]"
            p['administration_route'] = "Subcutaneous injection once weekly."
            
            p['dosing_phases'] = json.dumps([
                {"week": "Weeks 1–4", "dose": "2.5 mg (2,500 mcg)", "units": "75 units (0.75 mL)"},
                {"week": "Weeks 5–8+", "dose": "5 mg (5,000 mcg)", "units": "150 units (1.50 mL)"}
            ])
            
            p['reconstitution_steps'] = json.dumps([
                "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
                "Inject slowly down the vial wall; avoid foaming.",
                "Gently swirl until dissolved (do not shake vigorously).",
                "Label with date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
            ])
            
            p['supplies'] = json.dumps([
                "Peptide Vials (Mazdutide, 10 mg each): 8 weeks ≈ 3 vials; 12 weeks ≈ 5 vials; 16 weeks ≈ 7 vials",
                "Insulin Syringes (U‑100, 1 mL or 3 mL capacity): 8 weeks: 8 syringes; 12 weeks: 12 syringes; 16 weeks: 16 syringes",
                "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for standard reconstitution. 16 weeks (7 vials): 21 mL → 3 × 10 mL bottles",
                "Alcohol Swabs: One for the vial stopper + one for the injection site each week. 16 weeks: 32 swabs → recommend 1 x 100-count box"
            ])
            
            p['protocol_goal'] = "Support chronic weight management and metabolic improvement through dual GLP‑1/glucagon receptor activation.[2][3]"
            p['protocol_schedule'] = "Once‑weekly subcutaneous injections for 8–12 weeks minimum (clinical trials ranged from 12–48 weeks)."
            p['protocol_dose_range'] = "2.5–5 mg weekly with gradual titration; advanced protocols may reach 10 mg."
            p['protocol_start_dose'] = "2.5 mg once weekly for first 4 weeks to establish tolerability."
            p['protocol_target_dose'] = "Advance to 5 mg weekly at week 5; maintain for remainder of protocol (weeks 5–12+)."
            
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) or below in dry, dark conditions; protect from moisture."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use bacteriostatic water for multi‑dose stability.[9] Do not freeze reconstituted solution."
            
            p['important_notes'] = json.dumps([
                "Use a new sterile insulin syringe for each weekly injection; dispose in a proper sharps container.[9]",
                "Rotate injection sites weekly (abdomen, thighs, upper arms) to minimize local irritation and lipoatrophy.[8][10]",
                "For doses requiring >3 mL volume, split into two separate injections at different sites for comfort and absorption.",
                "Allow reconstituted vials to reach room temperature before withdrawing dose to reduce viscosity.",
                "Document dose, injection site, and any side effects to track response and optimize protocol."
            ])
            
            p['mechanism'] = "Mazdutide functions as a dual agonist at both GLP‑1 and glucagon receptors, combining the appetite‑suppressing and glucose‑lowering effects of GLP‑1 with the energy‑expenditure benefits of glucagon activation.[2][6] This dual mechanism distinguishes it from single‑target GLP‑1 agonists and has shown robust weight loss efficacy in clinical trials. Phase 2 studies demonstrated 6.7–11.3% body weight reduction at 3–6 mg weekly doses over 24 weeks.[2] A 48‑week phase 3 trial reported sustained weight loss of 11–14% with 4–6 mg weekly maintenance.[3]"
            
            p['benefits'] = json.dumps([
                "Significant body weight reduction (6–14% over 24–48 weeks) in obesity trials.[2][3][5]",
                "Meaningful HbA1c improvement (~1.7% reduction) in type 2 diabetes populations.[4]",
                "Favorable metabolic effects including improved lipid profiles and glucose control.",
                "Convenient once‑weekly dosing improves adherence compared to daily regimens."
            ])
            
            p['side_effects'] = json.dumps([
                "Gastrointestinal effects (nausea, vomiting, diarrhea, constipation) are the most common adverse events, typically mild‑to‑moderate.[5]",
                "Injection‑site reactions (redness, swelling, mild discomfort) may occur; rotate sites to minimize.",
                "Gradual dose titration significantly improves tolerability and reduces discontinuation rates.[1][2]"
            ])
            
            p['lifestyle_factors'] = "Maintain a balanced, nutrient‑dense diet with adequate protein to support lean mass during weight loss.\nCombine regular resistance training with aerobic exercise to preserve muscle and enhance metabolic adaptations.\nPrioritize consistent sleep (7–9 hours nightly) and stress management.\nStay well‑hydrated and monitor electrolyte intake."
            
            p['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs; allow to air‑dry completely.\nUse aseptic technique: wipe stoppers, use sterile needles, and avoid touching needle tip.\nPinch a skinfold and insert the needle at 45–90° into subcutaneous fatty tissue (not muscle).\nDo not aspirate for subcutaneous injections; inject slowly and steadily over 5–10 seconds.\nWithdraw needle and apply gentle pressure with a clean swab; do not rub vigorously.\nRotate injection sites systematically: abdomen (at least 2 inches from navel), front/outer thighs, or outer upper arms.\nFor volumes >3 mL, divide dose into two injections at separate sites for comfort and absorption."
            
            p['references'] = json.dumps([
                {"title": "EClinicalMedicine (PubMed)", "description": "Phase 1b trial: Safety and efficacy of mazdutide 9–10 mg in Chinese adults with overweight/obesity", "url": "https://pubmed.ncbi.nlm.nih.gov/36382171/"},
                {"title": "Nature Communications", "description": "Phase 2 randomized controlled trial of mazdutide in Chinese overweight/obese adults", "url": "https://www.nature.com/articles/s41467-022-31124-x"},
                {"title": "New England Journal of Medicine", "description": "Phase 3 trial: Once‑weekly mazdutide in Chinese adults with obesity or overweight (48‑week results)", "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2307158"},
                {"title": "Diabetes Care (PubMed)", "description": "Phase 2 trial: Efficacy and safety of mazdutide in Chinese patients with type 2 diabetes (20‑week results)", "url": "https://pubmed.ncbi.nlm.nih.gov/38237145/"},
                {"title": "Frontiers in Endocrinology", "description": "Systematic review and meta‑analysis: Efficacy and safety of mazdutide on weight loss", "url": "https://www.frontiersin.org/articles/10.3389/fendo.2023.1182283/full"},
                {"title": "International Journal of Obesity (Nature)", "description": "Review: Pipeline for future obesity medications (including mazdutide dual agonist mechanism)", "url": "https://www.nature.com/articles/s41366-023-01306-y"},
                {"title": "Bachem Peptide Technical Guide", "description": "Handling and storage guidelines for peptides (lyophilized and in solution)", "url": "https://www.bachem.com/service-support/peptide-handling-guide/"},
                {"title": "CDC", "description": "Vaccine administration: Subcutaneous injection technique", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection-6-50e.pdf"},
                {"title": "CDC", "description": "Injection safety for healthcare personnel", "url": "https://www.cdc.gov/injectionsafety/ip-guide/index.html"},
                {"title": "NCBI Bookshelf", "description": "Clinical procedures: Subcutaneous injections", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
                {"title": "Pure Lab Peptides", "description": "Mazdutide (10 mg) product page (quality documentation and batch COAs)", "url": "https://purelabpeptides.com/product/mazdutide-10mg/"}
            ])
            
            # The protocol field with full markdown as requested
            p['protocol'] = """# Mazdutide (10 mg Vial) Dosage Protocol

## Mazdutide 10mg vial - Mazdutide dosage protocol
### Quickstart Highlights
Mazdutide (IBI362) is a long‑acting dual GLP‑1/glucagon receptor agonist developed for chronic weight management and type 2 diabetes. Phase 2 and 3 clinical trials have demonstrated substantial weight loss (6–14% reduction over 24–48 weeks) with mostly mild gastrointestinal side effects. This educational protocol presents a once‑weekly subcutaneous approach with practical dilution for clear insulin‑syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration (standard protocol).
* **Typical weekly range**: 2.5–5 mg once weekly with gradual titration.
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.[7]

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and weekly dosing*

### Standard / Gradual Titration (3.0 mL = ~3.33 mg/mL)
| Week | Weekly Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–4 | 2.5 mg (2,500 mcg) | 75 units (0.75 mL) |
| Weeks 5–8+ | 5 mg (5,000 mcg) | 150 units (1.50 mL) |

**Frequency:** Inject once weekly subcutaneously. This schedule mirrors clinical trial protocols with gradual titration to improve tolerability.[1][2] The 3.0 mL dilution provides practical unit measurements for standard maintenance doses.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl until dissolved (do not shake vigorously).
4. Label with date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

### Advanced / High‑Dose Protocol (2.0 mL = 5.0 mg/mL)
| Week | Weekly Dose | Units (per injection) (mL) | Notes |
| :--- | :--- | :--- | :--- |
| Weeks 1–4 | 5 mg (5,000 mcg) | 100 units (1.00 mL) | 0.5 vials |
| Weeks 5–8 | 7.5 mg (7,500 mcg) | 150 units (1.50 mL) | 0.75 vials |
| Weeks 9–12+ | 10 mg (10,000 mcg) | 200 units (2.00 mL) | 1 vial |

**Caution:** High‑dose protocols (7.5–10 mg weekly) have been explored in phase 1b research but require careful monitoring and clinical oversight.[1] Doses above 6 mg increase the risk of gastrointestinal side effects. The 2.0 mL reconstitution provides higher concentration to reduce injection volume. For doses requiring >3.0 mL total volume, split into two separate injections at different sites.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week weekly protocol with gradual titration to 5 mg maintenance.*

* **Peptide Vials (Mazdutide, 10 mg each)**:
  * 8 weeks ≈ 3 vials
  * 12 weeks ≈ 5 vials
  * 16 weeks ≈ 7 vials
* **Insulin Syringes (U‑100, 1 mL or 3 mL capacity)**:
  * Per week: 1 syringe (once‑weekly dosing)
  * 8 weeks: 8 syringes
  * 12 weeks: 12 syringes
  * 16 weeks: 16 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for standard reconstitution.
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each week.

<SupplierLinks
  peptide={{ name: \"Mazdutide 10mg vial - Mazdutide dosage protocol\", link: \"https://purelabpeptides.com/product/mazdutide-10mg/\" }}
  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}
  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}
  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}
/>

## Protocol Overview
* **Goal:** Support chronic weight management and metabolic improvement through dual GLP‑1/glucagon receptor activation.[2][3]
* **Schedule:** Once‑weekly subcutaneous injections for 8–12 weeks minimum.
* **Dose Range:** 2.5–5 mg weekly with gradual titration; advanced protocols up to 10 mg.
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for standard dosing.

## Dosing Protocol
* **Start:** 2.5 mg once weekly for first 4 weeks to establish tolerability.
* **Increase:** Advance to 5 mg weekly at week 5; maintain for remainder of protocol.
* **Frequency:** Once per week (subcutaneous injection).
* **Cycle Length:** Minimum 8 weeks; clinical evidence supports 12–48 week protocols.
* **Timing:** Administer on the same day each week; rotate injection sites.

## Storage Instructions
* **Lyophilized:** Store at −20 °C (−4 °F) or below; protect from moisture.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within 28 days.[7][9]
* **Important:** Do not freeze reconstituted solution; avoid freeze–thaw cycles.

## Important Notes
* Use a new sterile insulin syringe for each weekly injection.
* Rotate injection sites weekly (abdomen, thighs, upper arms) to minimize local irritation.[8][10]
* For doses requiring >3 mL volume, split into two separate injections at different sites.
* Document dose, injection site, and any side effects to track response.

## How This Works
Mazdutide functions as a dual agonist at both GLP‑1 and glucagon receptors, combining the appetite‑suppressing and glucose‑lowering effects of GLP‑1 with the energy‑expenditure benefits of glucagon activation.[2][6] This dual mechanism has shown robust weight loss efficacy in clinical trials. Phase 2 studies showed 6.7–11.3% body weight reduction at 3–6 mg weekly over 24 weeks.[2]

## Potential Benefits & Side Effects
### Potential Benefits
* Significant body weight reduction (6–14% over 24–48 weeks).[2][3]
* Meaningful HbA1c improvement (~1.7%) in type 2 diabetes.[4]
* Improved lipid profiles and glucose control.

### Common Side Effects
* Gastrointestinal effects (nausea, vomiting, diarrhea) are common but typically mild and diminish with use.[5]
* Injection‑site reactions; rotate sites to minimize.

## Lifestyle Factors
* Maintain a balanced, nutrient‑dense diet with adequate protein.
* Combine regular resistance training with aerobic exercise.
* Prioritize consistent sleep (7–9 hours nightly) and stress management.
* Stay well‑hydrated and monitor electrolyte intake.

## Injection Technique
1. Clean the vial stopper and injection site with alcohol swabs.
2. Use aseptic technique; use sterile needles.
3. Pinch a skinfold and insert the needle at 45–90° into subcutaneous tissue.
4. Inject slowly and steadily over 5–10 seconds.
5. Withdraw needle and apply gentle pressure; do not rub.
6. Rotate injection sites systematically.

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice. Consult qualified healthcare professionals before considering any peptide protocol.
"""
            break
            
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
        
    print(f"Successfully updated Mazdutide 10mg in {json_path}")

if __name__ == "__main__":
    update_mazdutide_10mg()
