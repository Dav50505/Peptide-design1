import json
import sqlite3
import os

def update_sermorelin_5mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'sermorelin-5mg'

    # New data from user
    new_description = "Sermorelin is a synthetic growth hormone–releasing hormone (GHRH) analog that stimulates endogenous pituitary GH secretion[1]. Originally approved for pediatric growth hormone deficiency, it is studied for adult off‑label use to support physiologic GH output and IGF‑1 levels[2]. This educational protocol presents a once‑daily subcutaneous approach administered at bedtime to align with natural nocturnal GH release[3]."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "200 µg", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 3–4", "dose": "300 µg", "volume": "18 units (0.18 mL)"},
        {"phase": "Weeks 5–6", "dose": "400 µg", "volume": "24 units (0.24 mL)"},
        {"phase": "Weeks 7–8", "dose": "500 µg", "volume": "30 units (0.30 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (Sermorelin, 5 mg each): 8 weeks (total ~19.6 mg consumed): 4 vials (20 mg total), 12 weeks: 6–7 vials. Tip: Have 1 extra vial as backup.",
        "Insulin Syringes (U-100): 8 weeks: 56 syringes (recommend 1 × 100-count box), 12 weeks: 84 syringes. Preferred: 0.3–0.5 mL size with 28G–31G needle.",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (4 vials): 12 mL → 2 × 10 mL bottles, 12 weeks (7 vials): 21 mL → 3 × 10 mL bottles.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs.",
        "Sharps Container: One puncture-proof disposal container for used needles (sufficient for 56+ syringes)."
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; gently swirl to dissolve (do not shake vigorously)[2].",
        "Label with reconstitution date and refrigerate at 2–8 °C (36–46 °F), protected from light[2][4].",
        "Wipe vial stopper with alcohol before each use; use a new sterile needle and syringe for each injection[2]."
    ]

    references = [
        {"title": "PubMed", "description": "Prakash & Goa (1999): Sermorelin review in pediatric GHD (30 µg/kg SC nightly; 6–12 month trials)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "RxList", "description": "Sermorelin Acetate Injection Monograph: dosing (0.2–0.3 mg SC qHS adult off‑label); reconstitution/storage/administration guidelines", "url": "https://www.rxlist.com/"},
        {"title": "PubMed", "description": "Clinical studies: bedtime SC injection leverages natural nocturnal GH pulse; once‑daily nightly dosing yielded significant growth improvements", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Mayo Clinic", "description": "Sermorelin (injection route) – Proper Use and Storage: refrigerate reconstituted solution at 2–8 °C (36–46 °F); do not freeze", "url": "https://www.mayoclinic.org/"},
        {"title": "RxList", "description": "Sermorelin Acetate Prescribing Information: adverse effects (injection‑site reactions ~17%; rare headache/flushing <1%); subclinical hypothyroidism ~6.5%", "url": "https://www.rxlist.com/"},
        {"title": "PubMed", "description": "Sermorelin mechanism: stimulates endogenous pulsatile GH via GHRH receptors; preserves physiologic feedback loops (somatostatin/IGF‑1 negative feedback)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to Give a Subcutaneous Injection: site selection (abdomen/thigh/arm); rotation guidelines; 45–90° angle", "url": "https://hopkinsarthritis.org/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route technique (45–90° angle; site prep; no aspiration for SC injections)", "url": "https://www.cdc.gov/"},
        {"title": "PubMed", "description": "Sermorelin dosing considerations: higher doses (up to 500 µg daily) used in research for greater IGF‑1 response in adults", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "RxList", "description": "Sermorelin treatment duration: pediatric studies 6–12 months daily therapy; adult off-label cycles typically 3–6 months", "url": "https://www.rxlist.com/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for parenteral injections: aseptic technique, preparation, administration guidelines", "url": "https://www.ncbi.nlm.nih.gov/books/"},
        {"title": "RxList", "description": "Sermorelin safety profile: no serious acromegaly or hypoglycemia at recommended dosages; built-in negative feedback prevents excessive GH/IGF-1", "url": "https://www.rxlist.com/"},
        {"title": "Pure Lab Peptides", "description": "Sermorelin 5 mg product page: high‑purity research‑grade peptide with batch COAs", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Stimulates endogenous pulsatile GH release, supporting physiologic IGF‑1 elevation[1][2].",
        "In pediatric GH deficiency: significant improvements in height velocity and growth parameters over 6–12 months[1].",
        "In adults (off‑label): may support favorable changes in body composition, energy, recovery, and metabolic markers[6].",
        "Preserves physiologic feedback, reducing risk of supraphysiologic GH or IGF‑1 levels compared to exogenous GH[6]."
    ]

    side_effects = [
        "Injection‑site reactions (most common): Transient redness, pain, or swelling at injection site (~17% incidence in trials)[5].",
        "Rare systemic effects (<1%): Headache, flushing, dizziness, hyperactivity, drowsiness, or hives[5].",
        "Thyroid considerations: ~6.5% of patients developed subclinical hypothyroidism in one study[5]; untreated hypothyroidism can blunt GH response[5]."
    ]

    important_notes = [
        "Bedtime dosing is critical: Sermorelin works best when administered before sleep to align with the natural nocturnal GH pulse[3].",
        "Use new sterile insulin syringes; dispose in a designated sharps container after each use[7].",
        "Rotate injection sites systematically (abdomen, thighs, upper arms) to prevent irritation or lipohypertrophy[7].",
        "Inject slowly subcutaneously; wait a few seconds before withdrawing the needle to ensure full delivery.",
        "Monitor IGF‑1 levels at baseline and periodically (every 1–2 months) to confirm response.",
        "Check thyroid function if using long‑term, as subclinical hypothyroidism can blunt GH response[5].",
        "Document daily dose, time, and injection site in a log for adherence and troubleshooting."
    ]

    protocol_md = """# Sermorelin 5mg vial - Sermorelin dosage protocol
## Quickstart Highlights
Sermorelin is a synthetic growth hormone–releasing hormone (GHRH) analog that stimulates endogenous pituitary GH secretion[1]. Originally approved for pediatric growth hormone deficiency, it is studied for adult off‑label use to support physiologic GH output and IGF‑1 levels[2]. This educational protocol presents a once‑daily subcutaneous approach administered at bedtime to align with natural nocturnal GH release[3].

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Typical daily range**: 200–500 µg once daily at bedtime (gradual titration).
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 µg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: refrigerate at 2–8 °C (36–46 °F); after reconstitution, refrigerate at 2–8 °C (36–46 °F) and use within 10–14 days[4].

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and nightly dosing*

### Standard / Gradual Approach (3 mL = ~1.67 mg/mL)
| Week | Daily Dose (µg) | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–2 | 200 µg | 12 units (0.12 mL) |
| Weeks 3–4 | 300 µg | 18 units (0.18 mL) |
| Weeks 5–6 | 400 µg | 24 units (0.24 mL) |
| Weeks 7–8 | 500 µg | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously at bedtime. Bedtime administration is strongly recommended because endogenous GH secretion peaks during sleep[3]. This schedule uses the largest practical dilution (3.0 mL) to keep per‑injection units ≥10 for better accuracy.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; gently swirl to dissolve (do not shake vigorously)[2].
3. Label with reconstitution date and refrigerate at 2–8 °C (36–46 °F), protected from light[2][4].
4. Wipe vial stopper with alcohol before each use; use a new sterile needle and syringe for each injection[2].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–week daily protocol with gradual titration (56 injections total).*

* **Peptide Vials (Sermorelin, 5 mg each)**:
  * 8 weeks (total ~19.6 mg consumed): 4 vials (20 mg total)
  * 12 weeks (similar daily range): 6–7 vials
  * *Tip: Have 1 extra vial as backup in case of spillage or loss.*
* **Insulin Syringes (U‑100)**:
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes (recommend 1 × 100‑count box)
  * 12 weeks: 84 syringes (1 × 100‑count box)
  * *Preferred: 0.3–0.5 mL size with 28G–31G needle, 5/16″ to 1/2″ length for subcutaneous use.*
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
  * 8 weeks (4 vials): 12 mL → 2 × 10 mL bottles
  * 12 weeks (7 vials): 21 mL → 3 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
* **Sharps Container**: One puncture‑proof disposal container for used needles (sufficient for 56+ syringes).

<SupplierLinks
  peptide={{ name: "Sermorelin 5mg vial - Sermorelin dosage protocol", link: "https://purelabpeptides.com/product/sermorelin-5mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once‑daily nightly regimen.*

* **Goal:** Stimulate endogenous pituitary GH release to support physiologic IGF‑1 levels and anabolic processes[1][2].
* **Schedule:** Daily subcutaneous injections at bedtime for 3–6 months[1].
* **Dose Range:** 200–500 µg daily (adult research range)[1][2].
* **Reconstitution:** 3.0 mL per 5 mg vial (~1.67 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized: refrigerate; reconstituted: refrigerate and use within 10–14 days[4].

## Dosing Protocol
*Suggested nightly titration approach for adult off‑label use.*

* **Start:** 200 µg nightly at bedtime; increase by ~100 µg every 1–2 weeks as tolerated.
* **Target:** 300–500 µg nightly by Weeks 5–8 (adjust based on IGF‑1 response).
* **Frequency:** Once per day (subcutaneous, preferably before sleep)[3].
* **Cycle Length:** 3–6 months typical for adult research use[1].
* **Timing:** Bedtime administration leverages natural nocturnal GH pulse; rotate injection sites systematically[7].

## Storage Instructions
*Proper storage preserves peptide potency and sterility.*

* **Lyophilized:** Store at 2–8 °C (36–46 °F) in dry, dark conditions[2]. Do not freeze dry powder.
* **Reconstituted:** Refrigerate at 2–8 °C (36–46 °F)[4]; do not freeze mixed solution[4]. Use within 10–14 days when using bacteriostatic water.
* *Allow vials to reach room temperature before reconstituting to aid dissolution; inspect solution before each use (should be clear and colorless)[2].*

## Important Notes
*Practical considerations for consistency, safety, and optimal response.*

* **Bedtime dosing is critical:** Sermorelin works best when administered before sleep to align with the natural nocturnal GH pulse[3].
* Use new sterile insulin syringes; dispose in a designated sharps container after each use[7].
* Rotate injection sites systematically (abdomen, thighs, upper arms) to prevent irritation or lipohypertrophy[7].
* Inject slowly subcutaneously; wait a few seconds before withdrawing the needle to ensure full delivery.
* Monitor IGF‑1 levels at baseline and periodically (every 1–2 months) to confirm response and adjust dosing if needed.
* Check thyroid function if using long‑term, as subclinical hypothyroidism can blunt GH response[5].
* Document daily dose, time, and injection site in a log for adherence and troubleshooting.

## How This Works
Sermorelin is a synthetic analog of growth hormone–releasing hormone (GHRH) that binds to GHRH receptors on pituitary somatotropes, stimulating endogenous pulsatile GH secretion[1]. Unlike exogenous GH administration, sermorelin preserves physiologic feedback loops—GH release is subject to normal negative feedback via somatostatin and IGF‑1, reducing the risk of excessive GH or IGF‑1 levels[6]. This pulsatile GH output then promotes hepatic and peripheral IGF‑1 production, supporting anabolic processes such as protein synthesis, lipolysis, and tissue repair. Pediatric studies in idiopathic GH deficiency demonstrated significant improvements in height velocity over 6–12 months of nightly subcutaneous therapy at 30 µg/kg[1]. In adults, off‑label use aims to restore age‑related declines in GH output, though robust adult trial data are limited and dosing is extrapolated from pediatric and physiologic studies[2]. Sermorelin requires a functional pituitary to be effective and will not work in cases of pituitary damage or primary GH gene defects.

## Potential Benefits & Side Effects
*Observations from pediatric clinical trials and adult off‑label research.*

### Potential Benefits
* Stimulates endogenous pulsatile GH release, supporting physiologic IGF‑1 elevation[1][2].
* In pediatric GH deficiency: significant improvements in height velocity and growth parameters over 6–12 months[1].
* In adults (off‑label): may support favorable changes in body composition, energy, recovery, and metabolic markers (evidence limited; effects more modest than direct GH therapy)[6].
* Preserves physiologic feedback, reducing risk of supraphysiologic GH or IGF‑1 levels compared to exogenous GH[6].

### Common Side Effects
* Injection‑site reactions (most common): Transient redness, pain, or swelling at injection site (~17% incidence in trials)[5].
* Rare systemic effects (<1%): Headache, flushing, dizziness, hyperactivity, drowsiness, or hives[5].
* Thyroid considerations: ~6.5% of patients developed subclinical hypothyroidism in one study[5]; untreated hypothyroidism can blunt GH response[5].
* No serious acromegaly, hypoglycemia, or excessive IGF‑1 elevations reported at recommended dosages (built‑in negative feedback prevents overshooting).

## Lifestyle Factors
*Complementary strategies to optimize GH response and overall outcomes.*

* **Sleep quality:** Prioritize 7–9 hours of uninterrupted sleep nightly to maximize natural GH pulse and sermorelin efficacy.
* **Nutrition:** Consume adequate protein (1.6–2.2 g/kg/day) to support anabolic processes; avoid high‑carbohydrate meals immediately before bedtime (can blunt GH release).
* **Exercise:** Combine resistance training (3–5×/week) and moderate aerobic activity to amplify GH/IGF‑1 benefits on muscle mass, fat loss, and metabolic health.
* **Stress management:** Chronic stress elevates cortisol, which can suppress GH secretion; practice stress‑reduction techniques (meditation, yoga, adequate rest).
* **Avoid alcohol and smoking:** Both can impair GH release and blunt sermorelin response.

## Injection Technique
*General subcutaneous guidance from clinical best‑practice resources[7][8].*

### Step‑by‑Step Subcutaneous Injection
1. **Gather materials:** Reconstituted sermorelin vial, new insulin syringe (with needle attached), alcohol swab, cotton ball or bandage.
2. **Choose injection site:** Abdomen (at least 2 inches from navel), outer thigh, upper outer arm, or buttocks—areas with subcutaneous fat layer[7].
3. **Rotate sites:** Use a systematic rotation to prevent irritation or lipoatrophy; do not inject into the exact same spot each time (keep at least 1–2 inches apart)[7].
4. **Clean vial stopper and skin:** Swab vial stopper with alcohol; clean injection site with alcohol swab in 2‑inch diameter; allow to dry completely[7].
5. **Draw dose:** Remove needle cap; draw air equal to dose volume; inject air into vial; invert and draw prescribed dose; expel air bubbles.
6. **Pinch and insert:** Pinch a fold of skin; insert needle at 45–90° angle (depending on needle length and fat thickness) into subcutaneous tissue[7][8]. Do not aspirate for subcutaneous injections[8].
7. **Inject:** Slowly depress plunger over a couple of seconds; wait 1–2 seconds before withdrawing needle at same angle.
8. **Post‑injection:** Apply gentle pressure with cotton ball or alcohol pad; do not rub the site[7]. If slight bleeding, apply bandage.
9. **Dispose:** Immediately dispose of needle and syringe in designated sharps container; never recap needle[7].

## Troubleshooting
* **Pain or lumps:** Ensure injecting into fatty tissue (not too shallow into skin or too deep into muscle); rotate sites consistently.
* **Injection‑site reactions:** Mild redness/swelling is common (~17%); give that area a longer break before reusing[5].
* **Cold solution discomfort:** Let refrigerated vial warm to room temperature for ~30 minutes before injection (optional).

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/sermorelin-5mg/?wpam_id=14) for high‑purity Sermorelin (5 mg).

### Why Pure Lab Peptides?
* High‑purity, third‑party‑tested lots with batch Certificates of Analysis (COAs) available on request.
* Consistent, ISO‑aligned handling, documentation, and quality control.
* Reliable fulfillment to maintain cold‑chain integrity during shipment.
* Transparent sourcing and manufacturing standards for research‑grade peptides.

<Button href="https://purelabpeptides.com/product/sermorelin-5mg/?wpam_id=14" variant="primary">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. Sermorelin is for research use only. Always consult a qualified healthcare professional before starting any peptide protocol. Individual responses vary; dosing and duration should be tailored to specific health status, goals, and monitoring (including IGF‑1 and thyroid function). This information is not intended to replace professional medical guidance.

## References

1. PubMed — Prakash & Goa (1999): Sermorelin: a review of its use in the diagnosis and treatment of children with idiopathic growth hormone deficiency [View Source](https://pubmed.ncbi.nlm.nih.gov/)
2. RxList — Sermorelin Acetate Injection Monograph: dosing; reconstitution/storage/administration guidelines [View Source](https://www.rxlist.com/)
3. PubMed — Clinical studies: bedtime SC injection leverages natural nocturnal GH pulse [View Source](https://pubmed.ncbi.nlm.nih.gov/)
4. Mayo Clinic — Sermorelin (injection route) – Proper Use and Storage [View Source](https://www.mayoclinic.org/)
5. RxList — Sermorelin Acetate Prescribing Information: adverse effects; subclinical hypothyroidism [View Source](https://www.rxlist.com/)
6. PubMed — Sermorelin mechanism: stimulates endogenous pulsatile GH via GHRH receptors [View Source](https://pubmed.ncbi.nlm.nih.gov/)
7. Johns Hopkins Arthritis Center — How to Give a Subcutaneous Injection [View Source](https://hopkinsarthritis.org/)
8. CDC — Vaccine administration: subcutaneous route technique [View Source](https://www.cdc.gov/)
9. PubMed — Sermorelin dosing considerations: higher doses used in research in adults [View Source](https://pubmed.ncbi.nlm.nih.gov/)
10. RxList — Sermorelin treatment duration: pediatric vs adult cycles [View Source](https://www.rxlist.com/)
11. NCBI Bookshelf — Best practices for parenteral injections [View Source](https://www.ncbi.nlm.nih.gov/books/)
12. RxList — Sermorelin safety profile [View Source](https://www.rxlist.com/)
13. Pure Lab Peptides — Sermorelin 5 mg product page [View Source](https://purelabpeptides.com/product/sermorelin-5mg/)
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the product
    sermorelin_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = new_description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "1.67 mg/mL"
            p['typical_dose_range'] = "200–500 µg daily"
            p['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 µg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C (36–46 °F); after reconstitution, refrigerate at 2–8 °C (36–46 °F) and use within 10–14 days."
            p['administration_route'] = "Subcutaneous injection, once daily at bedtime."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "5 mg ÷ 3.0 mL = 1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Stimulate endogenous pituitary GH release to support physiologic IGF-1 levels and anabolic processes[1][2]."
            p['protocol_schedule'] = "Daily subcutaneous injections at bedtime for 3–6 months."
            p['protocol_dose_range'] = "200–500 µg daily."
            p['protocol_start_dose'] = "200 µg nightly at bedtime"
            p['protocol_target_dose'] = "300–500 µg nightly by Weeks 5–8."
            p['storage_lyophilized'] = "Store at 2–8 °C (36–46 °F) in dry, dark conditions[2]. Do not freeze dry powder."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (36–46 °F); do not freeze mixed solution[4]. Use within 10–14 days."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "Sermorelin is a synthetic analog of growth hormone–releasing hormone (GHRH) that binds to GHRH receptors on pituitary somatotropes, stimulating endogenous pulsatile GH secretion[1]. Unlike exogenous GH administration, sermorelin preserves physiologic feedback loops."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Prioritize 7–9 hours of sleep. Consume adequate protein. Combine resistance training and aerobic activity. Manage stress. Avoid alcohol and smoking."
            p['injection_technique'] = "Clean vial stopper and skin with alcohol. Pinch a skinfold; insert needle at 45–90° into subcutaneous tissue. Inject slowly; wait 1-2 seconds before withdrawing. Dispose in sharps container. Rotate sites systematically."
            p['references'] = json.dumps(references)
            p['protocol'] = protocol_md.strip()
            
            sermorelin_data = p
            break
    else:
        print("Sermorelin 5mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        update_query = """
        UPDATE products SET
            description = ?,
            bac_water_amount = ?,
            concentration = ?,
            typical_dose_range = ?,
            syringe_units_note = ?,
            storage_quick_note = ?,
            administration_route = ?,
            dosing_phases = ?,
            concentration_math = ?,
            reconstitution_steps = ?,
            supplies = ?,
            protocol_goal = ?,
            protocol_schedule = ?,
            protocol_dose_range = ?,
            protocol_start_dose = ?,
            protocol_target_dose = ?,
            storage_lyophilized = ?,
            storage_reconstituted = ?,
            important_notes = ?,
            mechanism = ?,
            benefits = ?,
            side_effects = ?,
            lifestyle_factors = ?,
            injection_technique = ?,
            "references" = ?,
            protocol = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            sermorelin_data['description'],
            sermorelin_data['bac_water_amount'],
            sermorelin_data['concentration'],
            sermorelin_data['typical_dose_range'],
            sermorelin_data['syringe_units_note'],
            sermorelin_data['storage_quick_note'],
            sermorelin_data['administration_route'],
            sermorelin_data['dosing_phases'],
            sermorelin_data['concentration_math'],
            sermorelin_data['reconstitution_steps'],
            sermorelin_data['supplies'],
            sermorelin_data['protocol_goal'],
            sermorelin_data['protocol_schedule'],
            sermorelin_data['protocol_dose_range'],
            sermorelin_data['protocol_start_dose'],
            sermorelin_data['protocol_target_dose'],
            sermorelin_data['storage_lyophilized'],
            sermorelin_data['storage_reconstituted'],
            sermorelin_data['important_notes'],
            sermorelin_data['mechanism'],
            sermorelin_data['benefits'],
            sermorelin_data['side_effects'],
            sermorelin_data['lifestyle_factors'],
            sermorelin_data['injection_technique'],
            sermorelin_data['references'],
            sermorelin_data['protocol'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_sermorelin_5mg()
