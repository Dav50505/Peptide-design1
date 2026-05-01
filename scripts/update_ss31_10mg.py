import json
import os

def update_ss31_10mg():
    file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(file_path, 'r') as f:
        products = json.load(f)
    
    # New protocol markdown
    protocol_md = """# SS-31 (10 mg Vial) Dosage Protocol

SS 31 10mg vial - SS 31 dosage protocol

## Quickstart Highlights
SS‑31 (elamipretide) is a mitochondria‑targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane[1], stabilizing electron transport chain complexes and reducing reactive oxygen species production while enhancing ATP synthesis[2]. This peptide has demonstrated protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy, and received FDA accelerated approval in 2025 as the first treatment for Barth syndrome[3]. This educational protocol presents a once‑daily subcutaneous approach using concentrated reconstitution for practical insulin‑syringe measurements.

- **Reconstitute**: Add 1.0 mL bacteriostatic water \u2192 10 mg/mL concentration for single‑syringe convenience.
- **Typical daily range**: 5\u201310 mg once daily (gradual titration); advanced protocols may reach 15\u201320 mg/day under supervision.
- **Easy measuring**: At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U\u2011100 insulin syringe.
- **Storage**: Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4 weeks.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (1 mL = 10 mg/mL)
| Week | Daily Dose (mg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1\u20132 | 5 mg (5000 mcg) | 50 units (0.50 mL) |
| Weeks 3\u20138 | 10 mg (10,000 mcg) | 100 units (1.0 mL) |

**Frequency:** Inject once daily subcutaneously at a consistent time. This concentrated dilution (1.0 mL per 10 mg vial) keeps standard doses within a single insulin syringe for convenience and accuracy.

### Reconstitution Steps
1. Draw 1.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.
3. Gently swirl/roll until fully dissolved (clear solution).
4. Label with reconstitution date and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light; use within 4 weeks.

### Advanced / Aggressive Approach (1 mL = 10 mg/mL)
| Week | Daily Dose (mg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1\u20132 | 5 mg (5000 mcg) | 50 units (0.50 mL) |
| Weeks 3\u20134 | 10 mg (10,000 mcg) | 100 units (1.0 mL) |
| Weeks 5\u20138 | 15 mg (15,000 mcg) | Split: 2 \u00d7 75 units (0.75 mL each) |
| Optional Weeks 9\u201312 | 20 mg (20,000 mcg) | Split: 2 \u00d7 100 units (1.0 mL each) |

**Note:** Advanced dosing (15\u201320 mg/day) is based on short\u2011term clinical trial protocols[4][5] for severe mitochondrial conditions and should only be pursued under medical supervision. Doses above 10 mg require splitting into two separate subcutaneous injections at different sites. Clinical trials have not extensively evaluated SS\u201131 beyond 12 weeks; extended use requires careful monitoring.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8\u201312 week daily protocol with gradual titration.*

* **Peptide Vials (SS\u201131, 10 mg each)**:
    * 8 weeks (Standard: 5\u201310 mg/day) \u2248 50 vials
    * 12 weeks (Standard maintenance at 10 mg/day) \u2248 77 vials
    * 12 weeks (Advanced: escalating to 15 mg/day) \u2248 105 vials
* **Insulin Syringes (U\u2011100, 1 mL capacity)**:
    * Per week (standard dosing): 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * Advanced protocols with split injections may require 2 syringes per day for higher doses
* **Bacteriostatic Water (30 mL bottles)**: Use 1.0 mL per vial for reconstitution.
    * 8 weeks (50 vials): 50 mL \u2192 2 \u00d7 30 mL bottles
    * 12 weeks (77 vials): 77 mL \u2192 3 \u00d7 30 mL bottles
    * 12 weeks (105 vials, advanced): 105 mL \u2192 4 \u00d7 30 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs \u2192 recommend 2 \u00d7 100\u2011count boxes
    * 12 weeks: 168 swabs \u2192 recommend 2 \u00d7 100\u2011count boxes

<SupplierLinks
  peptide={{ name: "SS 31 10mg vial - SS 31 dosage protocol", link: "https://purelabpeptides.com/product/ss-31-10mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once\u2011daily subcutaneous regimen.*

* **Goal:** Support mitochondrial function, enhance ATP production, and reduce oxidative stress in tissues with high metabolic demand[1][2].
* **Schedule:** Daily subcutaneous injections for 8\u201312 weeks (clinical trials typically 4\u201312 weeks).
* **Dose Range:** 5\u201310 mg daily (standard); 15\u201320 mg daily (advanced, under supervision).
* **Reconstitution:** 1.0 mL per 10 mg vial (10 mg/mL) for convenient single\u2011syringe administration.
* **Storage:** Lyophilized frozen at \u221220 \u00b0C (\u22124 \u00b0F); reconstituted refrigerated at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4 weeks.

## Dosing Protocol
*Suggested daily titration approach based on clinical trial protocols[4][5].*

* **Start:** 5 mg daily for Weeks 1\u20132 to assess individual tolerance.
* **Standard Target:** 10 mg daily by Week 3 (most common clinical trial dose).
* **Advanced Target:** 15\u201320 mg daily for Weeks 5+ (only for severe conditions under medical oversight).
* **Frequency:** Once per day (subcutaneous injection); maintain consistent timing.
* **Cycle Length:** 8\u201312 weeks; limited data exists beyond 12 weeks.
* **Timing:** Any consistent time; rotate injection sites to prevent tissue irritation.

## Storage Instructions
*Proper storage preserves peptide stability and potency.*

* **Lyophilized:** Store at \u221220 \u00b0C (\u22124 \u00b0F) in original sealed vial; keep dry and protected from light. Stable for months when frozen.
* **Reconstituted:** Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F) immediately after mixing; use within 4 weeks for optimal stability.
* **Avoid freeze\u2013thaw:** Do not refreeze reconstituted solution; prepare aliquots if needed to minimize temperature fluctuations.
* *Allow refrigerated vials to reach room temperature before opening to reduce condensation inside the vial.*

## Important Notes
*Practical considerations for consistency, safety, and tolerability.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container immediately after use.
* Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[14].
* Inject slowly over several seconds; wait briefly before withdrawing the needle to prevent leakage.
* Mild injection\u2011site reactions (redness, itching, transient discomfort) are the most common side effects reported in clinical trials[4][6]; these typically resolve within hours.
* Document daily dose, injection site, and any adverse reactions to maintain consistency and identify patterns.
* For doses requiring split injections (\u226515 mg), space injections at least 2 inches apart on different body regions.

## How This Works
SS\u201131 (elamipretide) is a cell\u2011permeable tetrapeptide with a unique mechanism of action targeting mitochondrial dysfunction[1]. The peptide selectively accumulates in the inner mitochondrial membrane where it binds to cardiolipin, a specialized phospholipid essential for organizing electron transport chain supercomplexes and maintaining cristae structure[2][7]. By stabilizing cardiolipin\u2011protein interactions, SS\u201131 optimizes electron transport efficiency, reduces pathological reactive oxygen species generation, and enhances ATP synthesis in metabolically active tissues[8].

Preclinical research demonstrated that SS\u201131 protects against mitochondrial dysfunction across multiple disease models including heart failure, ischemia\u2011reperfusion injury, neurodegeneration, chronic kidney disease, and age\u2011related muscle atrophy[9]. In human clinical trials, SS\u201131 showed favorable safety and tolerability profiles with no dose\u2011limiting toxicities[4][5]. While Phase II trials in heart failure and primary mitochondrial myopathy did not meet primary efficacy endpoints, the TAZPOWER trial in Barth syndrome demonstrated significant improvements in muscle strength and six\u2011minute walk distance, leading to FDA accelerated approval in 2025[3][10].

## Potential Benefits & Side Effects
*Observations from preclinical models and human clinical trials.*

### Potential Benefits
* Stabilizes mitochondrial membranes and optimizes electron transport chain function[1][2].
* Enhances ATP production and reduces pathological reactive oxygen species in metabolically active tissues[8].
* Demonstrated functional improvements in Barth syndrome patients (increased muscle strength, improved exercise capacity)[3][10].
* Shows protective effects in preclinical models of heart failure, neurodegenerative disease, and age\u2011related muscle atrophy[9].
* Does not significantly alter blood pressure, heart rate, or standard laboratory parameters in clinical trials[4].

### Common Side Effects
* **Injection\u2011site reactions (most common):** Mild\u2011to\u2011moderate redness, itching, or transient discomfort at injection site; typically resolves within hours[4][6].
* Approximately 80% of patients in clinical trials experienced mild injection\u2011site reactions[6].
* No dose\u2011limiting toxicities or serious adverse events directly attributed to SS\u201131 in published trials[4][5].
* Long\u2011term safety data beyond 12 weeks remains limited; extended use requires monitoring.

## Lifestyle Factors
*Complementary strategies to support mitochondrial health and optimize outcomes.*

* **Nutrition:** Emphasize mitochondrial cofactors including B\u2011vitamins, CoQ10, magnesium, and alpha\u2011lipoic acid; maintain adequate protein intake to support muscle maintenance.
* **Exercise:** Combine resistance training with aerobic activity to stimulate mitochondrial biogenesis and enhance oxidative capacity; tailor intensity to individual tolerance.
* **Sleep:** Prioritize 7\u20139 hours of quality sleep to support cellular repair processes and optimize mitochondrial turnover through autophagy.
* **Stress Management:** Chronic stress increases oxidative burden; incorporate stress\u2011reduction practices such as meditation, breathwork, or yoga.
* **Avoid Mitotoxins:** Minimize exposure to substances that impair mitochondrial function, including excessive alcohol, certain medications (when possible), and environmental toxins.

## Injection Technique
*General subcutaneous injection guidance from clinical best\u2011practice resources[11][12].*

1. **Site Preparation:** Clean the vial stopper and injection site with alcohol swabs; allow to air\u2011dry completely (30\u201360 seconds) before proceeding[13].
2. **Drawing the Dose:** Use a new sterile insulin syringe for each injection; draw the prescribed volume from the refrigerated vial; remove any visible air bubbles by gently tapping the syringe.
3. **Injection Angle:** Pinch a fold of skin (approximately 1\u20132 inches); insert the needle at 45\u201390\u00b0 depending on subcutaneous tissue thickness (90\u00b0 for most adults; 45\u00b0 if very lean)[11][12].
4. **Administration:** Do not aspirate for subcutaneous injections[11]; inject slowly and steadily over 3\u20135 seconds; wait 5\u201310 seconds before withdrawing the needle to minimize leakage.
5. **Site Rotation:** Rotate systematically between injection sites (abdomen at least 2 inches from navel, outer thighs, upper arms, upper buttocks) to prevent lipohypertrophy and local irritation[14].
6. **Post\u2011Injection:** Apply gentle pressure with a clean alcohol swab or cotton ball for a few seconds; do not massage the site vigorously. A small bandage may be applied if needed.
7. **Disposal:** Immediately place used syringes in a designated sharps container; never recap needles or dispose of them in regular trash.

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/ss-31-10mg/?wpam_id=14) for high\u2011purity SS\u201131 (10 mg vials).

### Why Pure Lab Peptides?
* High\u2011purity, third\u2011party\u2011tested peptides with batch\u2011specific Certificates of Analysis (COAs).
* Consistent manufacturing processes aligned with quality standards and documented handling procedures.
* Reliable fulfillment and cold\u2011chain logistics to maintain peptide integrity during shipping.
* Transparent product information and responsive customer support for research applications.

<Button href=\"https://purelabpeptides.com/product/ss-31-10mg/?wpam_id=14\" variant=\"primary\">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. SS\u201131 is currently FDA\u2011approved only for Barth syndrome under the brand name Forzinity; use for other conditions remains investigational. Always consult with qualified healthcare professionals before beginning any peptide protocol. This information is provided for research and educational purposes only.

## References

1. International Journal of Molecular Sciences (MDPI)  
**\u2014 Elamipretide: comprehensive review of structure, mechanism of action, and therapeutic potential**  
[View Source](https://www.mdpi.com/1422-0067/23/15/8500)

2. British Journal of Pharmacology (PMC)  
**\u2014 Cardiolipin\u2011binding mechanism and mitochondrial membrane stabilization by SS\u201131**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/)

3. U.S. Food & Drug Administration (FDA)  
**\u2014 FDA grants accelerated approval to elamipretide (Forzinity) as first treatment for Barth syndrome (2025)**  
[View Source](https://www.fda.gov/news-events/press-announcements/fda-grants-accelerated-approval-elamipretide-first-treatment-barth-syndrome)

4. Journal of the American College of Cardiology (JACC)  
**\u2014 PROGRESS\u2011HF trial: safety and tolerability of elamipretide in heart failure patients**  
[View Source](https://www.jacc.org/doi/10.1016/j.jacc.2017.02.049)

5. Neurology (AAN Journals)  
**\u2014 MMPOWER\u20112 trial: elamipretide in primary mitochondrial myopathy**  
[View Source](https://n.neurology.org/content/91/13/e1212)

6. Genetics in Medicine (Nature)  
**\u2014 TAZPOWER trial: efficacy and safety of elamipretide in Barth syndrome**  
[View Source](https://www.nature.com/articles/s41436-021-01185-1)

7. Biochimica et Biophysica Acta (BBA) \u2013 Bioenergetics  
**\u2014 Cardiolipin remodeling and cristae structure: role in mitochondrial function**  
[View Source](https://www.sciencedirect.com/science/article/pii/S000527281630132X)

8. Journal of Cardiovascular Pharmacology (PMC)  
**\u2014 SS\u201131 reduces oxidative stress and improves mitochondrial bioenergetics**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4162464/)

9. Alzheimer\u2019s Drug Discovery Foundation  
**\u2014 Cognitive Vitality Report: SS\u201131 (elamipretide) preclinical and clinical overview**  
[View Source](https://www.alzdiscovery.org/cognitive-vitality/ratings/ss-31)

10. Orphanet Journal of Rare Diseases (PMC)  
**\u2014 Barth syndrome: clinical presentation, diagnosis, and emerging therapies**  
[View Source](https://ojrd.biomedcentral.com/articles/10.1186/s13023-022-02353-3)

11. Centers for Disease Control and Prevention (CDC)  
**\u2014 Vaccine administration: subcutaneous injection technique (angle, site selection, no aspiration)**  
[View Source](https://www.cdc.gov/vaccines/hcp/acip-recs/general-recs/administration.html)

12. Johns Hopkins Arthritis Center  
**\u2014 Patient guide: how to give a subcutaneous injection (step\u2011by\u2011step instructions)**  
[View Source](https://www.hopkinsarthritis.org/patient-corner/how-to-give-a-subcutaneous-injection/)

13. NCBI Bookshelf (StatPearls)  
**\u2014 Best practices for injection: aseptic technique, preparation, and administration**  
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK470431/)

14. Pharmacologic Considerations of Subcutaneous Drug Administration (PMC)  
**\u2014 Site rotation, absorption kinetics, and prevention of lipohypertrophy**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/)

15. Pure Lab Peptides  
**\u2014 SS\u201131 (10 mg) product page with quality documentation and batch COAs**  
[View Source](https://purelabpeptides.com/product/ss-31-10mg/)
"""

    # New data for SS-31 10mg
    ss31_10mg_data = {
        "id": 79,
        "name": "SS-31",
        "slug": "ss-31-10mg",
        "category": "Mitochondria-Targeted Peptide",
        "dosage": "10 mg vial",
        "price": None,
        "status": "active",
        "description": "SS-31 (elamipretide) is a mitochondria-targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain complexes and reducing ROS production while enhancing ATP synthesis. Received FDA accelerated approval in 2025 for Barth syndrome.",
        "image_url": None,
        "vial_size": "10 mg",
        "bac_water_amount": "1.0 mL",
        "concentration": "10.0 mg/mL",
        "typical_dose_range": "5\u201310 mg once daily (standard); 15\u201320 mg (advanced)",
        "syringe_units_note": "At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U-100 insulin syringe.",
        "storage_quick_note": "Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C; use within 4 weeks.",
        "administration_route": "Subcutaneous injection, once daily.",
        "dosing_phases": json.dumps([
            {"phase": "Standard: Weeks 1\u20132", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
            {"phase": "Standard: Weeks 3\u20138", "dose": "10 mg", "volume": "100 units (1.0 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 1\u20132", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 3\u20134", "dose": "10 mg", "volume": "100 units (1.0 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 5\u20138", "dose": "15 mg", "volume": "Split: 2 \u00d7 75 units (0.75 mL each)", "frequency": "Twice daily"},
            {"phase": "Advanced: Weeks 9\u201312", "dose": "20 mg", "volume": "Split: 2 \u00d7 100 units (1.0 mL each)", "frequency": "Twice daily"}
        ]),
        "concentration_math": "10 mg vial \u00f7 1.0 mL BAC water = 10.0 mg/mL. 1 unit = 100 mcg. Doses above 10 mg require split injections.",
        "reconstitution_steps": json.dumps([
            "Draw 1.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.",
            "Gently swirl/roll until fully dissolved (clear solution).",
            "Label with reconstitution date and refrigerate at 2\u20138 \u00b0C; use within 4 weeks."
        ]),
        "supplies": json.dumps([
            "SS-31 Vials (10 mg each): ~50 to 105 vials depending on protocol duration",
            "Insulin Syringes (U-100, 1 mL): 7 to 14 per week",
            "Bacteriostatic Water (30 mL bottles): 1.0 mL per vial reconstituted",
            "Alcohol Swabs: 2 per day minimum (stopper + site)"
        ]),
        "protocol_goal": "Support mitochondrial function, enhance ATP production, and reduce oxidative stress.",
        "protocol_schedule": "Daily subcutaneous injections for 8\u201312 weeks.",
        "protocol_dose_range": "5\u201310 mg daily (standard); 15\u201320 mg daily (advanced).",
        "protocol_start_dose": "5 mg daily for Weeks 1\u20132.",
        "protocol_target_dose": "10 mg daily by Week 3.",
        "storage_lyophilized": "Store at \u221220 \u00b0C (\u22124 \u00b0F); keep dry and protected from light.",
        "storage_reconstituted": "Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4 weeks. Do not refreeze.",
        "important_notes": json.dumps([
            "Doses \u226515 mg require splitting into two separate subcutaneous injections.",
            "Mild injection-site reactions (redness, itching) occur in ~80% of patients.",
            "Rotate injection sites systematically to prevent lipohypertrophy.",
            "FDA accelerated approval in 2025 for Barth syndrome."
        ]),
        "mechanism": "SS-31 (elamipretide) selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain supercomplexes and optimizing bioenergetics.",
        "benefits": "Stabilizes mitochondrial membranes, enhances ATP production, reduces ROS, and improves muscle strength.",
        "side_effects": "Common: Mild injection-site reactions (redness, itching, transient discomfort). No serious adverse events reported.",
        "lifestyle_factors": "Support with mitochondrial cofactors (CoQ10, ALA), resistance exercise, quality sleep, and stress management.",
        "injection_technique": "Clean site/stopper; draw dose; pinch skin; insert at 45\u201390\u00b0; inject slowly over 3\u20135s; rotate sites; dispose in sharps container.",
        "references": json.dumps([
            {"title": "Int. J. Mol. Sci. \u2014 Elamipretide Review", "link": "https://www.mdpi.com/1422-0067/23/15/8500"},
            {"title": "Br. J. Pharmacol. \u2014 Cardiolipin-binding by SS-31", "link": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/"},
            {"title": "FDA \u2014 Accelerated approval for Barth syndrome (2025)", "link": "https://www.fda.gov/"},
            {"title": "TAZPOWER trial \u2014 Efficacy in Barth syndrome", "link": "https://www.nature.com/articles/s41436-021-01185-1"},
            {"title": "Pure Lab Peptides \u2014 SS-31 (10 mg) Product Page", "link": "https://purelabpeptides.com/product/ss-31-10mg/"}
        ]),
        "protocol": protocol_md
    }
    
    updated = False
    for i, product in enumerate(products):
        if product['slug'] == 'ss-31-10mg':
            products[i] = ss31_10mg_data
            updated = True
            break
    
    if updated:
        with open(file_path, 'w') as f:
            json.dump(products, f, indent=2)
        print("Successfully updated SS-31 10mg in products.json")
    else:
        print("SS-31 10mg not found in products.json")

if __name__ == "__main__":
    update_ss31_10mg()
