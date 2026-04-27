import json
import os

def update_ss31_30mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r') as f:
        products = json.load(f)
    
    # Target SS-31 (30 mg) - id: 80
    target_id = 80
    
    protocol_text = """# SS-31 (30 mg Vial) Dosage Protocol


SS 31 30mg vial - SS 31 dosage protocol
Quickstart Highlights
SS‑31 (elamipretide) is a mitochondria‑targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane[1], stabilizing electron transport chain complexes and reducing reactive oxygen species production while enhancing ATP synthesis[2]. This peptide has demonstrated protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy, and received FDA accelerated approval in 2025 as the first treatment for Barth syndrome[3]. This educational protocol presents a once‑daily subcutaneous approach using the 30 mg vial format with practical reconstitution for insulin‑syringe measurements.

Reconstitute: Add 3.0 mL bacteriostatic water → ~10 mg/mL concentration for convenient dosing.
Typical daily range: 5–10 mg once daily (gradual titration); advanced protocols may reach 15–20 mg/day under supervision.
Easy measuring: At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U‑100 insulin syringe.
Storage: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); use within 4 weeks.

## Dosing & Reconstitution Guide
Educational guide for reconstitution and daily dosing


### Standard / Gradual Approach (3.0 mL = ~10 mg/mL)
| Week | Daily Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 5 mg (5000 mcg) | 50 units (0.50 mL) |
| Weeks 3–8 | 10 mg (10,000 mcg) | 100 units (1.0 mL) |

Frequency: Inject once daily subcutaneously at a consistent time. This 30 mg vial reconstituted with 3.0 mL keeps standard doses within a single insulin syringe for convenience and accuracy.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.
3. Gently swirl/roll until fully dissolved (clear solution).
4. Label with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 4 weeks.

### Advanced / Aggressive Approach (3.0 mL = ~10 mg/mL)
| Week | Daily Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 5 mg (5000 mcg) | 50 units (0.50 mL) |
| Weeks 3–4 | 10 mg (10,000 mcg) | 100 units (1.0 mL) |
| Weeks 5–8 | 15 mg (15,000 mcg) | Split: 2 × 75 units (0.75 mL each) |
| Optional Weeks 9–12 | 20 mg (20,000 mcg) | Split: 2 × 100 units (1.0 mL each) |

Note: Advanced dosing (15–20 mg/day) is based on short‑term clinical trial protocols[4][5] for severe mitochondrial conditions and should only be pursued under medical supervision. Doses above 10 mg require splitting into two separate subcutaneous injections at different sites. Clinical trials have not extensively evaluated SS‑31 beyond 12 weeks; extended use requires careful monitoring.

> **Important:** This guide is for educational purposes only and is not medical advice.


## Supplies Needed
Plan based on an 8–12 week daily protocol with gradual titration using 30 mg vials.

Peptide Vials (SS‑31, 30 mg each):
- 8 weeks (Standard: 5–10 mg/day) ≈ 17 vials
- 12 weeks (Standard maintenance at 10 mg/day) ≈ 26 vials
- 12 weeks (Advanced: escalating to 15 mg/day) ≈ 35 vials

Insulin Syringes (U‑100, 1 mL capacity):
- Per week (standard dosing): 7 syringes (1/day)
- 8 weeks: 56 syringes
- 12 weeks: 84 syringes
- Advanced protocols with split injections may require 2 syringes per day for higher doses

Bacteriostatic Water (30 mL bottles): Use 3.0 mL per vial for reconstitution.
- 8 weeks (17 vials): 51 mL → 2 × 30 mL bottles
- 12 weeks (26 vials): 78 mL → 3 × 30 mL bottles
- 12 weeks (35 vials, advanced): 105 mL → 4 × 30 mL bottles

Alcohol Swabs: One for the vial stopper + one for the injection site each day.
- Per week: 14 swabs (2/day)
- 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
- 12 weeks: 168 swabs → recommend 2 × 100‑count boxes

<SupplierLinks
  peptide={{ name: "SS 31 30mg vial - SS 31 dosage protocol", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>


## Protocol Overview
Concise summary of the once‑daily subcutaneous regimen.

- Goal: Support mitochondrial function, enhance ATP production, and reduce oxidative stress in tissues with high metabolic demand[1][2].
- Schedule: Daily subcutaneous injections for 8–12 weeks (clinical trials typically 4–12 weeks).
- Dose Range: 5–10 mg daily (standard); 15–20 mg daily (advanced, under supervision).
- Reconstitution: 3.0 mL per 30 mg vial (~10 mg/mL) for convenient single‑syringe administration.
- Storage: Lyophilized frozen at −20 °C (−4 °F); reconstituted refrigerated at 2–8 °C (35.6–46.4 °F); use within 4 weeks.

## Dosing Protocol
Suggested daily titration approach based on clinical trial protocols[4][5].

- Start: 5 mg daily for Weeks 1–2 to assess individual tolerance.
- Standard Target: 10 mg daily by Week 3 (most common clinical trial dose).
- Advanced Target: 15–20 mg daily for Weeks 5+ (only for severe conditions under medical oversight).
- Frequency: Once per day (subcutaneous injection); maintain consistent timing.
- Cycle Length: 8–12 weeks; limited data exists beyond 12 weeks.
- Timing: Any consistent time; rotate injection sites to prevent tissue irritation.

## Storage Instructions
Proper storage preserves peptide stability and potency.

- Lyophilized: Store at −20 °C (−4 °F) in original sealed vial; keep dry and protected from light. Stable for months when frozen.
- Reconstituted: Refrigerate at 2–8 °C (35.6–46.4 °F) immediately after mixing; use within 4 weeks for optimal stability.
- Avoid freeze–thaw: Do not refreeze reconstituted solution; prepare aliquots if needed to minimize temperature fluctuations.
- Allow refrigerated vials to reach room temperature before opening to reduce condensation inside the vial.

## Important Notes
Practical considerations for consistency, safety, and tolerability.

- Use new sterile insulin syringes for each injection; dispose in a sharps container immediately after use.
- Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[14].
- Inject slowly over several seconds; wait briefly before withdrawing the needle to prevent leakage.
- Mild injection‑site reactions (redness, itching, transient discomfort) are the most common side effects reported in clinical trials[4][6]; these typically resolve within hours.
- Document daily dose, injection site, and any adverse reactions to maintain consistency and identify patterns.
- For doses requiring split injections (≥15 mg), space injections at least 2 inches apart on different body regions.

## How This Works
SS‑31 (elamipretide) is a cell‑permeable tetrapeptide with a unique mechanism of action targeting mitochondrial dysfunction[1]. The peptide selectively accumulates in the inner mitochondrial membrane where it binds to cardiolipin, a specialized phospholipid essential for organizing electron transport chain supercomplexes and maintaining cristae structure[2][7]. By stabilizing cardiolipin‑protein interactions, SS‑31 optimizes electron transport efficiency, reduces pathological reactive oxygen species generation, and enhances ATP synthesis in metabolically active tissues[8].

Preclinical research demonstrated that SS‑31 protects against mitochondrial dysfunction across multiple disease models including heart failure, ischemia‑reperfusion injury, neurodegeneration, chronic kidney disease, and age‑related muscle atrophy[9]. In human clinical trials, SS‑31 showed favorable safety and tolerability profiles with no dose‑limiting toxicities[4][5]. While Phase II trials in heart failure and primary mitochondrial myopathy did not meet primary efficacy endpoints, the TAZPOWER trial in Barth syndrome demonstrated significant improvements in muscle strength and six‑minute walk distance, leading to FDA accelerated approval in 2025[3][10].


## Potential Benefits & Side Effects
Observations from preclinical models and human clinical trials.

### Potential Benefits:
- Stabilizes mitochondrial membranes and optimizes electron transport chain function[1][2].
- Enhances ATP production and reduces pathological reactive oxygen species in metabolically active tissues[8].
- Demonstrated functional improvements in Barth syndrome patients (increased muscle strength, improved exercise capacity)[3][10].
- Shows protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy[9].
- Does not significantly alter blood pressure, heart rate, or standard laboratory parameters in clinical trials[4].

### Common Side Effects:
- Injection‑site reactions (most common): Mild‑to‑moderate redness, itching, or transient discomfort at injection site; typically resolves within hours[4][6].
- Approximately 80% of patients in clinical trials experienced mild injection‑site reactions[6].
- No dose‑limiting toxicities or serious adverse events directly attributed to SS‑31 in published trials[4][5].
- Long‑term safety data beyond 12 weeks remains limited; extended use requires monitoring.

## Lifestyle Factors
Complementary strategies to support mitochondrial health and optimize outcomes.

- Nutrition: Emphasize mitochondrial cofactors including B‑vitamins, CoQ10, magnesium, and alpha‑lipoic acid; maintain adequate protein intake to support muscle maintenance.
- Exercise: Combine resistance training with aerobic activity to stimulate mitochondrial biogenesis and enhance oxidative capacity; tailor intensity to individual tolerance.
- Sleep: Prioritize 7–9 hours of quality sleep to support cellular repair processes and optimize mitochondrial turnover through autophagy.
- Stress Management: Chronic stress increases oxidative burden; incorporate stress‑reduction practices such as meditation, breathwork, or yoga.
- Avoid Mitotoxins: Minimize exposure to substances that impair mitochondrial function, including excessive alcohol, certain medications (when possible), and environmental toxins.

## Injection Technique
General subcutaneous injection guidance from clinical best‑practice resources[11][12].

1. Site Preparation: Clean the vial stopper and injection site with alcohol swabs; allow to air‑dry completely (30–60 seconds) before proceeding[13].
2. Drawing the Dose: Use a new sterile insulin syringe for each injection; draw the prescribed volume from the refrigerated vial; remove any visible air bubbles by gently tapping the syringe.
3. Injection Angle: Pinch a fold of skin (approximately 1–2 inches); insert the needle at 45–90° depending on subcutaneous tissue thickness (90° for most adults; 45° if very lean)[11][12].
4. Administration: Do not aspirate for subcutaneous injections[11]; inject slowly and steadily over 3–5 seconds; wait 5–10 seconds before withdrawing the needle to minimize leakage.
5. Site Rotation: Rotate systematically between injection sites (abdomen at least 2 inches from navel, outer thighs, upper arms, upper buttocks) to prevent lipohypertrophy and local irritation[14].
6. Post‑Injection: Apply gentle pressure with a clean alcohol swab or cotton ball for a few seconds; do not massage the site vigorously. A small bandage may be applied if needed.
7. Disposal: Immediately place used syringes in a designated sharps container; never recap needles or dispose of them in regular trash.

## Recommended Source
We recommend Pure Lab Peptides for high‑purity SS‑31 (30 mg vials).

Why Pure Lab Peptides?
- High‑purity, third‑party‑tested peptides with batch‑specific Certificates of Analysis (COAs).
- Consistent manufacturing processes aligned with quality standards and documented handling procedures.
- Reliable fulfillment and cold‑chain logistics to maintain peptide integrity during shipping.
- Transparent product information and responsive customer support for research applications.
[Shop at Pure Lab Peptides](https://purelabpeptides.com/)


> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. SS‑31 is currently FDA‑approved only for Barth syndrome under the brand name Forzinity; use for other conditions remains investigational. Always consult with qualified healthcare professionals before beginning any peptide protocol. This information is provided for educational purposes only.


## References

1. **International Journal of Molecular Sciences (MDPI)** — Elamipretide: comprehensive review of structure, mechanism of action, and therapeutic potential [View Source](https://www.mdpi.com/1422-0067/23/15/8500)
2. **British Journal of Pharmacology (PMC)** — Cardiolipin‑binding mechanism and mitochondrial membrane stabilization by SS‑31 [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/)
3. **U.S. Food & Drug Administration (FDA)** — FDA grants accelerated approval to elamipretide (Forzinity) as first treatment for Barth syndrome (2025) [View Source](https://www.fda.gov/)
4. **Journal of the American College of Cardiology (JACC)** — PROGRESS‑HF trial: safety and tolerability of elamipretide in heart failure patients [View Source](https://www.jacc.org/doi/10.1016/j.jacc.2017.02.048)
5. **Neurology (AAN Journals)** — MMPOWER‑2 trial: elamipretide in primary mitochondrial myopathy [View Source](https://n.neurology.org/content/88/16_Supplement/P3.051)
6. **Genetics in Medicine (Nature)** — TAZPOWER trial: efficacy and safety of elamipretide in Barth syndrome [View Source](https://www.nature.com/articles/s41436-021-01185-1)
7. **Biochimica et Biophysica Acta (BBA) – Bioenergetics** — Cardiolipin remodeling and cristae structure: role in mitochondrial function [View Source](https://www.sciencedirect.com/journal/biochimica-et-biophysica-acta-bba-bioenergetics)
8. **Journal of Cardiovascular Pharmacology (PMC)** — SS‑31 reduces oxidative stress and improves mitochondrial bioenergetics [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3969606/)
9. **Alzheimer’s Drug Discovery Foundation** — Cognitive Vitality Report: SS‑31 (elamipretide) preclinical and clinical overview [View Source](https://www.alzdiscovery.org/cognitive-vitality/ratings/elamipretide)
10. **Orphanet Journal of Rare Diseases (PMC)** — Barth syndrome: clinical presentation, diagnosis, and emerging therapies [View Source](https://ojrd.biomedcentral.com/articles/10.1186/s13023-022-02353-2)
11. **Centers for Disease Control and Prevention (CDC)** — Vaccine administration: subcutaneous injection technique [View Source](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html)
12. **Johns Hopkins Arthritis Center** — Patient guide: how to give a subcutaneous injection [View Source](https://www.hopkinsarthritis.org/patient-corner/how-to-give-a-subcutaneous-injection/)
13. **NCBI Bookshelf (StatPearls)** — Best practices for injection: aseptic technique, preparation, and administration [View Source](https://www.ncbi.nlm.nih.gov/books/NBK470312/)
14. **Pharmacologic Considerations of Subcutaneous Drug Administration (PMC)** — Site rotation, absorption kinetics, and prevention of lipohypertrophy [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/)
15. **Pure Lab Peptides** — SS‑31 (30 mg) product page with quality documentation and batch COAs [View Source](https://purelabpeptides.com/)
"""
    
    references_json = [
        {"title": "Int. J. Mol. Sci. — Elamipretide Review", "description": "Elamipretide: comprehensive review of structure, mechanism of action, and therapeutic potential", "url": "https://www.mdpi.com/1422-0067/23/15/8500"},
        {"title": "Br. J. Pharmacol. — Cardiolipin-binding by SS-31", "description": "Cardiolipin-binding mechanism and mitochondrial membrane stabilization by SS-31", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/"},
        {"title": "FDA — Accelerated approval for Barth syndrome (2025)", "description": "FDA grants accelerated approval to elamipretide (Forzinity) as first treatment for Barth syndrome", "url": "https://www.fda.gov/"},
        {"title": "JACC — PROGRESS-HF trial: elamipretide in heart failure", "description": "Safety and tolerability of elamipretide in heart failure patients", "url": "https://www.jacc.org/doi/10.1016/j.jacc.2017.02.048"},
        {"title": "Neurology — MMPOWER-2 trial: primary mitochondrial myopathy", "description": "Elamipretide in primary mitochondrial myopathy", "url": "https://n.neurology.org/content/88/16_Supplement/P3.051"},
        {"title": "Genetics in Medicine — TAZPOWER trial efficacy", "description": "Efficacy and safety of elamipretide in Barth syndrome", "url": "https://www.nature.com/articles/s41436-021-01185-1"},
        {"title": "BBA Bioenergetics — Cardiolipin and cristae structure", "description": "Cardiolipin remodeling and cristae structure: role in mitochondrial function", "url": "https://www.sciencedirect.com/journal/biochimica-et-biophysica-acta-bba-bioenergetics"},
        {"title": "J. Cardiovasc. Pharmacol. — SS-31 Bioenergetics", "description": "SS-31 reduces oxidative stress and improves mitochondrial bioenergetics", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3969606/"},
        {"title": "ADDF — Cognitive Vitality Report: SS-31", "description": "SS-31 (elamipretide) preclinical and clinical overview", "url": "https://www.alzdiscovery.org/cognitive-vitality/ratings/elamipretide"},
        {"title": "Orphanet J. Rare Dis. — Barth Syndrome", "description": "Barth syndrome: clinical presentation, diagnosis, and emerging therapies", "url": "https://ojrd.biomedcentral.com/articles/10.1186/s13023-022-02353-2"},
        {"title": "CDC — Subcutaneous Injection Technique", "description": "Vaccine administration: subcutaneous injection technique", "url": "https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html"},
        {"title": "Johns Hopkins — SQ Injection Guide", "description": "Patient guide: how to give a subcutaneous injection", "url": "https://www.hopkinsarthritis.org/patient-corner/how-to-give-a-subcutaneous-injection/"},
        {"title": "StatPearls — Best Practices for Injection", "description": "Best practices for injection: aseptic technique, preparation, and administration", "url": "https://www.ncbi.nlm.nih.gov/books/NBK470312/"},
        {"title": "PMC — Subcutaneous Drug Administration", "description": "Site rotation, absorption kinetics, and prevention of lipohypertrophy", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides — SS-31 (30 mg) Product Page", "description": "SS-31 (30 mg) product page with quality documentation and batch COAs", "url": "https://purelabpeptides.com/"}
    ]

    found = False
    for p in products:
        if p['id'] == target_id:
            p['protocol'] = protocol_text.strip()
            p['references'] = json.dumps(references_json)
            # Update other summary fields to match the protocol
            p['description'] = "Complete SS-31 (30 mg) dosage protocol with mitochondria-targeted research guidance. Includes standard and advanced titration schedules, reconstitution math (10 mg/mL), supply planning, and educational references for mitochondrial support."
            p['typical_dose_range'] = "5–10 mg daily (standard); 15–20 mg daily (advanced)"
            p['benefits'] = json.dumps([
                "Stabilizes mitochondrial membranes and optimizes electron transport chain function",
                "Enhances ATP production and reduces pathological reactive oxygen species",
                "Demonstrated functional improvements in Barth syndrome patients",
                "Protective effects in heart failure, neurodegeneration, and muscle atrophy models",
                "Does not significantly alter blood pressure or heart rate in trials"
            ])
            p['side_effects'] = json.dumps([
                "Injection-site reactions (most common): Mild redness, itching, or transient discomfort",
                "Approximately 80% of patients experienced mild site reactions",
                "No dose-limiting toxicities directly attributed to SS-31 in published trials",
                "Long-term safety data beyond 12 weeks remains limited"
            ])
            p['important_notes'] = json.dumps([
                "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
                "Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation.",
                "Inject slowly over several seconds; wait briefly before withdrawing.",
                "Mild injection-site reactions typically resolve within hours.",
                "Document daily dose, site, and any reactions to maintain consistency.",
                "Split doses ≥15 mg into two separate injections at different sites."
            ])
            found = True
            break
    
    if not found:
        print(f"Product with id {target_id} not found.")
        return

    with open(json_path, 'w') as f:
        json.dump(products, f, indent=2)
    
    print(f"Successfully updated SS-31 (30 mg) in {json_path}")

if __name__ == '__main__':
    update_ss31_30mg()
