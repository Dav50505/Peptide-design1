import json
import sqlite3
import os

def update_ipamorelin_5mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'ipamorelin-5mg'

    # New data from user
    description = "Ipamorelin is a synthetic pentapeptide that acts as a selective growth hormone secretagogue by mimicking ghrelin at the GH secretagogue receptor[1][2]. Its key advantage is high specificity for GH release without triggering ACTH or cortisol elevation, making it one of the safer GH secretagogues with minimal off-target hormonal effects[1][3]. This educational protocol presents a once-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "100 mcg", "volume": "6 units (0.06 mL)"},
        {"phase": "Weeks 3–4", "dose": "150 mcg", "volume": "9 units (0.09 mL)"},
        {"phase": "Weeks 5–8", "dose": "200 mcg", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 9–12", "dose": "250 mcg", "volume": "15 units (0.15 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (Ipamorelin, 5 mg each): 8 weeks ≈ 2 vials; 12 weeks ≈ 4 vials; 16 weeks ≈ 5 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1 per day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle; 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles; 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day); 8 weeks: 112 swabs → recommend 2 × 100-count boxes; 12 weeks: 168 swabs → recommend 2 × 100-count boxes; 16 weeks: 224 swabs → recommend 3 × 100-count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake vigorously).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Translational Andrology and Urology (PMC)", "description": "Beyond the role of growth hormone secretagogues in the modern management of body composition (2020 review)", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7108996/"},
        {"title": "European Journal of Endocrinology (PubMed)", "description": "Ipamorelin, the first selective growth hormone secretagogue (1998 preclinical pharmacology study)", "url": "https://pubmed.ncbi.nlm.nih.gov/9849822/"},
        {"title": "European Journal of Anatomy", "description": "Chronic in vivo Ipamorelin treatment stimulates body weight gain and growth hormone (GH) release in vitro (2002 animal study)", "url": "http://eurjanat.com/v1/pdf/2002/6-1-031.pdf"},
        {"title": "Pharmaceutical Research (PubMed)", "description": "Pharmacokinetic-pharmacodynamic modeling of ipamorelin in human volunteers (1999 Phase I clinical pharmacology study)", "url": "https://pubmed.ncbi.nlm.nih.gov/10350328/"},
        {"title": "European Journal of Anatomy", "description": "Three-week chronic in vivo ipamorelin treatment: no desensitization of GH release mechanisms (2002 animal study)", "url": "http://eurjanat.com/v1/pdf/2002/6-1-031.pdf"},
        {"title": "International Journal of Colorectal Disease (PubMed)", "description": "Prospective study of the ghrelin mimetic ipamorelin for the management of postoperative ileus (2014 Phase II clinical trial)", "url": "https://pubmed.ncbi.nlm.nih.gov/24557997/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to Give a Subcutaneous Injection (patient educational resource)", "url": "https://www.hopkinsarthritis.org/patient-education/how-to-give-a-subcutaneous-injection/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection: asepsis, preparation, and administration techniques", "url": "https://www.ncbi.nlm.nih.gov/books/NBK2652/"},
        {"title": "Pharmacologic Considerations (PMC)", "description": "Subcutaneous drug injection: review of pharmacologic considerations and site rotation practices", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7031388/"},
        {"title": "NIBSC (National Institute for Biological Standards)", "description": "Peptide Handling, Dissolution & Storage Guidelines", "url": "https://www.nibsc.org/"},
        {"title": "Bachem (Peptide Manufacturer)", "description": "Handling and Storage Guidelines for Peptides (technical best-practices)", "url": "https://www.bachem.com/"},
        {"title": "Creative Peptides", "description": "How Long Do Peptides Last? Peptide Stability & Shelf Life", "url": "https://www.creative-peptides.com/"},
        {"title": "Pure Lab Peptides", "description": "Ipamorelin 5 mg product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Supports increases in lean body mass and improvements in recovery through GH-mediated anabolic processes[1][2].",
        "Enhances fat metabolism and supports favorable body composition changes over time[1].",
        "High selectivity for GH release with minimal impact on other hormones (ACTH, cortisol, prolactin)[1][3].",
        "May support improved gastric motility and digestive function[6]."
    ]

    side_effects = [
        "Generally well tolerated with a low incidence of side effects at typical doses[3].",
        "Occasional mild injection-site reactions (redness, swelling) may occur.",
        "Very rare reports of water retention or increased hunger."
    ]

    important_notes = [
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[8].",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[7][8].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Ipamorelin has a short half-life (~1.5–2.5 hours)[4]; consistent daily timing maximizes effects."
    ]

    # Protocol Markdown
    protocol_md = """# Ipamorelin (5 mg Vial) Dosage Protocol

## Ipamorelin 5mg vial - Ipamorelin dosage protocol
### Quickstart Highlights
Ipamorelin is a synthetic pentapeptide that acts as a selective growth hormone secretagogue by mimicking ghrelin at the GH secretagogue receptor[1][2]. Its key advantage is high specificity for GH release without triggering ACTH or cortisol elevation, making it one of the safer GH secretagogues with minimal off-target hormonal effects[1][3]. This educational protocol presents a once-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Typical daily range**: 100–250 mcg once daily (gradual titration recommended).
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: 2–8 °C (35.6–46.4 °F) or freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within ~4 weeks.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg | 6 units (0.06 mL) |
| Weeks 3–4 | 150 mcg | 9 units (0.09 mL) |
| Weeks 5–8 | 200 mcg | 12 units (0.12 mL) |
| Weeks 9–12 | 250 mcg | 15 units (0.15 mL) |

**Frequency:** Inject once daily subcutaneously, ideally 30–60 minutes before bedtime on an empty stomach to synergize with natural nocturnal GH secretion[4][5]. For ≤10-unit (≤0.10 mL) administrations, consider 30- or 50-unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake vigorously).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (Ipamorelin, 5 mg each)**:
  * 8 weeks ≈ 2 vials
  * 12 weeks ≈ 4 vials
  * 16 weeks ≈ 5 vials
* **Insulin Syringes (U-100)**:
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
  * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
  * 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle
  * 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles
  * 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
  * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

<SupplierLinks
  peptide={{ name: "Ipamorelin 5mg vial - Ipamorelin dosage protocol", link: "https://purelabpeptides.com/product/ipamorelin-5-mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Stimulate endogenous growth hormone release to support anabolic processes related to muscle growth, fat metabolism, and tissue repair[1][2].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired), followed by a 2–4 week pause to resensitize receptors.
* **Dose Range:** 100–250 mcg daily with gradual titration; 200 mcg is a common middle-of-the-road dose.
* **Reconstitution:** 3.0 mL per 5 mg vial (~1.67 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized refrigerated or frozen; reconstituted refrigerated; use within ~4 weeks.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 100 mcg daily; increase by ~50 mcg every 1–2 weeks as tolerated.
* **Target:** 200–250 mcg daily by Weeks 5–12.
* **Frequency:** Once per day (subcutaneous), ideally 30–60 minutes before bedtime.
* **Cycle Length:** 8–12 weeks; optional extension to 16 weeks, followed by 2–4 week off-cycle.
* **Timing:** Evening bedtime dosing preferred; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at 2–8 °C (35.6–46.4 °F) for short-term or −20 °C (−4 °F) for long-term storage in dry, dark conditions[10][11].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within ~4 weeks with bacteriostatic water[12]. For longer storage, freeze aliquots at −20 °C (−4 °F) and avoid repeated freeze–thaw cycles[11].
* Allow vials to reach room temperature before opening to reduce condensation uptake[10].

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container[8].
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[7][8].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.
* Ipamorelin has a short half-life (~1.5–2.5 hours)[4]; consistent daily timing maximizes effects.

## How This Works
Ipamorelin binds to the growth hormone secretagogue receptor (GHSR-1a) and stimulates the pituitary gland to release endogenous growth hormone in a pulsatile manner[1][2]. Unlike earlier growth hormone releasing peptides, ipamorelin is highly selective and does not significantly stimulate ACTH, cortisol, or prolactin release at effective doses[1][3]. After subcutaneous injection, GH levels peak within approximately 40 minutes and return to baseline by 2–3 hours[4]. This short-acting pulsatile effect makes it suitable for once-daily administration to support physiological GH patterns. Animal studies have shown that even chronic daily exposure did not significantly desensitize GH release mechanisms[5], though cycling is recommended as a precautionary measure. Ipamorelin has also demonstrated pro-motility effects in the gastrointestinal tract via GHSR-1a receptors, with preclinical and clinical studies showing it can accelerate gastric emptying[6].

## Potential Benefits & Side Effects
*Observations from preclinical and clinical literature.*

### Potential Benefits:
* Supports increases in lean body mass and improvements in recovery through GH-mediated anabolic processes[1][2].
* Enhances fat metabolism and supports favorable body composition changes over time[1].
* High selectivity for GH release with minimal impact on other hormones (ACTH, cortisol, prolactin)[1][3].
* May support improved gastric motility and digestive function[6].

### Potential Side Effects:
* Generally well tolerated with a low incidence of side effects at typical doses[3].
* Occasional mild injection-site reactions (redness, swelling) may occur; very rare reports of water retention or increased hunger.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a balanced, protein-adequate diet to support muscle synthesis and recovery.
* Combine resistance training and cardiovascular exercise to maximize anabolic and metabolic benefits.
* Prioritize 7–9 hours of quality sleep nightly, as GH naturally peaks during deep sleep phases.
* Manage stress levels, as chronic stress and elevated cortisol can blunt GH response.
* Inject on an empty stomach (avoid food 2–3 hours before and 30–60 minutes after) to optimize GH release.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[7][8][9].*

1. Clean your hands and work on a clean surface.
2. Swab the vial’s rubber stopper and injection site with alcohol; allow to dry.
3. Draw the calculated dose into the insulin syringe, eliminating air bubbles.
4. Suitable SC injection areas include the abdomen (2 inches from navel), outer thighs, upper outer arms, or flank/hip area[7].
5. Pinch a fold of skin between thumb and forefinger; insert the needle at 45–90° into subcutaneous tissue[7][8].
6. Do not aspirate for subcutaneous injections; inject slowly and steadily[8].
7. After injection, release the pinched skin and withdraw the needle at the same angle.
8. Apply gentle pressure with a clean cotton or alcohol pad; do not rub vigorously.
9. Rotate sites systematically with each dose to prevent irritation or tissue damage[7][9].
10. Immediately dispose of the used syringe in a proper sharps container[8].

---
**Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    ipamorelin_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['dosage'] = "5 mg Vial"
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~1.67 mg/mL"
            p['typical_dose_range'] = "100–250 mcg daily"
            p['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: 2–8 °C or freeze at −20 °C; reconstituted: refrigerate at 2–8 °C, use within ~4 weeks."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "5 mg ÷ 3.0 mL = 1.67 mg/mL (1667 mcg/mL). 1 unit (0.01 mL) = 16.7 mcg. To find units: dose (mcg) ÷ 16.7 mcg/unit = units to draw."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Stimulate endogenous GH release for muscle growth, fat metabolism, and tissue repair[1][2]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks, followed by a 2–4 week pause."
            p['protocol_dose_range'] = "100–250 mcg daily with gradual titration."
            p['protocol_start_dose'] = "100 mcg daily; increase by ~50 mcg every 1–2 weeks."
            p['protocol_target_dose'] = "200–250 mcg daily by Weeks 5–12."
            p['storage_lyophilized'] = "Store at 2–8 °C (35.6–46.4 °F) or −20 °C (−4 °F) in dry, dark conditions[10][11]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within ~4 weeks. Protect from light."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "Ipamorelin binds to the GHSR-1a receptor and stimulates the pituitary gland to release endogenous GH in a pulsatile manner[1][2]. It is highly selective and does not significantly stimulate ACTH, cortisol, or prolactin[1][3]. Peak GH levels occur ~40 minutes after SC injection and return to baseline by 2–3 hours[4]."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Pair with a balanced, protein-adequate diet.\n\nCombine resistance and cardiovascular exercise.\n\nPrioritize 7–9 hours of sleep nightly.\n\nManage stress levels to avoid blunting GH response.\n\nInject on an empty stomach (2-3h after food, 30-60m before bed)."
            p['injection_technique'] = "Clean hands and work surface.\nSwab vial stopper and site with alcohol; let dry.\nDraw dose into insulin syringe, eliminating bubbles.\nInject SC into abdomen, thigh, arm, or flank/hip area[7].\nPinch skin and insert needle at 45–90° angle[7][8].\nInject slowly and steadily; withdraw needle at same angle.\nApply gentle pressure with pad; do not rub.\nRotate sites systematically and dispose of syringe in sharps container[8]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            ipamorelin_data = p
            break
    else:
        print("Ipamorelin 5mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated src/data/products.json")

    # Update SQLite
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        update_query = """
        UPDATE products SET
            description = ?,
            dosage = ?,
            bac_water_amount = ?,
            concentration = ?,
            typical_dose_range = ?,
            syringe_units_note = ?,
            storage_quick_note = ?,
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
            ipamorelin_data['description'],
            ipamorelin_data['dosage'],
            ipamorelin_data['bac_water_amount'],
            ipamorelin_data['concentration'],
            ipamorelin_data['typical_dose_range'],
            ipamorelin_data['syringe_units_note'],
            ipamorelin_data['storage_quick_note'],
            ipamorelin_data['dosing_phases'],
            ipamorelin_data['concentration_math'],
            ipamorelin_data['reconstitution_steps'],
            ipamorelin_data['supplies'],
            ipamorelin_data['protocol_goal'],
            ipamorelin_data['protocol_schedule'],
            ipamorelin_data['protocol_dose_range'],
            ipamorelin_data['protocol_start_dose'],
            ipamorelin_data['protocol_target_dose'],
            ipamorelin_data['storage_lyophilized'],
            ipamorelin_data['storage_reconstituted'],
            ipamorelin_data['important_notes'],
            ipamorelin_data['mechanism'],
            ipamorelin_data['benefits'],
            ipamorelin_data['side_effects'],
            ipamorelin_data['lifestyle_factors'],
            ipamorelin_data['injection_technique'],
            ipamorelin_data['references'],
            ipamorelin_data['protocol'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_ipamorelin_5mg()
