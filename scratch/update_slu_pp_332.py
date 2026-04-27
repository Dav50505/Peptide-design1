import json
import os

def update_product():
    json_path = 'src/data/products.json'
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find SLU-PP-332
    target_slug = 'slu-pp-332-5mg'
    p = next((x for x in products if x.get('slug') == target_slug), None)
    
    if not p:
        print(f"Product with slug {target_slug} not found.")
        return

    # Update fields
    p['category'] = "ERR Agonist"
    p['description'] = "SLU-PP-332 is a synthetic pan-agonist of estrogen-related receptors (ERRα/β/γ) studied exclusively in murine models for its ability to activate an aerobic-exercise gene program, enhance mitochondrial function, and improve endurance and cardiometabolic phenotypes. No human trials have been conducted as of November 2025. This educational protocol reflects published murine regimens."
    p['bac_water_amount'] = "3.0 mL"
    p['concentration'] = "~1.67 mg/mL"
    p['typical_dose_range'] = "1250–2500 mcg daily (murine)"
    p['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe."
    p['administration_route'] = "Intraperitoneal (published murine studies)"
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "1250 mcg daily", "volume": "37.5 units BID"},
        {"phase": "Weeks 3–8", "dose": "2500 mcg daily", "volume": "75 units BID"}
    ]
    p['dosing_phases'] = json.dumps(dosing_phases)
    
    p['concentration_math'] = "5 mg ÷ 3.0 mL = ~1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    recon_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]
    p['reconstitution_steps'] = json.dumps(recon_steps)
    
    supplies = [
        "Peptide Vials (SLU-PP-332, 5 mg each): 8 weeks ≈ 25 vials, 12 weeks ≈ 39 vials, 16 weeks ≈ 53 vials",
        "Insulin Syringes (U-100): 112 (8 weeks), 168 (12 weeks), 224 (16 weeks)",
        "Bacteriostatic Water (10 mL bottles): 8 bottles (8 weeks), 12 bottles (12 weeks), 16 bottles (16 weeks)",
        "Alcohol Swabs: 224 (8 weeks), 336 (12 weeks), 448 (16 weeks)"
    ]
    p['supplies'] = json.dumps(supplies)
    
    p['protocol_goal'] = "Activate aerobic-exercise gene program and enhance mitochondrial function (murine models)."
    p['protocol_schedule'] = "Twice daily intraperitoneal administration (murine-equivalent)."
    p['protocol_dose_range'] = "1250–2500 mcg daily."
    p['protocol_start_dose'] = "1250 mcg daily (divided BID)."
    p['protocol_target_dose'] = "2500 mcg daily (divided BID)."
    
    important_notes = [
        "No human trials have been conducted; all data is preclinical.",
        "Research use only; not for human consumption.",
        "Published route is intraperitoneal; subcutaneous is not validated.",
        "Rotate sites and use sterile technique."
    ]
    p['important_notes'] = json.dumps(important_notes)
    
    p['mechanism'] = "SLU-PP-332 is a synthetic small-molecule pan-agonist of the estrogen-related receptors (ERRα, ERRβ, and ERRγ). It acts as an 'exercise mimetic' by engaging metabolic pathways usually activated during physical training."
    
    benefits = [
        "Enhanced mitochondrial function",
        "Improved fatty-acid oxidation",
        "Increased endurance capacity in murine models"
    ]
    p['benefits'] = json.dumps(benefits)
    
    side_effects = [
        "Human safety unknown",
        "Potential for injection site irritation"
    ]
    p['side_effects'] = json.dumps(side_effects)
    
    references = [
        {"title": "ACS Chemical Biology (2023)", "description": "Synthetic ERR agonist and aerobic exercise response", "url": "View Source"},
        {"title": "JPET (2024)", "description": "ERR Agonist Alleviates Metabolic Syndrome", "url": "View Source"},
        {"title": "Circulation (2024)", "description": "ERR Agonists Ameliorate Heart Failure", "url": "View Source"},
        {"title": "Am J Pathol (2023)", "description": "ERR Agonism Reverses Mitochondrial Dysfunction", "url": "View Source"}
    ]
    p['references'] = json.dumps(references)
    
    protocol_md = """# SLU-PP-332 (5 mg Vial) Dosage Protocol

SLU-PP-332 is a synthetic pan-agonist of estrogen-related receptors (ERRα/β/γ) studied exclusively in murine models for its ability to activate an aerobic-exercise gene program, enhance mitochondrial function, and improve endurance and cardiometabolic phenotypes[1][2][3]. No human trials have been conducted as of November 2025. This educational protocol reflects published murine regimens using intraperitoneal administration.

### Quickstart Highlights
* **PRECLINICAL RESEARCH COMPOUND**: This compound has not been tested in humans.
* **Evidence Base**: Preclinical only—in vivo mouse studies with intraperitoneal dosing (25–50 mg/kg twice daily).
* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Murine dose range**: 1250–2500 mcg daily (for a 25 g mouse), administered in two divided doses.
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: −20 °C (−4 °F); reconstituted: 2–8 °C (35.6–46.4 °F).

---

## 1. Reconstitution & Concentration Math
Standardizing the concentration at **~1.67 mg/mL** ensures clear, consistent measurements on standard insulin syringes.

1. **Vial size**: 5 mg SLU-PP-332 (lyophilized powder).
2. **Diluent**: Add 3.0 mL bacteriostatic water.
3. **Resulting concentration**: ~1.67 mg/mL (approx. 16.7 mcg per unit on a U-100 syringe).

**Measurement Guide (U-100 Syringe)**:
* **1 unit (0.01 mL)** ≈ 16.7 mcg
* **37.5 units (0.375 mL)** = 625 mcg
* **75 units (0.75 mL)** = 1250 mcg

---

## 2. Murine-Equivalent Protocol (Educational)
This framework is based on published murine regimens and is for research purposes only.

| Phase | Daily Dose (mcg) | Per-Injection Dose (mcg) | Units per Injection (mL) |
| :--- | :--- | :--- | :--- |
| **Weeks 1–2** | 1250 mcg | 625 mcg | 37.5 units (0.375 mL) |
| **Weeks 3–8** | 2500 mcg | 1250 mcg | 75 units (0.75 mL) |

**Route & Frequency**: Published murine studies used intraperitoneal administration twice daily (25–50 mg/kg)[1][2][3]. Daily mcg values above are expressed for a 25 g mouse. No reputable sources support once-daily subcutaneous use for this compound.

---

## 3. Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

---

## 4. Supplies Needed
Based on an 8–16 week murine-equivalent protocol with twice-daily administration.

| Item | 8 Weeks | 12 Weeks | 16 Weeks |
| :--- | :--- | :--- | :--- |
| **SLU-PP-332 (5 mg)** | 25 vials | 39 vials | 53 vials |
| **Insulin Syringes** | 112 (2/day) | 168 (2/day) | 224 (2/day) |
| **Bac. Water (10 mL)** | 8 bottles | 12 bottles | 16 bottles |
| **Alcohol Swabs** | 224 (4/day) | 336 (4/day) | 448 (4/day) |

<SupplierLinks
  peptide={{ name: "SLU-PP-332 5mg vial - SLU-PP-332 dosage protocol", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

---

## 5. Storage Instructions
Proper storage preserves compound stability[6].

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.
* Allow vials to reach room temperature before opening to reduce condensation.
* Protect from light during storage and handling.

---

## 6. How This Works
SLU-PP-332 is a synthetic small-molecule pan-agonist of the estrogen-related receptors (ERRα, ERRβ, and ERRγ), with strongest activity at ERRα[1]. In murine studies, acute administration activated an aerobic-exercise transcriptional program, increased mitochondrial respiration and fatty-acid oxidation in skeletal muscle, and improved endurance capacity and cardiometabolic phenotypes[3]. The compound acts as an “exercise mimetic” by engaging metabolic pathways typically activated during physical training, without requiring the mechanical stress of actual exercise. However, all evidence to date is preclinical—no human trials have been conducted.

---

## 7. Preclinical Observations
Findings from murine studies only.

* **Metabolic effects**: Enhanced mitochondrial function, increased fatty-acid oxidation, improved glucose tolerance in diet-induced obese mice[2].
* **Cardiac benefits**: Ameliorated heart failure through enhanced cardiac fatty-acid metabolism and mitochondrial function in preclinical models[3].
* **Endurance enhancement**: Increased treadmill running capacity and muscle oxidative capacity in mice[1].
* **Renal effects**: Reversed mitochondrial dysfunction and inflammation in aging kidney models[4].
* **Human safety unknown**: No data on human tolerability, pharmacokinetics, or adverse effects exist.

---

## 8. Important Notes
* **No human data**: SLU-PP-332 has not been tested in human subjects; all evidence is from murine models.
* Use new sterile syringes for each administration; dispose in a sharps container.
* Rotate injection sites to reduce local irritation.
* Document administration times, doses, and any observations.
* **Research use only**: Not for human consumption.

---

## 9. References
1. **ACS Chemical Biology (2023)**. Synthetic ERRα/β/γ Agonist Induces an ERRα-Dependent Acute Aerobic Exercise Response and Enhances Exercise Capacity.
2. **Journal of Pharmacology and Experimental Therapeutics (2024)**. A Synthetic ERR Agonist Alleviates Metabolic Syndrome.
3. **Circulation (2024)**. Novel Pan-ERR Agonists Ameliorate Heart Failure Through Enhancing Cardiac Fatty Acid Metabolism and Mitochondrial Function.
4. **American Journal of Pathology (2023)**. Estrogen-Related Receptor Agonism Reverses Mitochondrial Dysfunction and Inflammation in the Aging Kidney.
5. **CDC (2024)**. Vaccine administration: Subcutaneous Injection (Job Aid).
6. **Advanced Drug Delivery Reviews (2023)**. Strategies for overcoming protein and peptide instability."""

    p['protocol'] = protocol_md

    # Save back to file
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully updated {target_slug} in {json_path}")

if __name__ == "__main__":
    update_product()
