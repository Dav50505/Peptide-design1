import json
import os

def update_sermorelin_10mg():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found.")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find the sermorelin-10mg product
    product = next((p for p in data if p.get('slug') == 'sermorelin-10mg'), None)
    
    if not product:
        print("Product sermorelin-10mg not found.")
        return

    # Update fields
    product['description'] = "Sermorelin is a synthetic growth hormone–releasing hormone (GHRH) analog that stimulates endogenous pituitary GH secretion[1]. Originally approved for pediatric growth hormone deficiency, it is studied for adult off‑label use to support physiologic GH output and IGF‑1 levels[2]. This educational protocol presents a once‑daily subcutaneous approach administered at bedtime to align with natural nocturnal GH release[3]."
    product['bac_water_amount'] = "3.0 mL"
    product['concentration'] = "~3.33 mg/mL"
    product['typical_dose_range'] = "200–500 µg once daily at bedtime (gradual titration)"
    product['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 µg on a U‑100 insulin syringe."
    product['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C (36–46 °F); after reconstitution, refrigerate at 2–8 °C (36–46 °F) and use within 10–14 days[4]."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "200 µg (0.2 mg)", "units": "6 units (0.06 mL)"},
        {"phase": "Weeks 3–4", "dose": "300 µg (0.3 mg)", "units": "9 units (0.09 mL)"},
        {"phase": "Weeks 5–6", "dose": "400 µg (0.4 mg)", "units": "12 units (0.12 mL)"},
        {"phase": "Weeks 7–8", "dose": "500 µg (0.5 mg)", "units": "15 units (0.15 mL)"}
    ]
    product['dosing_phases'] = json.dumps(dosing_phases)
    
    product['concentration_math'] = "10 mg ÷ 3.0 mL = ~3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    product['reconstitution_steps'] = json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; gently swirl to dissolve (do not shake vigorously)[2].",
        "Label with reconstitution date and refrigerate at 2–8 °C (36–46 °F), protected from light[2][4].",
        "Wipe vial stopper with alcohol before each use; use a new sterile needle and syringe for each injection[2]."
    ])
    
    product['supplies'] = json.dumps([
        "Peptide Vials (Sermorelin, 10 mg each): 8 weeks (total ~19.6 mg consumed): 2 vials (20 mg total); 12 weeks: 4 vials",
        "Insulin Syringes (U‑100): Per week: 7 syringes (1/day); 8 weeks: 56 syringes (recommend 1 × 100‑count box); 12 weeks: 84 syringes (1 × 100‑count box)",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle; 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100‑count boxes; 12 weeks: 168 swabs → recommend 2 × 100‑count boxes",
        "Sharps Container: One puncture‑proof disposal container for used needles (sufficient for 56+ syringes)."
    ])
    
    product['protocol_goal'] = "Stimulate endogenous pituitary GH release to support physiologic IGF‑1 levels and anabolic processes[1][2]."
    product['protocol_schedule'] = "Daily subcutaneous injections at bedtime for 3–6 months (pediatric trials ran 6–12 months; adult use is off‑label)[1]."
    product['protocol_dose_range'] = "200–500 µg daily"
    product['protocol_start_dose'] = "200 µg nightly at bedtime"
    product['protocol_target_dose'] = "300–500 µg nightly by Weeks 5–8"
    
    product['storage_lyophilized'] = "Store at 2–8 °C (36–46 °F) in dry, dark conditions[2]. Do not freeze dry powder; check expiration date."
    product['storage_reconstituted'] = "Refrigerate at 2–8 °C (36–46 °F)[4]; do not freeze mixed solution[4]. Use within 10–14 days when using bacteriostatic water (multi‑dose vial)."
    
    product['important_notes'] = json.dumps([
        "Bedtime dosing is critical: Sermorelin works best when administered before sleep to align with the natural nocturnal GH pulse[3].",
        "Low-dose precision: For weeks 1–4 (≤10 units), consider using 30‑ or 50‑unit insulin syringes for more precise measurements.",
        "Use new sterile insulin syringes; dispose in a designated sharps container after each use[7].",
        "Rotate injection sites systematically (abdomen, thighs, upper arms) to prevent irritation or lipohypertrophy[7].",
        "Inject slowly subcutaneously; wait a few seconds before withdrawing the needle to ensure full delivery.",
        "Monitor IGF‑1 levels at baseline and periodically (every 1–2 months) to confirm response and adjust dosing if needed.",
        "Check thyroid function if using long‑term, as subclinical hypothyroidism can blunt GH response[5].",
        "Document daily dose, time, and injection site in a log for adherence and troubleshooting."
    ])
    
    product['mechanism'] = "Sermorelin is a synthetic analog of growth hormone–releasing hormone (GHRH) that binds to GHRH receptors on pituitary somatotropes, stimulating endogenous pulsatile GH secretion[1]. Unlike exogenous GH administration, sermorelin preserves physiologic feedback loops—GH release is subject to normal negative feedback via somatostatin and IGF‑1, reducing the risk of excessive GH or IGF‑1 levels[6]. This pulsatile GH output then promotes hepatic and peripheral IGF‑1 production, supporting anabolic processes such as protein synthesis, lipolysis, and tissue repair. Pediatric studies in idiopathic GH deficiency demonstrated significant improvements in height velocity over 6–12 months of nightly subcutaneous therapy at 30 µg/kg[1]. In adults, off‑label use aims to restore age‑related declines in GH output, though robust adult trial data are limited and dosing is extrapolated from pediatric and physiologic studies[2]. Sermorelin requires a functional pituitary to be effective and will not work in cases of pituitary damage or primary GH gene defects."
    
    product['benefits'] = json.dumps([
        "Stimulates endogenous pulsatile GH release, supporting physiologic IGF‑1 elevation[1][2].",
        "In pediatric GH deficiency: significant improvements in height velocity and growth parameters over 6–12 months[1].",
        "In adults (off‑label): may support favorable changes in body composition, energy, recovery, and metabolic markers (evidence limited; effects more modest than direct GH therapy)[6].",
        "Preserves physiologic feedback, reducing risk of supraphysiologic GH or IGF‑1 levels compared to exogenous GH[6]."
    ])
    
    product['side_effects'] = json.dumps([
        "Injection‑site reactions (most common): Transient redness, pain, or swelling at injection site (~17% incidence in trials)[5].",
        "Rare systemic effects (<1%): Headache, flushing, dizziness, hyperactivity, drowsiness, or hives[5].",
        "Thyroid considerations: ~6.5% of patients developed subclinical hypothyroidism in one study[5]; untreated hypothyroidism can blunt GH response[5].",
        "No serious acromegaly, hypoglycemia, or excessive IGF‑1 elevations reported at recommended dosages (built‑in negative feedback prevents overshooting)."
    ])
    
    product['lifestyle_factors'] = "Sleep quality: Prioritize 7–9 hours of uninterrupted sleep nightly to maximize natural GH pulse and sermorelin efficacy. Nutrition: Consume adequate protein (1.6–2.2 g/kg/day) to support anabolic processes; avoid high‑carbohydrate meals immediately before bedtime (can blunt GH release). Exercise: Combine resistance training (3–5×/week) and moderate aerobic activity to amplify GH/IGF‑1 benefits on muscle mass, fat loss, and metabolic health. Stress management: Chronic stress elevates cortisol, which can suppress GH secretion; practice stress‑reduction techniques (meditation, yoga, adequate rest). Avoid alcohol and smoking: Both can impair GH release and blunt sermorelin response."
    
    product['injection_technique'] = "Gather materials: Reconstituted sermorelin vial, new insulin syringe (with needle attached), alcohol swab, cotton ball or bandage. Choose injection site: Abdomen (at least 2 inches from navel), outer thigh, upper outer arm, or buttocks—areas with subcutaneous fat layer[7]. Rotate sites: Use a systematic rotation to prevent irritation or lipoatrophy; do not inject into the exact same spot each time (keep at least 1–2 inches apart)[7]. Clean vial stopper and skin: Swab vial stopper with alcohol; clean injection site with alcohol swab in 2‑inch diameter; allow to dry completely[7]. Draw dose: Remove needle cap; draw air equal to dose volume; inject air into vial; invert and draw prescribed dose; expel air bubbles. Pinch and insert: Pinch a fold of skin; insert needle at 45–90° angle (depending on needle length and fat thickness) into subcutaneous tissue[7][8]. Do not aspirate for subcutaneous injections[8]. Inject: Slowly depress plunger over a couple of seconds; wait 1–2 seconds before withdrawing needle at same angle. Post‑injection: Apply gentle pressure with cotton ball or alcohol pad; do not rub the site[7]. If slight bleeding, apply bandage. Dispose: Immediately dispose of needle and syringe in designated sharps container; never recap needle[7]."
    
    product['references'] = json.dumps([
        {"title": "PubMed", "description": "Prakash & Goa (1999): Sermorelin review in pediatric GHD", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "RxList", "description": "Sermorelin Acetate Injection Monograph: dosing and storage", "url": "https://www.rxlist.com/"},
        {"title": "PubMed", "description": "Clinical studies: bedtime SC injection leverages natural nocturnal GH pulse", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Mayo Clinic", "description": "Sermorelin (injection route) – Proper Use and Storage", "url": "https://www.mayoclinic.org/"},
        {"title": "RxList", "description": "Sermorelin Acetate Prescribing Information: adverse effects and monitoring", "url": "https://www.rxlist.com/"},
        {"title": "PubMed", "description": "Sermorelin mechanism: stimulates endogenous pulsatile GH via GHRH receptors", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to Give a Subcutaneous Injection: site selection and technique", "url": "https://www.hopkinsarthritis.org/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route technique", "url": "https://www.cdc.gov/"},
        {"title": "PubMed", "description": "Sermorelin dosing considerations: higher doses in research", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "RxList", "description": "Sermorelin treatment duration: pediatric vs adult", "url": "https://www.rxlist.com/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for parenteral injections", "url": "https://www.ncbi.nlm.nih.gov/"},
        {"title": "RxList", "description": "Sermorelin safety profile and FDA-approved history", "url": "https://www.rxlist.com/"},
        {"title": "Pure Lab Peptides", "description": "Sermorelin 10 mg product page and documentation", "url": "https://purelabpeptides.com/"}
    ])

    protocol = """# Sermorelin (10 mg Vial) Dosage Protocol

Sermorelin 10mg vial - Sermorelin dosage protocol

## Quickstart Highlights
Sermorelin is a synthetic growth hormone–releasing hormone (GHRH) analog that stimulates endogenous pituitary GH secretion[1]. Originally approved for pediatric growth hormone deficiency, it is studied for adult off‑label use to support physiologic GH output and IGF‑1 levels[2]. This educational protocol presents a once‑daily subcutaneous approach administered at bedtime to align with natural nocturnal GH release[3].

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 200–500 µg once daily at bedtime (gradual titration).
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 µg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: refrigerate at 2–8 °C (36–46 °F); after reconstitution, refrigerate at 2–8 °C (36–46 °F) and use within 10–14 days[4].

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and nightly dosing*


### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Week | Daily Dose (µg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 200 µg (0.2 mg) | 6 units (0.06 mL) |
| Weeks 3–4 | 300 µg (0.3 mg) | 9 units (0.09 mL) |
| Weeks 5–6 | 400 µg (0.4 mg) | 12 units (0.12 mL) |
| Weeks 7–8 | 500 µg (0.5 mg) | 15 units (0.15 mL) |

**Frequency:** Inject once daily subcutaneously at bedtime. Bedtime administration is strongly recommended because endogenous GH secretion peaks during sleep[3]. This schedule uses the largest practical dilution (3.0 mL) to keep per‑injection units measurable with standard insulin syringes.

For ≤10‑unit (≤0.10 mL) administrations, consider 30‑ or 50‑unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; gently swirl to dissolve (do not shake vigorously)[2].
3. Label with reconstitution date and refrigerate at 2–8 °C (36–46 °F), protected from light[2][4].
4. Wipe vial stopper with alcohol before each use; use a new sterile needle and syringe for each injection[2].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.


## Supplies Needed
*Plan based on an 8–week daily protocol with gradual titration (56 injections total).*

* **Peptide Vials (Sermorelin, 10 mg each)**:
    * 8 weeks (total ~19.6 mg consumed): 2 vials (20 mg total)
    * 12 weeks (similar daily range): 4 vials
    * Tip: Have 1 extra vial as backup in case of spillage or loss.
* **Insulin Syringes (U‑100)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes (recommend 1 × 100‑count box)
    * 12 weeks: 84 syringes (1 × 100‑count box)
    * Preferred: 0.3–0.5 mL size with 28G–31G needle, 5/16″ to 1/2″ length for subcutaneous use. Consider 30‑ or 50‑unit syringes for low‑dose weeks for improved precision.
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
    * 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle
    * 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles
    * Contains benzyl alcohol preservative; do not use if allergic.
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes
* **Sharps Container**: One puncture‑proof disposal container for used needles (sufficient for 56+ syringes).

## Protocol Overview
*Concise summary of the once‑daily nightly regimen.*

* **Goal**: Stimulate endogenous pituitary GH release to support physiologic IGF‑1 levels and anabolic processes[1][2].
* **Schedule**: Daily subcutaneous injections at bedtime for 3–6 months (pediatric trials ran 6–12 months; adult use is off‑label)[1].
* **Dose Range**: 200–500 µg daily (adult research range; pediatric: 30 µg/kg nightly)[1][2].
* **Reconstitution**: 3.0 mL per 10 mg vial (~3.33 mg/mL) for accurate unit measurements.
* **Storage**: Lyophilized refrigerated; reconstituted refrigerated and used within 10–14 days[4].

## Dosing Protocol
*Suggested nightly titration approach for adult off‑label use.*

* **Start**: 200 µg nightly at bedtime; increase by ~100 µg every 1–2 weeks as tolerated.
* **Target**: 300–500 µg nightly by Weeks 5–8 (adjust based on IGF‑1 response).
* **Frequency**: Once per day (subcutaneous, preferably before sleep)[3].
* **Cycle Length**: 3–6 months typical for adult research use; pediatric trials ran 6–12 months[1].
* **Timing**: Bedtime administration leverages natural nocturnal GH pulse; rotate injection sites systematically[7].

## Storage Instructions
*Proper storage preserves peptide potency and sterility.*

* **Lyophilized**: Store at 2–8 °C (36–46 °F) in dry, dark conditions[2]. Do not freeze dry powder; check expiration date.
* **Reconstituted**: Refrigerate at 2–8 °C (36–46 °F)[4]; do not freeze mixed solution[4]. Use within 10–14 days when using bacteriostatic water (multi‑dose vial).
* Allow vials to reach room temperature before reconstituting to aid dissolution; inspect solution before each use (should be clear and colorless)[2].
* Always use aseptic technique: swab stopper with alcohol before each draw; use new sterile needle and syringe per injection[2].

## Important Notes
*Practical considerations for consistency, safety, and optimal response.*

* Bedtime dosing is critical: Sermorelin works best when administered before sleep to align with the natural nocturnal GH pulse[3].
* Low-dose precision: For weeks 1–4 (≤10 units), consider using 30‑ or 50‑unit insulin syringes for more precise measurements.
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

**Potential Benefits**
* Stimulates endogenous pulsatile GH release, supporting physiologic IGF‑1 elevation[1][2].
* In pediatric GH deficiency: significant improvements in height velocity and growth parameters over 6–12 months[1].
* In adults (off‑label): may support favorable changes in body composition, energy, recovery, and metabolic markers (evidence limited; effects more modest than direct GH therapy)[6].
* Preserves physiologic feedback, reducing risk of supraphysiologic GH or IGF‑1 levels compared to exogenous GH[6].

**Common Side Effects**
* Injection‑site reactions (most common): Transient redness, pain, or swelling at injection site (~17% incidence in trials)[5].
* Rare systemic effects (<1%): Headache, flushing, dizziness, hyperactivity, drowsiness, or hives[5].
* Thyroid considerations: ~6.5% of patients developed subclinical hypothyroidism in one study[5]; untreated hypothyroidism can blunt GH response[5].
* No serious acromegaly, hypoglycemia, or excessive IGF‑1 elevations reported at recommended dosages (built‑in negative feedback prevents overshooting).

## Lifestyle Factors
*Complementary strategies to optimize GH response and overall outcomes.*

* Sleep quality: Prioritize 7–9 hours of uninterrupted sleep nightly to maximize natural GH pulse and sermorelin efficacy.
* Nutrition: Consume adequate protein (1.6–2.2 g/kg/day) to support anabolic processes; avoid high‑carbohydrate meals immediately before bedtime (can blunt GH release).
* Exercise: Combine resistance training (3–5×/week) and moderate aerobic activity to amplify GH/IGF‑1 benefits on muscle mass, fat loss, and metabolic health.
* Stress management: Chronic stress elevates cortisol, which can suppress GH secretion; practice stress‑reduction techniques (meditation, yoga, adequate rest).
* Avoid alcohol and smoking: Both can impair GH release and blunt sermorelin response.

## Injection Technique
*General subcutaneous guidance from clinical best‑practice resources[7][8].*

1. Gather materials: Reconstituted sermorelin vial, new insulin syringe (with needle attached), alcohol swab, cotton ball or bandage.
2. Choose injection site: Abdomen (at least 2 inches from navel), outer thigh, upper outer arm, or buttocks—areas with subcutaneous fat layer[7].
3. Rotate sites: Use a systematic rotation to prevent irritation or lipoatrophy; do not inject into the exact same spot each time (keep at least 1–2 inches apart)[7].
4. Clean vial stopper and skin: Swab vial stopper with alcohol; clean injection site with alcohol swab in 2‑inch diameter; allow to dry completely[7].
5. Draw dose: Remove needle cap; draw air equal to dose volume; inject air into vial; invert and draw prescribed dose; expel air bubbles.
6. Pinch and insert: Pinch a fold of skin; insert needle at 45–90° angle (depending on needle length and fat thickness) into subcutaneous tissue[7][8]. Do not aspirate for subcutaneous injections[8].
7. Inject: Slowly depress plunger over a couple of seconds; wait 1–2 seconds before withdrawing needle at same angle.
8. Post‑injection: Apply gentle pressure with cotton ball or alcohol pad; do not rub the site[7]. If slight bleeding, apply bandage.
9. Dispose: Immediately dispose of needle and syringe in designated sharps container; never recap needle[7].

**Recommended Source**
We recommend Pure Lab Peptides for high‑purity Sermorelin (10 mg).

**Why Pure Lab Peptides?**
* High‑purity, third‑party‑tested lots with batch Certificates of Analysis (COAs) available on request.
* Consistent, ISO‑aligned handling, documentation, and quality control.
* Reliable fulfillment to maintain cold‑chain integrity during shipment.
* Transparent sourcing and manufacturing standards for research‑grade peptides.
[Shop at Pure Lab Peptides](https://purelabpeptides.com/)


> **Important Note**
> This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. Sermorelin is for research use only. Always consult a qualified healthcare professional before starting any peptide protocol. Individual responses vary; dosing and duration should be tailored to specific health status, goals, and monitoring (including IGF‑1 and thyroid function). This information is not intended to replace professional medical guidance.


## References

1. **PubMed** — Prakash & Goa (1999): Sermorelin: a review of its use in the diagnosis and treatment of children with idiopathic growth hormone deficiency
2. **RxList** — Sermorelin Acetate Injection Monograph: dosing and storage
3. **PubMed** — Clinical studies: bedtime SC injection leverages natural nocturnal GH pulse
4. **Mayo Clinic** — Sermorelin (injection route) – Proper Use and Storage
5. **RxList** — Sermorelin Acetate Prescribing Information: adverse effects and monitoring
6. **PubMed** — Sermorelin mechanism: stimulates endogenous pulsatile GH via GHRH receptors
7. **Johns Hopkins Arthritis Center** — How to Give a Subcutaneous Injection
8. **CDC** — Vaccine administration: subcutaneous route technique
9. **PubMed** — Sermorelin dosing considerations: higher doses used in research
10. **RxList** — Sermorelin treatment duration: pediatric studies 6–12 months
11. **NCBI Bookshelf** — Best practices for parenteral injections
12. **RxList** — Sermorelin safety profile: FDA-approved history
13. **Pure Lab Peptides** — Sermorelin 10 mg product page
"""
    product['protocol'] = protocol

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("Product sermorelin-10mg updated successfully in products.json")

if __name__ == "__main__":
    update_sermorelin_10mg()
