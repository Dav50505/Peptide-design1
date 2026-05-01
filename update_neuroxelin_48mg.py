import json
import os

def add_neuroxelin_48mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find next ID
    max_id = max(p.get('id', 0) for p in data)
    next_id = max_id + 1
    
    slug = 'neuroxelin-48mg'
    
    # Check if exists
    if any(p.get('slug') == slug for p in data):
        print(f"Product {slug} already exists. Updating instead.")
        product = next(p for p in data if p.get('slug') == slug)
    else:
        product = {'id': next_id, 'slug': slug}
        data.append(product)

    product['name'] = "Neuroxelin"
    product['category'] = "Blend"
    product['dosage'] = "48 mg vial"
    product['price'] = None
    product['status'] = "active"
    product['vial_size'] = "48 mg"
    product['bac_water_amount'] = "3.0 mL"
    product['concentration'] = "16 mg/mL"
    product['typical_dose_range'] = "250–1000 mcg once daily"
    product['syringe_units_note'] = "At 16 mg/mL, 1 unit = 0.01 mL = 160 mcg on a U-100 insulin syringe."
    product['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
    product['administration_route'] = "Subcutaneous injection, once daily."
    
    product['description'] = "Neuroxelin dosage protocols are designed to support neuroprotection and cognitive recovery following brain injury or stroke. As a synthetic neuroprotective peptide, Neuroxelin may help reduce excitotoxic damage, modulate neuroinflammation, and support neural repair processes. Research suggests that Neuroxelin-class peptides can promote improved neurological outcomes and cognitive function when administered consistently over several weeks. This educational protocol outlines a once-daily subcutaneous approach optimized for sustained neuroprotective coverage."

    dosing_phases = {
        "tables": [
            {
                "title": "Standard / Gradual Approach (3 mL = 16 mg/mL)",
                "phases": [
                    {"phase": "Weeks 1–4", "dose": "500 mcg", "units": "3 units (0.03 mL)"},
                    {"phase": "Weeks 5–8", "dose": "750 mcg", "units": "4.7 units (0.047 mL)"}
                ]
            },
            {
                "title": "Alternative Dosing Tiers",
                "phases": [
                    {"phase": "Conservative", "dose": "250 mcg", "units": "1.6 units (0.016 mL)"},
                    {"phase": "Typical", "dose": "500 mcg", "units": "3.1 units (0.031 mL)"},
                    {"phase": "Aggressive", "dose": "1000 mcg", "units": "6.3 units (0.063 mL)"}
                ]
            }
        ]
    }
    product['dosing_phases'] = json.dumps(dosing_phases)
    
    product['concentration_math'] = "48 mg ÷ 3.0 mL = 16 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    product['reconstitution_steps'] = json.dumps([
        "Allow lyophilized vial to reach room temperature before opening.",
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label with concentration (16 mg/mL) and date; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ])
    
    product['supplies'] = json.dumps([
        "Peptide Vials (Neuroxelin, 48 mg each): 1 vial supports 8–12 weeks at 500 mcg/day.",
        "Insulin Syringes (U-100, 30- or 50-unit recommended): 1 per daily injection.",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day.",
        "Sharps container — for safe disposal of used syringes"
    ])
    
    product['protocol_goal'] = "Support neuroprotection, reduce neuroinflammation, and enhance cognitive recovery following brain injury or stroke[1][2]."
    product['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend if desired)."
    product['protocol_dose_range'] = "250–1000 mcg once daily (standard dose: 500 mcg)."
    product['protocol_start_dose'] = "500 mcg daily for Weeks 1–4; assess tolerance."
    product['protocol_target_dose'] = "750–1000 mcg daily from Week 5 if well-tolerated and more aggressive support is desired."
    
    product['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; stable for months to years[5]."
    product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 4 weeks of reconstitution; avoid freeze–thaw cycles[6]."
    
    product['important_notes'] = json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to prevent tissue irritation or lipohypertrophy.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose, time, and injection site to maintain consistency.",
        "For doses ≤6 units, use 30- or 50-unit insulin syringes for improved measurement accuracy."
    ])
    
    product['mechanism'] = "Neuroxelin is designed to intervene in the cascade of brain injury through multiple mechanisms. It may dampen excitotoxic neuron death by disrupting NMDA receptor signaling pathways, similar to nerinetide (NA-1), which interferes with PSD-95 protein interactions[1]. Additionally, Neuroxelin-class peptides can reduce neuroinflammation by downregulating microglial activation and cytokine release, as demonstrated in studies of apoE-mimetic peptides like CN-105[2]. The peptide may also provide neurotrophic support by promoting synaptic repair and neurogenesis, supporting neuronal survival and vascular repair following acute brain injuries[3][7]."
    
    product['benefits'] = json.dumps([
        "Research suggests improved neurological outcomes and functional recovery following stroke or brain injury[3][8].",
        "Studies of peptide supplementation show significant improvements in cognitive test scores (MoCA) and information processing speed over 90–360 days[4].",
        "Animal studies demonstrate reduced neuronal death, decreased microglial activation, and better behavioral outcomes[2]."
    ])
    
    product['side_effects'] = json.dumps([
        "Related peptides show low toxicity profiles with no significant difference in adverse events versus placebo in Phase III trials[8][9].",
        "Possible mild injection-site reactions (redness, irritation) may occur with subcutaneous administration; rotate sites to minimize."
    ])
    
    product['lifestyle_factors'] = "Combine with structured physical rehabilitation and cognitive exercises for enhanced outcomes. Prioritize quality sleep (7–9 hours) to support neural repair and memory consolidation. Maintain a nutrient-rich diet with adequate omega-3 fatty acids, antioxidants, and protein. Engage in regular aerobic exercise as tolerated to promote cerebral blood flow. Manage stress through mindfulness or relaxation techniques to support recovery."
    
    product['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry completely. Pinch a skinfold; insert the needle at 45° into subcutaneous tissue[10][11]. Do not aspirate for subcutaneous injections; inject slowly and steadily over ~5 seconds[10]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation[12]. Use room-temperature solution and allow alcohol to dry before injecting to minimize discomfort. Wait 2 seconds after injection before withdrawing the needle; apply gentle pressure with gauze if needed."
    
    product['references'] = json.dumps([
        {"title": "The Lancet", "description": "Efficacy and safety of nerinetide for acute ischaemic stroke (ESCAPE-NA1): Phase 3 RCT of PSD-95 inhibitor peptide", "url": "https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(20)30258-9/fulltext"},
        {"title": "Scientific Reports (Nature)", "description": "Neuroprotective pentapeptide CN-105 reduces sterile inflammation and improves outcomes in TBI murine model", "url": "https://www.nature.com/articles/s41598-020-64205-5"},
        {"title": "Drugs (Springer/PubMed)", "description": "Efficacy and safety of sovateltide in acute cerebral ischaemic stroke: Phase III clinical trial", "url": "https://pubmed.ncbi.nlm.nih.gov/37603147/"},
        {"title": "Nutrients (PMC)", "description": "Neuropsychological performance after extended N-Pep-12 supplementation in ischemic stroke (12-month study)", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8955110/"},
        {"title": "GenScript", "description": "Peptide storage and handling guidelines: stability, reconstitution, and freeze-thaw considerations", "url": "https://www.genscript.com/peptide-storage-and-handling.html"},
        {"title": "NIBSC (UK MHRA)", "description": "Peptide handling, dissolution, and storage guidelines from standards agency", "url": "https://www.nibsc.org/"},
        {"title": "Biochimica et Biophysica Acta (ScienceDirect)", "description": "Advances in clinical studies of peptide drugs in stroke disease: mechanisms and progress", "url": "https://www.sciencedirect.com/"},
        {"title": "Stroke (AHA Journals)", "description": "Factors influencing nerinetide effect on infarct volume in stroke patients", "url": "https://www.ahajournals.org/journal/str"},
        {"title": "PubMed", "description": "Phase 1 randomized, double-blind, placebo-controlled study of CN-105 safety and pharmacokinetics", "url": "https://pubmed.ncbi.nlm.nih.gov/27845347/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous injection technique (angle, site, no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "CDC", "description": "Vaccine administration during vaccination: subcutaneous injection guidance", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "Advances in Therapy (PMC)", "description": "Subcutaneous injection of drugs: factors influencing pain sensation at injection site", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/"},
        {"title": "Translational Psychiatry (Nature)", "description": "Davunetide effects on memory in prodromal Alzheimer’s disease", "url": "https://www.nature.com/articles/tp2012117"},
        {"title": "Schizophrenia Research (ScienceDirect)", "description": "Effect of the neuroprotective peptide davunetide (AL-108) on cognition and safety", "url": "https://www.sciencedirect.com/"},
        {"title": "Pure Lab Peptides", "description": "Neuroxelin (48 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ])

    protocol = """# Neuroxelin (48 mg Vial) Dosage Protocol

Neuroxelin 48mg vial - Neuroxelin dosage protocol

## Quickstart Highlights
Neuroxelin dosage protocols are designed to support neuroprotection and cognitive recovery following brain injury or stroke. As a synthetic neuroprotective peptide, Neuroxelin may help reduce excitotoxic damage, modulate neuroinflammation, and support neural repair processes[1][2]. Research suggests that Neuroxelin-class peptides can promote improved neurological outcomes and cognitive function when administered consistently over several weeks[3][4]. This educational protocol outlines a once-daily subcutaneous approach optimized for sustained neuroprotective coverage.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → 16 mg/mL concentration.
* **Typical daily range**: 250–1000 mcg once daily (standard dose: 500 mcg).
* **Easy measuring**: At 16 mg/mL, 1 unit = 0.01 mL = 160 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*


### Standard / Gradual Approach (3 mL = 16 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–4 | 500 mcg | 3 units (0.03 mL) |
| Weeks 5–8 | 750 mcg | 4.7 units (0.047 mL) |

**Frequency:** Inject once daily subcutaneously, preferably in the morning. For ≤10-unit (≤0.10 mL) administrations, consider 30- or 50-unit insulin syringes for improved readability.

### Alternative Dosing Tiers
| Tier | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Conservative | 250 mcg | 1.6 units (0.016 mL) |
| Typical | 500 mcg | 3.1 units (0.031 mL) |
| Aggressive | 1000 mcg | 6.3 units (0.063 mL) |

### Reconstitution Steps
1. Allow lyophilized vial to reach room temperature before opening.
2. Draw 3.0 mL bacteriostatic water with a sterile syringe.
3. Inject slowly down the vial wall; avoid foaming.
4. Gently swirl/roll until dissolved (do not shake).
5. Label with concentration (16 mg/mL) and date; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.


## Supplies Needed
*Plan based on an 8–12 week daily protocol at the typical 500 mcg dose.*

* **Peptide Vials (Neuroxelin, 48 mg each)**:
    * 8 weeks (500 mcg/day): 1 vial (28 mg used; ~58% of vial)
    * 12 weeks (500 mcg/day): 1 vial (42 mg used; ~88% of vial)
    * 8 weeks (1000 mcg/day): 2 vials (56 mg needed)
* **Insulin Syringes (U-100, 30- or 50-unit recommended)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
    * 1 vial reconstitution: 3 mL → 1 × 10 mL bottle
    * 2 vials reconstitution: 6 mL → 1 × 10 mL bottle
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100-count boxes

<SupplierLinks
  peptide={{ name: "Neuroxelin 48mg vial - Neuroxelin dosage protocol", link: "#" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "#" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "#" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "#" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen for neuroprotection and cognitive recovery.*

* **Goal**: Support neuroprotection, reduce neuroinflammation, and enhance cognitive recovery following brain injury[1][2].
* **Schedule**: Daily subcutaneous injections for 8–12 weeks (extend if desired).
* **Dose Range**: 250–1000 mcg daily; typical dose is 500 mcg.
* **Reconstitution**: 3.0 mL per 48 mg vial (16 mg/mL) for practical unit measurements.
* **Storage**: Lyophilized frozen at −20 °C; reconstituted refrigerated at 2–8 °C; use within 4 weeks of reconstitution.

## Dosing Protocol
*Suggested daily dosing approach with optional titration.*

* **Start**: 500 mcg daily for Weeks 1–4; assess tolerance.
* **Adjust**: Increase to 750–1000 mcg daily from Week 5 if well-tolerated and more aggressive support is desired.
* **Frequency**: Once per day (subcutaneous), preferably morning.
* **Cycle Length**: 8–12 weeks; re-assess every 8 weeks for extension.
* **Timing**: Administer at the same time each morning; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide integrity and potency.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; stable for months to years[5].
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); use within 4 weeks; avoid freeze–thaw cycles[6].
* Allow vials to reach room temperature before opening to reduce condensation and moisture uptake[5].
* Consider aliquoting into sterile cryovials if not using full volume within 4 weeks.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to prevent tissue irritation or lipohypertrophy.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose, time, and injection site to maintain consistency.
* For doses ≤6 units, use 30- or 50-unit insulin syringes for improved measurement accuracy.

## How This Works
Neuroxelin is designed to intervene in the cascade of brain injury through multiple mechanisms. It may dampen excitotoxic neuron death by disrupting NMDA receptor signaling pathways, similar to nerinetide (NA-1), which interferes with PSD-95 protein interactions[1]. Additionally, Neuroxelin-class peptides can reduce neuroinflammation by downregulating microglial activation and cytokine release, as demonstrated in studies of apoE-mimetic peptides like CN-105[2]. The peptide may also provide neurotrophic support by promoting synaptic repair and neurogenesis, supporting neuronal survival and vascular repair following acute brain injuries[3][7].


## Potential Benefits & Side Effects
*Observations from preclinical and clinical literature on related neuropeptides.*

* **Neurological Recovery**: Research suggests improved neurological outcomes and functional recovery following stroke or brain injury[3][8].
* **Cognitive Enhancement**: Studies of peptide supplementation show significant improvements in cognitive test scores (MoCA) and information processing speed over 90–360 days[4].
* **Neuroprotection**: Animal studies demonstrate reduced neuronal death, decreased microglial activation, and better behavioral outcomes[2].
* **Safety Profile**: Related peptides show low toxicity profiles with no significant difference in adverse events versus placebo in Phase III trials[8][9].
* **Side Effects**: Possible mild injection-site reactions (redness, irritation) may occur with subcutaneous administration; rotate sites to minimize.

## Lifestyle Factors
*Complementary strategies to support cognitive recovery.*

* Combine with structured physical rehabilitation and cognitive exercises for enhanced outcomes.
* Prioritize quality sleep (7–9 hours) to support neural repair and memory consolidation.
* Maintain a nutrient-rich diet with adequate omega-3 fatty acids, antioxidants, and protein.
* Engage in regular aerobic exercise as tolerated to promote cerebral blood flow.
* Manage stress through mindfulness or relaxation techniques to support recovery.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[10].*

1. Clean the vial stopper and skin with alcohol; allow to dry completely.
2. Pinch a skinfold; insert the needle at 45° into subcutaneous tissue[10][11].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily over ~5 seconds[10].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation[12].
5. Use room-temperature solution and allow alcohol to dry before injecting to minimize discomfort.
6. Wait 2 seconds after injection before withdrawing the needle; apply gentle pressure with gauze if needed.

**Recommended Source**
We recommend Pure Lab Peptides for high-purity Neuroxelin (48 mg).

**Why Pure Lab Peptides?**
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.
[Shop at Pure Lab Peptides](https://purelabpeptides.com/)


**Important Note**
This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.


## References

1. **The Lancet** — Efficacy and safety of nerinetide for acute ischaemic stroke (ESCAPE-NA1): Phase 3 RCT of PSD-95 inhibitor peptide [View Source](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(20)30258-9/fulltext)
2. **Scientific Reports (Nature)** — Neuroprotective pentapeptide CN-105 reduces sterile inflammation and improves outcomes in TBI murine model [View Source](https://www.nature.com/articles/s41598-020-64205-5)
3. **Drugs (Springer/PubMed)** — Efficacy and safety of sovateltide in acute cerebral ischaemic stroke: Phase III clinical trial [View Source](https://pubmed.ncbi.nlm.nih.gov/37603147/)
4. **Nutrients (PMC)** — Neuropsychological performance after extended N-Pep-12 supplementation in ischemic stroke (12-month study) [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8955110/)
5. **GenScript** — Peptide storage and handling guidelines: stability, reconstitution, and freeze-thaw considerations [View Source](https://www.genscript.com/peptide-storage-and-handling.html)
6. **NIBSC (UK MHRA)** — Peptide handling, dissolution, and storage guidelines from standards agency [View Source](https://www.nibsc.org/)
7. **Biochimica et Biophysica Acta (ScienceDirect)** — Advances in clinical studies of peptide drugs in stroke disease: mechanisms and progress [View Source](https://www.sciencedirect.com/)
8. **Stroke (AHA Journals)** — Factors influencing nerinetide effect on infarct volume in stroke patients [View Source](https://www.ahajournals.org/journal/str)
9. **PubMed** — Phase 1 randomized, double-blind, placebo-controlled study of CN-105 safety and pharmacokinetics [View Source](https://pubmed.ncbi.nlm.nih.gov/27845347/)
10. **CDC** — Vaccine administration: subcutaneous injection technique (angle, site, no aspiration) [View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)
11. **CDC** — Vaccine administration during vaccination: subcutaneous injection guidance [View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)
12. **Advances in Therapy (PMC)** — Subcutaneous injection of drugs: factors influencing pain sensation at injection site [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/)
13. **Translational Psychiatry (Nature)** — Davunetide effects on memory in prodromal Alzheimer’s disease [View Source](https://www.nature.com/articles/tp2012117)
14. **Schizophrenia Research (ScienceDirect)** — Effect of the neuroprotective peptide davunetide (AL-108) on cognition and safety [View Source](https://www.sciencedirect.com/)
15. **Pure Lab Peptides** — Neuroxelin (48 mg) product page (quality and batch documentation) [View Source](https://purelabpeptides.com/)
"""
    product['protocol'] = protocol

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"Product {slug} added/updated successfully in products.json")

if __name__ == "__main__":
    add_neuroxelin_48mg()
