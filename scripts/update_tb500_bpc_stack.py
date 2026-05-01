import json
import os

def update_tb500_bpc_stack():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find the product
    product = next((p for p in data if p.get('slug') == 'tb-500-5mg-bpc-157-5mg-stack'), None)
    
    if not product:
        print("Product tb-500-5mg-bpc-157-5mg-stack not found.")
        return

    # Update fields
    product['description'] = "TB-500 (Thymosin β4) is a 43-amino-acid peptide that promotes tissue repair and regeneration through enhanced angiogenesis and cellular migration[1][2]. BPC-157 (Body Protection Compound-157) is a 15-amino-acid gastric peptide studied for accelerating musculoskeletal healing by upregulating growth factor signaling[3][4]. Stacking these peptides is a common research approach for synergistic tissue repair support."
    product['vial_size'] = "5 mg TB-500 + 5 mg BPC-157 (2 vials)"
    product['bac_water_amount'] = "2.0 mL per vial"
    product['concentration'] = "2.5 mg/mL (each vial)"
    product['typical_dose_range'] = "TB-500: 1.25-2.5mg/week; BPC-157: 250-500mcg/day"
    product['syringe_units_note'] = "At 2.5 mg/mL, 1 unit = 0.01 mL = 25 mcg on a U-100 insulin syringe."
    product['administration_route'] = "Subcutaneous injection. TB-500: 1-2x weekly; BPC-157: Daily."
    
    dosing_phases = {
        "tables": [
            {
                "title": "TB-500 (5 mg) Twice-Weekly Protocol (2.0 mL = 2.5 mg/mL)",
                "phases": [
                    {"phase": "Weeks 1–4 (Loading)", "dose": "1,250 mcg (1.25 mg)", "units": "50 units (0.50 mL)", "frequency": "Twice Weekly"},
                    {"phase": "Weeks 5–12 (Maintenance)", "dose": "1,250 mcg (1.25 mg)", "units": "50 units (0.50 mL)", "frequency": "Once Weekly"}
                ]
            },
            {
                "title": "BPC-157 (5 mg) Once-Daily Titration (2.0 mL = 2.5 mg/mL)",
                "phases": [
                    {"phase": "Week 1 (Initial)", "dose": "250 mcg (0.25 mg)", "units": "10 units (0.10 mL)", "frequency": "Daily"},
                    {"phase": "Weeks 2–12+ (Standard)", "dose": "500 mcg (0.50 mg)", "units": "20 units (0.20 mL)", "frequency": "Daily"}
                ]
            }
        ]
    }
    product['dosing_phases'] = json.dumps(dosing_phases)
    
    product['concentration_math'] = "5 mg ÷ 2.0 mL = 2.5 mg/mL. To find units: (Dose in mcg ÷ 25) = Units on a U-100 syringe."
    
    product['reconstitution_steps'] = json.dumps([
        "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Use within 25–30 days of reconstitution."
    ])
    
    product['supplies'] = json.dumps([
        "TB-500 (5 mg) vials: 12-week cycle ≈ 4 vials",
        "BPC-157 (5 mg) vials: 12-week cycle ≈ 8-12 vials",
        "Insulin Syringes (U-100): Per week: 7-9 syringes; 12 weeks: ~100 syringes",
        "Bacteriostatic Water (10 mL bottles): 12-week cycle ≈ 4 bottles",
        "Alcohol Swabs: 2 per injection (vial + site); 12 weeks ≈ 200 swabs",
        "Sharps container — for safe disposal of used syringes"
    ])
    
    product['protocol_goal'] = "Synergistic tissue repair, wound healing, and musculoskeletal recovery."
    product['protocol_schedule'] = "BPC-157 daily; TB-500 twice weekly then once weekly."
    product['protocol_dose_range'] = "TB-500: 1.25mg; BPC-157: 250-500mcg"
    product['protocol_start_dose'] = "TB-500: 1.25mg (2x/wk); BPC-157: 250mcg (daily)"
    product['protocol_target_dose'] = "TB-500: 1.25mg (1x/wk); BPC-157: 500mcg (daily)"
    
    product['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure."
    product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F). Use within 25–30 days. Do not freeze reconstituted solution."
    
    product['important_notes'] = json.dumps([
        "Use a new sterile insulin syringe for each injection. Dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Peptides are for research purposes only; not for human consumption."
    ])
    
    product['mechanism'] = "TB-500 (Thymosin β4) promotes cell migration and angiogenesis by sequestering G-actin, essential for wound healing and tissue regeneration[2]. BPC-157 (Body Protection Compound) enhances the expression of growth factor receptors (like VEGFR2) and supports tendon-to-bone healing through fibroblast recruitment and collagen synthesis[3][4]. Together, they provide a multi-pathway approach to recovery."
    
    product['benefits'] = json.dumps([
        "Synergistic support for ligament, tendon, and muscle healing[3].",
        "Improved blood flow to damaged tissues through angiogenesis[2].",
        "Accelerated collagen deposition and granulation tissue formation[11].",
        "Gastroprotective and anti-inflammatory properties from BPC-157[6]."
    ])
    
    product['side_effects'] = json.dumps([
        "Generally well tolerated in research settings.",
        "Occasional mild injection-site reactions (redness, itching).",
        "Systemic side effects are rare; monitor for individual sensitivity."
    ])
    
    product['lifestyle_factors'] = "Prioritize high protein intake (1.6–2.2g/kg) to provide building blocks for repair. Follow appropriate rehabilitation protocols. Ensure 7-9 hours of sleep to optimize natural recovery cycles. Manage stress levels to maintain an optimal healing environment."
    
    product['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue. Inject slowly and steadily. Rotate sites systematically (abdomen avoiding 2-inch radius around navel, outer thighs, upper arms) to avoid lipohypertrophy. Dispose of used syringes in a sharps container."
    
    product['references'] = json.dumps([
        {"title": "Annals of the New York Academy of Sciences", "description": "Philp D, et al. Thymosin β4 promotes angiogenesis and wound healing. 2007;1112:95-103.", "url": "https://pubmed.ncbi.nlm.nih.gov/17442777/"},
        {"title": "Current Pharmaceutical Design", "description": "Seiwerth S, et al. BPC 157 and Standard Angiogenic Growth Factors. 2018;24(18):1972-1989.", "url": "https://pubmed.ncbi.nlm.nih.gov/29990514/"},
        {"title": "Journal of Orthopaedic Research", "description": "Chang CH, et al. BPC-157 promotes tendon-to-bone healing in a rat rotator cuff model. 2011;29(3):336-43.", "url": "https://pubmed.ncbi.nlm.nih.gov/21038485/"},
        {"title": "International Journal of Molecular Sciences", "description": "Lv et al. The role of thymosin beta-4 in tissue repair and regeneration. 2020;21(23):8891.", "url": "https://pubmed.ncbi.nlm.nih.gov/33255280/"}
    ])
    
    protocol_markdown = """# TB-500 (5 mg) + BPC-157 (5 mg) Stack Dosage Protocol

TB-500 5mg and BPC-157 5mg blend vial - TB-500 BPC-157 dosage protocol

## Quickstart Highlights
TB-500 (Thymosin β4) is a 43-amino-acid peptide that promotes tissue repair and regeneration through enhanced angiogenesis and cellular migration[1][2]. BPC-157 (Body Protection Compound-157) is a 15-amino-acid gastric peptide studied for accelerating musculoskeletal healing by upregulating growth factor signaling[3][4]. Stacking these peptides is a common research approach for synergistic tissue repair support.

* **TB-500 Reconstitution**: Add 2.0 mL bacteriostatic water → 2.5 mg/mL concentration.
* **BPC-157 Reconstitution**: Add 2.0 mL bacteriostatic water → 2.5 mg/mL concentration.
* **TB-500 Dosing**: 1,250 mcg (50 units) twice weekly (Weeks 1–4), then once weekly (Weeks 5–12).
* **BPC-157 Dosing**: 250–500 mcg (10–20 units) daily, titrated over 12 weeks.
* **Easy Measuring**: At 2.5 mg/mL, 1 unit = 0.01 mL = 25 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized frozen; reconstituted refrigerated at 2–8 °C; use within 25–30 days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and titration*

### TB-500 (5 mg) Twice-Weekly Protocol (2.0 mL = 2.5 mg/mL)
| Week | Dose per Injection (mcg) | Units (per injection) (mL) | Frequency |
| :--- | :--- | :--- | :--- |
| Weeks 1–4 (Loading) | 1,250 mcg (1.25 mg) | 50 units (0.50 mL) | Twice Weekly |
| Weeks 5–12 (Maintenance) | 1,250 mcg (1.25 mg) | 50 units (0.50 mL) | Once Weekly |

### BPC-157 (5 mg) Once-Daily Titration (2.0 mL = 2.5 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) | Frequency |
| :--- | :--- | :--- | :--- |
| Week 1 (Initial) | 250 mcg (0.25 mg) | 10 units (0.10 mL) | Daily |
| Weeks 2–12+ (Standard) | 500 mcg (0.50 mg) | 20 units (0.20 mL) | Daily |

**Note**: Doses should be rounding to the nearest readable half-unit marking on the syringe for accuracy.

### Reconstitution Steps
1. Draw **2.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. Use within 25–30 days of reconstitution.

> **Important**: This guide is for educational purposes only and is not medical advice. For research use only.

## Supplies Needed
*Plan based on a 12-week stack protocol.*

* **TB-500 (5 mg) vials**: 12-week cycle ≈ 4 vials
* **BPC-157 (5 mg) vials**: 12-week cycle ≈ 8-12 vials (depending on titration)
* **Insulin Syringes (U-100)**:
    * Per week: 7-9 syringes
    * 12 weeks: ~100 syringes
* **Bacteriostatic Water (10 mL bottles)**:
    * 12-week cycle ≈ 4 bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each dose.
    * 12 weeks: ~200 swabs (2 boxes of 100)
* **Sharps container** — for safe disposal of used syringes

<SupplierLinks
  peptide={{ name: "TB-500 5mg and BPC-157 5mg blend vial - TB-500 BPC-157 dosage protocol", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the synergistic recovery regimen.*

* **Goal**: Support advanced tissue repair and systemic anti-inflammatory markers[1][4].
* **Schedule**: Daily BPC-157; twice-weekly loading TB-500 followed by once-weekly maintenance.
* **Reconstitution**: 2.0 mL per 5 mg vial (2.5 mg/mL) for both peptides.
* **Storage**: Lyophilized frozen; reconstituted refrigerated for up to 30 days.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution.
* **Shelf life**: Use reconstituted solution within 25–30 days.
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.
* Peptides are for research purposes only; not for human consumption.

## How This Works
TB-500 (Thymosin β4) promotes cell migration and angiogenesis by sequestering G-actin, essential for wound healing and tissue regeneration[2]. BPC-157 (Body Protection Compound) enhances the expression of growth factor receptors (like VEGFR2) and supports tendon-to-bone healing through fibroblast recruitment and collagen synthesis[3][4]. Together, they provide a multi-pathway approach to recovery.

## Potential Benefits & Side Effects
*Observations from clinical research and published literature.*

* **Advanced Tissue Repair**: Synergistic support for ligament, tendon, and muscle healing[3].
* **Angiogenesis**: Improved blood flow to damaged tissues through TB-500 activity[2].
* **Anti-Inflammatory Action**: Potent reduction in inflammatory markers via BPC-157 activity.
* **Common side effects**: Generally well-tolerated; occasional mild injection-site reactions (redness/irritation).

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a nutrient-dense, high-protein diet (1.6–2.2g/kg) to provide structural building blocks.
* Incorporate progressive physical therapy or rehabilitation exercises as tolerated.
* Prioritize sleep (7–9 hours) to maximize natural growth hormone and repair cycles.
* Stay hydrated and manage systemic stress to maintain an optimal internal healing environment.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources.*

1. Clean the vial stopper and skin with alcohol; allow to dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.
3. Inject slowly and steadily; do not aspirate for subcutaneous injections.
4. Rotate sites systematically (abdomen avoiding 2-inch radius around navel, outer thighs, upper arms) to avoid lipohypertrophy.
5. Dispose of needles and syringes in a sharps container immediately after use.

## Recommended Source
We recommend **Pure Lab Peptides** for high-purity TB-500 and BPC-157.

### Why Pure Lab Peptides?
* High-purity (≥99%), third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

[Shop at Pure Lab Peptides](https://purelabpeptides.com/)

---
**Important Note**: This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. **Annals of the New York Academy of Sciences** — Philp D, et al. Thymosin β4 promotes angiogenesis and wound healing. 2007;1112:95-103.
2. **Current Pharmaceutical Design** — Seiwerth S, et al. BPC 157 and Standard Angiogenic Growth Factors. 2018;24(18):1972-1989.
3. **Journal of Orthopaedic Research** — Chang CH, et al. BPC-157 promotes tendon-to-bone healing in a rat rotator cuff model. 2011;29(3):336-43.
4. **International Journal of Molecular Sciences** — Lv et al. The role of thymosin beta-4 in tissue repair and regeneration. 2020;21(23):8891.
"""
    product['protocol'] = protocol_markdown

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("Product tb-500-5mg-bpc-157-5mg-stack updated successfully in products.json")

if __name__ == "__main__":
    update_tb500_bpc_stack()
