import json
import os

def update_ss31_50mg():
    file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    with open(file_path, 'r') as f:
        products = json.load(f)
    
    # New protocol markdown
    protocol_md = """# SS-31 (50 mg Vial) Dosage Protocol

SS-31 50mg research peptide vial with dosage and benefit information

## Quickstart Highlights
SS‑31 (elamipretide) is a mitochondria‑targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane[1], stabilizing electron transport chain complexes and reducing reactive oxygen species production while enhancing ATP synthesis[2]. This peptide has demonstrated protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy, and received FDA accelerated approval in 2025 as the first treatment for Barth syndrome[3]. This educational protocol presents a once‑daily subcutaneous approach using the cost‑effective 50 mg vial format with practical reconstitution for insulin‑syringe measurements.

- **Reconstitute**: Add 3.0 mL bacteriostatic water → ~16.67 mg/mL concentration for convenient dosing.
- **Typical daily range**: 5–10 mg once daily (gradual titration); advanced protocols may reach 15–20 mg/day under supervision.
- **Easy measuring**: At 16.67 mg/mL, 1 unit = 0.01 mL ≈ 167 mcg on a U‑100 insulin syringe.
- **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); use within 4 weeks.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3.0 mL = ~16.67 mg/mL)
| Week | Daily Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 5 mg (5000 mcg) | 30 units (0.30 mL) |
| Weeks 3–8 | 10 mg (10,000 mcg) | 60 units (0.60 mL) |

**Frequency:** Inject once daily subcutaneously at a consistent time. This 50 mg vial reconstituted with 3.0 mL keeps standard doses within a single insulin syringe for convenience and accuracy.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.
3. Gently swirl/roll until fully dissolved (clear solution).
4. Label with reconstitution date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 4 weeks.

### Advanced / Aggressive Approach (3.0 mL = ~16.67 mg/mL)
| Week | Daily Dose | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 5 mg (5000 mcg) | 30 units (0.30 mL) |
| Weeks 3–4 | 10 mg (10,000 mcg) | 60 units (0.60 mL) |
| Weeks 5–8 | 15 mg (15,000 mcg) | 90 units (0.90 mL) |
| Optional Weeks 9–12 | 20 mg (20,000 mcg) | Split: 2 × 60 units (0.60 mL each) |

**Note:** Advanced dosing (15–20 mg/day) is based on short‑term clinical trial protocols[4][5] for severe mitochondrial conditions and should only be pursued under medical supervision. Doses above 15 mg (or where volume exceeds 1.0 mL) require splitting into two separate subcutaneous injections at different sites. Clinical trials have not extensively evaluated SS‑31 beyond 12 weeks; extended use requires careful monitoring.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–12 week daily protocol with gradual titration using 50 mg vials.*

- **Peptide Vials (SS‑31, 50 mg each)**:
    - 8 weeks (Standard: 5–10 mg/day) ≈ 10 vials
    - 12 weeks (Standard maintenance at 10 mg/day) ≈ 16 vials
    - 12 weeks (Advanced: escalating to 15–20 mg/day) ≈ 21 vials
- **Insulin Syringes (U‑100, 1 mL capacity)**:
    - Per week (standard dosing): 7 syringes (1/day)
    - 8 weeks: 56 syringes
    - 12 weeks: 84 syringes
    - Advanced protocols with split injections (20 mg dose) require 2 syringes per day.
- **Bacteriostatic Water (30 mL bottles)**: Use 3.0 mL per vial for reconstitution.
    - 8 weeks (10 vials): 30 mL → 1 × 30 mL bottle
    - 12 weeks (16 vials): 48 mL → 2 × 30 mL bottles
    - 12 weeks (21 vials, advanced): 63 mL → 3 × 30 mL bottles
- **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    - Per week: 14 swabs (2/day)
    - 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
    - 12 weeks: 168 swabs → recommend 2 × 100‑count boxes

<SupplierLinks
  peptide={{ name: "SS 31 50mg vial - SS 31 dosage protocol", link: "https://purelabpeptides.com/product/ss-31-50mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once‑daily subcutaneous regimen.*

- **Goal:** Support mitochondrial function, enhance ATP production, and reduce oxidative stress in tissues with high metabolic demand[1][2].
- **Schedule:** Daily subcutaneous injections for 8–12 weeks (clinical trials typically 4–12 weeks).
- **Dose Range:** 5–10 mg daily (standard); 15–20 mg daily (advanced, under supervision).
- **Reconstitution:** 3.0 mL per 50 mg vial (~16.67 mg/mL) for convenient single‑syringe administration.
- **Storage:** Lyophilized frozen at −20 °C (−4 °F); reconstituted refrigerated at 2–8 °C (35.6–46.4 °F); use within 4 weeks.

## Dosing Protocol
*Suggested daily titration approach based on clinical trial protocols[4][5].*

- **Start:** 5 mg daily for Weeks 1–2 to assess individual tolerance.
- **Standard Target:** 10 mg daily by Week 3 (most common clinical trial dose).
- **Advanced Target:** 15–20 mg daily for Weeks 5+ (only for severe conditions under medical oversight).
- **Frequency:** Once per day (subcutaneous injection); maintain consistent timing.
- **Cycle Length:** 8–12 weeks; limited data exists beyond 12 weeks.
- **Timing:** Any consistent time; rotate injection sites to prevent tissue irritation.

## Storage Instructions
*Proper storage preserves peptide stability and potency.*

- **Lyophilized:** Store at −20 °C (−4 °F) in original sealed vial; keep dry and protected from light. Stable for months when frozen.
- **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F) immediately after mixing; use within 4 weeks for optimal stability.
- **Avoid freeze–thaw:** Do not refreeze reconstituted solution; prepare aliquots if needed to minimize temperature fluctuations.
- *Allow refrigerated vials to reach room temperature before opening to reduce condensation inside the vial.*

## Important Notes
*Practical considerations for consistency, safety, and tolerability.*

- Use new sterile insulin syringes for each injection; dispose in a sharps container immediately after use.
- Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[14].
- Inject slowly over several seconds; wait briefly before withdrawing the needle to prevent leakage.
- Mild injection‑site reactions (redness, itching, transient discomfort) are the most common side effects reported in clinical trials[4][6]; these typically resolve within hours.
- Document daily dose, injection site, and any adverse reactions to maintain consistency and identify patterns.
- For doses requiring volume > 1.0 mL (e.g., 20 mg dose), split into two separate subcutaneous injections at different sites.

## How This Works
SS‑31 (elamipretide) is a cell‑permeable tetrapeptide with a unique mechanism of action targeting mitochondrial dysfunction[1]. The peptide selectively accumulates in the inner mitochondrial membrane where it binds to cardiolipin, a specialized phospholipid essential for organizing electron transport chain supercomplexes and maintaining cristae structure[2][7]. By stabilizing cardiolipin‑protein interactions, SS‑31 optimizes electron transport efficiency, reduces pathological reactive oxygen species generation, and enhances ATP synthesis in metabolically active tissues[8].

Preclinical research demonstrated that SS‑31 protects against mitochondrial dysfunction across multiple disease models including heart failure, ischemia‑reperfusion injury, neurodegeneration, chronic kidney disease, and age‑related muscle atrophy[9]. In human clinical trials, SS‑31 showed favorable safety and tolerability profiles with no dose‑limiting toxicities[4][5]. While Phase II trials in heart failure and primary mitochondrial myopathy did not meet primary efficacy endpoints, the TAZPOWER trial in Barth syndrome demonstrated significant improvements in muscle strength and six‑minute walk distance, leading to FDA accelerated approval in 2025[3][10].

## Potential Benefits & Side Effects
*Observations from preclinical models and human clinical trials.*

### Potential Benefits
- Stabilizes mitochondrial membranes and optimizes electron transport chain function[1][2].
- Enhances ATP production and reduces pathological reactive oxygen species in metabolically active tissues[8].
- Demonstrated functional improvements in Barth syndrome patients (increased muscle strength, improved exercise capacity)[3][10].
- Shows protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy[9].
- Does not significantly alter blood pressure, heart rate, or standard laboratory parameters in clinical trials[4].

### Common Side Effects
- **Injection‑site reactions (most common):** Mild‑to‑moderate redness, itching, or transient discomfort at injection site; typically resolves within hours[4][6].
- Approximately 80% of patients in clinical trials experienced mild injection‑site reactions[6].
- No dose‑limiting toxicities or serious adverse events directly attributed to SS‑31 in published trials[4][5].
- Long‑term safety data beyond 12 weeks remains limited; extended use requires monitoring.

## Lifestyle Factors
*Complementary strategies to support mitochondrial health and optimize outcomes.*

- **Nutrition:** Emphasize mitochondrial cofactors including B‑vitamins, CoQ10, magnesium, and alpha‑lipoic acid; maintain adequate protein intake to support muscle maintenance.
- **Exercise:** Combine resistance training with aerobic activity to stimulate mitochondrial biogenesis and enhance oxidative capacity; tailor intensity to individual tolerance.
- **Sleep:** Prioritize 7–9 hours of quality sleep to support cellular repair processes and optimize mitochondrial turnover through autophagy.
- **Stress Management:** Chronic stress increases oxidative burden; incorporate stress‑reduction practices such as meditation, breathwork, or yoga.
- **Avoid Mitotoxins:** Minimize exposure to substances that impair mitochondrial function, including excessive alcohol, certain medications (when possible), and environmental toxins.

## Injection Technique
*General subcutaneous injection guidance from clinical best‑practice resources[11][12].*

1. **Site Preparation:** Clean the vial stopper and injection site with alcohol swabs; allow to air‑dry completely (30–60 seconds) before proceeding[13].
2. **Drawing the Dose:** Use a new sterile insulin syringe for each injection; draw the prescribed volume from the refrigerated vial; remove any visible air bubbles by gently tapping the syringe.
3. **Injection Angle:** Pinch a fold of skin (approximately 1–2 inches); insert the needle at 45–90° depending on subcutaneous tissue thickness (90° for most adults; 45° if very lean)[11][12].
4. **Administration:** Do not aspirate for subcutaneous injections[11]; inject slowly and steadily over 3–5 seconds; wait 5–10 seconds before withdrawing the needle to minimize leakage.
5. **Site Rotation:** Rotate systematically between injection sites (abdomen at least 2 inches from navel, outer thighs, upper arms, upper buttocks) to prevent lipohypertrophy and local irritation[14].
6. **Post‑Injection:** Apply gentle pressure with a clean alcohol swab or cotton ball for a few seconds; do not massage the site vigorously. A small bandage may be applied if needed.
7. **Disposal:** Immediately place used syringes in a designated sharps container; never recap needles or dispose of them in regular trash.

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/ss-31-50mg/?wpam_id=14) for high‑purity SS‑31 (50 mg vials).

### Why Pure Lab Peptides?
- High‑purity, third‑party‑tested peptides with batch‑specific Certificates of Analysis (COAs).
- Consistent manufacturing processes aligned with quality standards and documented handling procedures.
- Reliable fulfillment and cold‑chain logistics to maintain peptide integrity during shipping.
- Transparent product information and responsive customer support for research applications.

<Button href="https://purelabpeptides.com/product/ss-31-50mg/?wpam_id=14" variant="primary">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. SS‑31 is currently FDA‑approved only for Barth syndrome under the brand name Forzinity; use for other conditions remains investigational. Always consult with qualified healthcare professionals before beginning any peptide protocol. This information is provided for research and educational purposes only.

## References

1. International Journal of Molecular Sciences (MDPI)  
**— Elamipretide: comprehensive review of structure, mechanism of action, and therapeutic potential**  
[View Source](https://www.mdpi.com/1422-0067/23/15/8500)

2. British Journal of Pharmacology (PMC)  
**— Cardiolipin‑binding mechanism and mitochondrial membrane stabilization by SS‑31**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/)

3. U.S. Food & Drug Administration (FDA)  
**— FDA grants accelerated approval to elamipretide (Forzinity) as first treatment for Barth syndrome (2025)**  
[View Source](https://www.fda.gov/news-events/press-announcements/fda-grants-accelerated-approval-elamipretide-first-treatment-barth-syndrome)

4. Journal of the American College of Cardiology (JACC)  
**— PROGRESS‑HF trial: safety and tolerability of elamipretide in heart failure patients**  
[View Source](https://www.jacc.org/doi/10.1016/j.jacc.2017.02.049)

5. Neurology (AAN Journals)  
**— MMPOWER‑2 trial: elamipretide in primary mitochondrial myopathy**  
[View Source](https://n.neurology.org/content/91/13/e1212)

6. Genetics in Medicine (Nature)  
**— TAZPOWER trial: efficacy and safety of elamipretide in Barth syndrome**  
[View Source](https://www.nature.com/articles/s41436-021-01185-1)

7. Biochimica et Biophysica Acta (BBA) – Bioenergetics  
**— Cardiolipin remodeling and cristae structure: role in mitochondrial function**  
[View Source](https://www.sciencedirect.com/science/article/pii/S000527281630132X)

8. Journal of Cardiovascular Pharmacology (PMC)  
**— SS‑31 reduces oxidative stress and improves mitochondrial bioenergetics**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4162464/)

9. Alzheimer’s Drug Discovery Foundation  
**— Cognitive Vitality Report: SS‑31 (elamipretide) preclinical and clinical overview**  
[View Source](https://www.alzdiscovery.org/cognitive-vitality/ratings/ss-31)

10. Orphanet Journal of Rare Diseases (PMC)  
**— Barth syndrome: clinical presentation, diagnosis, and emerging therapies**  
[View Source](https://ojrd.biomedcentral.com/articles/10.1186/s13023-022-02353-3)

11. Centers for Disease Control and Prevention (CDC)  
**— Vaccine administration: subcutaneous injection technique (angle, site selection, no aspiration)**  
[View Source](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html)

12. Johns Hopkins Arthritis Center  
**— Patient guide: how to give a subcutaneous injection (step‑by‑step instructions)**  
[View Source](https://www.hopkinsarthritis.org/patient-corner/how-to-give-a-subcutaneous-injection/)

13. NCBI Bookshelf (StatPearls)  
**— Best practices for injection: aseptic technique, preparation, and administration**  
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK470431/)

14. Pharmacologic Considerations of Subcutaneous Drug Administration (PMC)  
**— Site rotation, absorption kinetics, and prevention of lipohypertrophy**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/)

15. Pure Lab Peptides  
**— SS‑31 (50 mg) product page with quality documentation and batch COAs**  
[View Source](https://purelabpeptides.com/product/ss-31-50mg/)
"""

    ss31_50mg_data = {
        "id": 81,
        "name": "SS-31",
        "slug": "ss-31-50mg",
        "category": "Mitochondria-Targeted Peptide",
        "dosage": "50 mg vial",
        "price": None,
        "status": "active",
        "description": "SS-31 (elamipretide) is a mitochondria-targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain complexes and reducing ROS production while enhancing ATP synthesis. Received FDA accelerated approval in 2025 for Barth syndrome.",
        "image_url": None,
        "vial_size": "50 mg",
        "bac_water_amount": "3.0 mL",
        "concentration": "16.67 mg/mL",
        "typical_dose_range": "5–10 mg once daily (standard); 15–20 mg (advanced)",
        "syringe_units_note": "At 16.67 mg/mL, 1 unit = 0.01 mL ≈ 167 mcg on a U-100 insulin syringe.",
        "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C; use within 4 weeks.",
        "administration_route": "Subcutaneous injection, once daily.",
        "dosing_phases": json.dumps([
            {"phase": "Standard: Weeks 1–2", "dose": "5 mg", "volume": "30 units (0.30 mL)", "frequency": "Once daily"},
            {"phase": "Standard: Weeks 3–8", "dose": "10 mg", "volume": "60 units (0.60 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 1–2", "dose": "5 mg", "volume": "30 units (0.30 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 3–4", "dose": "10 mg", "volume": "60 units (0.60 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 5–8", "dose": "15 mg", "volume": "90 units (0.90 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 9–12", "dose": "20 mg", "volume": "Split: 2 × 60 units (0.60 mL each)", "frequency": "Split into 2 injections"}
        ]),
        "concentration_math": "50 mg vial ÷ 3.0 mL BAC water = 16.67 mg/mL. 1 unit ≈ 167 mcg. Doses above 15 mg require split injections or volume management.",
        "reconstitution_steps": json.dumps([
            "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.",
            "Gently swirl/roll until fully dissolved (clear solution).",
            "Label with reconstitution date and refrigerate at 2–8 °C; use within 4 weeks."
        ]),
        "supplies": json.dumps([
            "SS-31 Vials (50 mg each): 8 weeks (Standard: 5–10 mg/day) ≈ 10 vials",
            "Insulin Syringes (U-100, 1 mL): 7 to 14 per week",
            "Bacteriostatic Water (30 mL bottles): 3.0 mL per vial reconstituted",
            "Alcohol Swabs: 2 per day minimum (stopper + site)"
        ]),
        "protocol_goal": "Support mitochondrial function, enhance ATP production, and reduce oxidative stress.",
        "protocol_schedule": "Daily subcutaneous injections for 8–12 weeks.",
        "protocol_dose_range": "5–10 mg daily (standard); 15–20 mg daily (advanced).",
        "protocol_start_dose": "5 mg daily for Weeks 1–2.",
        "protocol_target_dose": "10 mg daily by Week 3.",
        "storage_lyophilized": "Store at −20 °C (−4 °F); keep dry and protected from light.",
        "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 4 weeks. Do not refreeze.",
        "important_notes": json.dumps([
            "Doses requiring > 1.0 mL (e.g., 20 mg) should be split into two separate injections.",
            "Mild injection-site reactions (redness, itching) occur in ~80% of patients.",
            "Rotate injection sites systematically to prevent lipohypertrophy.",
            "FDA accelerated approval in 2025 for Barth syndrome."
        ]),
        "mechanism": "SS-31 (elamipretide) selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain supercomplexes and optimizing bioenergetics.",
        "benefits": "Stabilizes mitochondrial membranes, enhances ATP production, reduces ROS, and improves muscle strength.",
        "side_effects": "Common: Mild injection-site reactions (redness, itching, transient discomfort). No serious adverse events reported.",
        "lifestyle_factors": "Support with mitochondrial cofactors (CoQ10, ALA), resistance exercise, quality sleep, and stress management.",
        "injection_technique": "Clean site/stopper; draw dose; pinch skin; insert at 45–90°; inject slowly over 3–5s; rotate sites; dispose in sharps container.",
        "references": json.dumps([
            {"title": "Int. J. Mol. Sci. — Elamipretide Review", "link": "https://www.mdpi.com/1422-0067/23/15/8500"},
            {"title": "Br. J. Pharmacol. — Cardiolipin-binding by SS-31", "link": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/"},
            {"title": "FDA — Accelerated approval for Barth syndrome (2025)", "link": "https://www.fda.gov/"},
            {"title": "TAZPOWER trial — Efficacy in Barth syndrome", "link": "https://www.nature.com/articles/s41436-021-01185-1"},
            {"title": "Pure Lab Peptides — SS-31 (50 mg) Product Page", "link": "https://purelabpeptides.com/product/ss-31-50mg/"}
        ]),
        "protocol": protocol_md
    }
    
    updated = False
    for i, product in enumerate(products):
        if product['slug'] == 'ss-31-50mg':
            products[i] = ss31_50mg_data
            updated = True
            break
    
    if updated:
        with open(file_path, 'w') as f:
            json.dump(products, f, indent=2)
        print("Successfully updated SS-31 50mg in products.json")
    else:
        print("SS-31 50mg not found in products.json")

if __name__ == "__main__":
    update_ss31_50mg()
