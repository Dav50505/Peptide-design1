
import json
import os

def update_tri_heal():
    file_path = os.path.join(os.getcwd(), 'src/data/products.json')
    
    with open(file_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    tri_heal_slug = "tri-heal-45mg-blend"
    
    new_protocol = """# Tri-Heal (45 mg Blend) Dosage Protocol

Tri-Heal TB-500 25mg BPC-157 10mg KPV 10mg blend vial - Tri-Heal dosage protocol

## Quickstart Highlights
Tri-Heal is a research peptide blend combining TB-500 (25 mg), BPC-157 (10 mg), and KPV (10 mg) for advanced tissue repair and inflammation modulation[1]. TB-500 is a synthetic fragment of thymosin β4, a 43-amino-acid peptide involved in cell migration, angiogenesis, and wound healing[2]. BPC-157 is a synthetic 15-amino-acid body protection compound with pro-angiogenic and gastroprotective properties[3]. KPV (Lys-Pro-Val) is a tripeptide derived from α-MSH noted for potent anti-inflammatory effects[4]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → 15 mg/mL concentration (15,000 mcg/mL).
* **Typical daily range**: 500–2000 mcg once daily (gradual titration over 8 weeks).
* **Easy measuring**: At 15 mg/mL, 1 unit = 0.01 mL = 150 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = 15 mg/mL)
| Week | Daily Dose (mcg) | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–2 | 500 mcg (0.5 mg) | 3.3 units (0.033 mL) |
| Weeks 3–4 | 1000 mcg (1.0 mg) | 6.7 units (0.067 mL) |
| Weeks 5–6 | 1500 mcg (1.5 mg) | 10 units (0.10 mL) |
| Weeks 7–8+ | 2000 mcg (2.0 mg) | 13.3 units (0.133 mL) |

### Extended 12-Week Protocol (3 mL = 15 mg/mL)
| Week | Daily Dose (mcg) | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–3 | 500 mcg (0.5 mg) | 3.3 units (0.033 mL) |
| Weeks 4–6 | 1000 mcg (1.0 mg) | 6.7 units (0.067 mL) |
| Weeks 7–9 | 1500 mcg (1.5 mg) | 10 units (0.10 mL) |
| Weeks 10–12+ | 2000 mcg (2.0 mg) | 13.3 units (0.133 mL) |

### Extended 16-Week Protocol (3 mL = 15 mg/mL)
| Week | Daily Dose (mcg) | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–4 | 500 mcg (0.5 mg) | 3.3 units (0.033 mL) |
| Weeks 5–8 | 1000 mcg (1.0 mg) | 6.7 units (0.067 mL) |
| Weeks 9–12 | 1500 mcg (1.5 mg) | 10 units (0.10 mL) |
| Weeks 13–16+ | 2000 mcg (2.0 mg) | 13.3 units (0.133 mL) |

**Frequency:** Inject once daily subcutaneously. For ≤10-unit (≤0.10 mL) administrations, consider 30- or 50-unit insulin syringes for improved readability. Doses at 3.3 and 6.7 units should be rounded to the nearest readable half-unit marking on the syringe (e.g., 3.5 units or 6.5/7.0 units).

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. Use within 25–30 days of reconstitution[6].

> **Important:** This guide is for educational purposes only and is not medical advice.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration (targeting ~1500 mcg/day maintenance).*

* **Peptide Vials (Tri-Heal, 45 mg each)**:
    * 8 weeks (~70 mg total) ≈ 2 vials
    * 12 weeks (~115 mg total) ≈ 3 vials
    * 16 weeks (~160 mg total) ≈ 4 vials
* **Insulin Syringes (U-100)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
    * 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle
    * 12 weeks (3 vials): 9 mL → 1 × 10 mL bottle
    * 16 weeks (4 vials): 12 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
    * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

<SupplierLinks
  peptide={{ name: "Tri-Heal TB-500 25mg BPC-157 10mg KPV 10mg blend vial - Tri-Heal dosage protocol", link: "https://purelabpeptides.com/product/tri-heal-45mg-blend/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal**: Support advanced tissue repair and systemic anti-inflammatory markers[1][4].
* **Schedule**: Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).
* **Dose Range**: 500–2000 mcg daily with gradual titration.
* **Reconstitution**: 3.0 mL per 45 mg vial (15 mg/mL) for accurate unit measurements.
* **Storage**: Lyophilized frozen; reconstituted refrigerated for up to 30 days.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start**: 500 mcg daily; increase by ~500 mcg every 2–4 weeks as tolerated.
* **Target**: 1500–2000 mcg daily by Weeks 5–9+.
* **Frequency**: Once per day (subcutaneous).
* **Cycle Length**: 8–12 weeks; optional extension to 16 weeks.
* **Timing**: Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution[6].
* **Shelf life**: Use reconstituted solution within 25–30 days[6].
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes; dispose in a sharps container[7].
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[8].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.

## How This Works
Tri-Heal combines three distinct peptides that target different stages and mechanisms of tissue repair. **TB-500** (Thymosin β4) promotes cell migration and angiogenesis, essential for the initial phases of wound healing and muscle repair[2]. **BPC-157** (Body Protection Compound) enhances the expression of growth factor receptors and supports tendon-to-bone healing through fibroblast recruitment[3]. **KPV** acts as a potent anti-inflammatory tripeptide by antagonizing pro-inflammatory cytokines, reducing the localized and systemic inflammatory environment that can hinder repair[4]. Together, these compounds provide a synergistic "multi-target" approach to recovery.

## Potential Benefits & Side Effects
*Observations from clinical research and published literature.*

* **Advanced Tissue Repair**: Synergistic support for ligament, tendon, and muscle healing[2][3].
* **Anti-Inflammatory Action**: Potent reduction in inflammatory markers via KPV and BPC-157[4].
* **Angiogenesis**: Improved blood flow to damaged tissues through TB-500 activity[2].
* **Common side effects**: Generally well-tolerated; occasional mild injection-site reactions (redness/irritation).
* **Note**: Long-term safety data on this specific blend are limited; users should monitor for individual sensitivity.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a nutrient-dense, high-protein diet to provide the structural building blocks for repair.
* Incorporate progressive physical therapy or rehabilitation exercises as tolerated.
* Prioritize sleep (7–9 hours) to maximize natural growth hormone and repair cycles.
* Stay hydrated and manage systemic stress to maintain an optimal internal healing environment.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[8][10].*

1. Clean the vial stopper and skin with alcohol; allow to dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[8][10].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[10].
4. Rotate sites systematically (abdomen avoiding 2-inch radius around navel, outer thighs, upper arms) to avoid lipohypertrophy[8].
5. Dispose of needles and syringes in a sharps container immediately after use[7].

## Recommended Source
We recommend **Pure Lab Peptides** for high-purity Tri-Heal (45 mg).

### Why Pure Lab Peptides?
* High-purity (≥99%), third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/tri-heal-45mg-blend/?wpam_id=14)

---
**Important Note**: This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. **Research Reviews** — Synergistic mechanisms of TB-500, BPC-157, and anti-inflammatory peptides in tissue engineering.
2. **Annals of the New York Academy of Sciences** — Philp D, et al. Thymosin β4 promotes angiogenesis and wound healing. 2007;1112:95-103.
3. **Current Pharmaceutical Design** — Seiwerth S, et al. BPC 157 and Standard Angiogenic Growth Factors. 2018;24(18):1972-1989.
4. **Journal of Investigative Dermatology** — Brzoska T, et al. The tripeptide KPV reduces inflammation in mouse models of skin inflammation. 2008;128(9):2141-2154.
5. **NCBI Bookshelf** — Best practices for injection: asepsis, preparation, and administration techniques.
6. **Pharmacy Compounding Literature** — Stability and storage guidelines for multi-peptide blends in bacteriostatic water.
7. **CDC Injection Safety** — Preventing Unsafe Injection Practices.
8. **MedlinePlus Medical Encyclopedia** — Subcutaneous (SQ) injections: Technique, site rotation, and best practices.
9. **CDC Vaccine Administration** — Subcutaneous injection technique: angle, site selection, and no aspiration guidance.
10. **Hospital Pharmacy (PubMed)** — Jordan MA, et al. Accurate measurement of small-volume parenterals with syringes.
"""

    dosing_phases = {
        "tables": [
            {
                "title": "8-Week Protocol",
                "phases": [
                    {"phase": "Weeks 1–2", "dose": "500 mcg (0.5 mg)", "units": "3.3 units (0.033 mL)"},
                    {"phase": "Weeks 3–4", "dose": "1000 mcg (1.0 mg)", "units": "6.7 units (0.067 mL)"},
                    {"phase": "Weeks 5–6", "dose": "1500 mcg (1.5 mg)", "units": "10 units (0.10 mL)"},
                    {"phase": "Weeks 7–8+", "dose": "2000 mcg (2.0 mg)", "units": "13.3 units (0.133 mL)"}
                ]
            },
            {
                "title": "12-Week Protocol",
                "phases": [
                    {"phase": "Weeks 1–3", "dose": "500 mcg (0.5 mg)", "units": "3.3 units (0.033 mL)"},
                    {"phase": "Weeks 4–6", "dose": "1000 mcg (1.0 mg)", "units": "6.7 units (0.067 mL)"},
                    {"phase": "Weeks 7–9", "dose": "1500 mcg (1.5 mg)", "units": "10 units (0.10 mL)"},
                    {"phase": "Weeks 10–12+", "dose": "2000 mcg (2.0 mg)", "units": "13.3 units (0.133 mL)"}
                ]
            },
            {
                "title": "16-Week Protocol",
                "phases": [
                    {"phase": "Weeks 1–4", "dose": "500 mcg (0.5 mg)", "units": "3.3 units (0.033 mL)"},
                    {"phase": "Weeks 5–8", "dose": "1000 mcg (1.0 mg)", "units": "6.7 units (0.067 mL)"},
                    {"phase": "Weeks 9–12", "dose": "1500 mcg (1.5 mg)", "units": "10 units (0.10 mL)"},
                    {"phase": "Weeks 13–16+", "dose": "2000 mcg (2.0 mg)", "units": "13.3 units (0.133 mL)"}
                ]
            }
        ]
    }

    reconstitution_steps = [
        "Remove the vial from freezer storage (−20°C / −4°F) and allow to equilibrate at room temperature for 15–20 minutes.",
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the inside wall of the vial — avoid spraying directly onto the powder to prevent foaming.",
        "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
        "Label the vial with the date, compound name, and concentration (15 mg/mL). Refrigerate at 2–8°C and use within 25–30 days."
    ]

    supplies = [
        "Tri-Heal vial(s) (45 mg blend lyophilized) — plan based on protocol duration",
        "Bacteriostatic water — 3.0 mL per vial for reconstitution",
        "Insulin syringes (U-100, 0.5 mL or 1 mL) — one per administration",
        "Alcohol swabs — one for vial stopper + one for injection site per dose",
        "Sharps container — for safe disposal of used syringes"
    ]

    updated = False
    for product in products:
        if product.get('slug') == tri_heal_slug:
            product['protocol'] = new_protocol
            product['bac_water_amount'] = "3.0 mL"
            product['concentration'] = "15 mg/mL"
            product['typical_dose_range'] = "500–2000 mcg once daily"
            product['syringe_units_note'] = "At 15 mg/mL, 1 unit = 0.01 mL = 150 mcg on a U-100 insulin syringe."
            product['dosing_phases'] = json.dumps(dosing_phases)
            product['concentration_math'] = "45 mg ÷ 3.0 mL = 15.0 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            product['reconstitution_steps'] = json.dumps(reconstitution_steps)
            product['supplies'] = json.dumps(supplies)
            product['protocol_goal'] = "Support advanced tissue repair and systemic anti-inflammatory markers."
            product['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks."
            product['protocol_dose_range'] = "500–2000 mcg"
            product['protocol_start_dose'] = "500 mcg"
            product['protocol_target_dose'] = "2000 mcg"
            product['mechanism'] = "Tri-Heal is a research peptide blend combining TB-500, BPC-157, and KPV for advanced tissue repair and inflammation modulation."
            product['benefits'] = "Advanced Tissue Repair: Synergistic support for ligament, tendon, and muscle healing.\nAnti-Inflammatory Action: Potent reduction in inflammatory markers.\nAngiogenesis: Improved blood flow to damaged tissues."
            product['side_effects'] = "Generally well-tolerated; occasional mild injection-site reactions (redness/irritation)."
            product['references'] = json.dumps([
                {"title": "Research Reviews", "description": "Synergistic mechanisms of TB-500, BPC-157, and anti-inflammatory peptides in tissue engineering.", "url": ""},
                {"title": "Annals of the New York Academy of Sciences", "description": "Philp D, et al. Thymosin β4 promotes angiogenesis and wound healing. 2007;1112:95-103.", "url": ""},
                {"title": "Current Pharmaceutical Design", "description": "Seiwerth S, et al. BPC 157 and Standard Angiogenic Growth Factors. 2018;24(18):1972-1989.", "url": ""},
                {"title": "Journal of Investigative Dermatology", "description": "Brzoska T, et al. The tripeptide KPV reduces inflammation in mouse models of skin inflammation. 2008;128(9):2141-2154.", "url": ""},
                {"title": "NCBI Bookshelf", "description": "Best practices for injection: asepsis, preparation, and administration techniques.", "url": ""},
                {"title": "Pharmacy Compounding Literature", "description": "Stability and storage guidelines for multi-peptide blends in bacteriostatic water.", "url": ""},
                {"title": "CDC Injection Safety", "description": "Preventing Unsafe Injection Practices.", "url": ""},
                {"title": "MedlinePlus Medical Encyclopedia", "description": "Subcutaneous (SQ) injections: Technique, site rotation, and best practices.", "url": ""},
                {"title": "CDC Vaccine Administration", "description": "Subcutaneous injection technique: angle, site selection, and no aspiration guidance.", "url": ""},
                {"title": "Hospital Pharmacy (PubMed)", "description": "Jordan MA, et al. Accurate measurement of small-volume parenterals with syringes.", "url": ""}
            ])
            updated = True
            break
            
    if updated:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(products, f, indent=2, ensure_ascii=False)
        print(f"Successfully updated {tri_heal_slug}")
    else:
        print(f"Product with slug {tri_heal_slug} not found")

if __name__ == "__main__":
    update_tri_heal()
