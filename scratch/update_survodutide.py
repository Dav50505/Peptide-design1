import json
import os

def update_survodutide():
    json_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    target_slug = 'survodutide-10mg'
    p = next((x for x in products if x.get('slug') == target_slug), None)
    
    if not p:
        print(f"Slug {target_slug} not found")
        return

    p['description'] = "Survodutide (BI 456906) is an investigational dual GLP‑1/glucagon receptor agonist under development for obesity and metabolic liver disease[1][2]. In phase 2 trials, once‑weekly subcutaneous dosing (0.6–4.8 mg) produced dose‑dependent weight loss of 12.5–14.9% versus placebo over 46 weeks[1]. This educational protocol presents a once‑weekly subcutaneous titration approach using a practical dilution for clear insulin‑syringe measurements."
    p['bac_water_amount'] = "2.0 mL"
    p['concentration'] = "5 mg/mL"
    p['typical_dose_range'] = "0.6–6.0 mg once weekly"
    p['syringe_units_note'] = "At 5 mg/mL, 1 unit = 0.01 mL = 50 mcg on a U‑100 insulin syringe."
    p['storage_quick_note'] = "Lyophilized: freeze at ≤−20 °C (≤−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); protect from light."
    p['administration_route'] = "Subcutaneous injection once weekly"
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "0.6 mg", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 3–4", "dose": "1.2 mg", "volume": "24 units (0.24 mL)"},
        {"phase": "Weeks 5–6", "dose": "1.8 mg", "volume": "36 units (0.36 mL)"},
        {"phase": "Weeks 7–8", "dose": "2.4 mg", "volume": "48 units (0.48 mL)"},
        {"phase": "Weeks 9–10", "dose": "3.6 mg", "volume": "72 units (0.72 mL)"},
        {"phase": "Weeks 11–12", "dose": "4.8 mg", "volume": "96 units (0.96 mL)"},
        {"phase": "Week 13+", "dose": "6.0 mg", "volume": "120 units (1.20 mL)"}
    ]
    p['dosing_phases'] = json.dumps(dosing_phases)
    
    p['concentration_math'] = "10 mg ÷ 2.0 mL = 5 mg/mL (5000 mcg/mL). To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U‑100 syringe. 1 unit = 50 mcg."
    
    reconstitution_steps = [
        "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]
    p['reconstitution_steps'] = json.dumps(reconstitution_steps)
    
    supplies = [
        "Peptide Vials (Survodutide, 10 mg each): 8 weeks ≈ 2 vials (~17 mg total), 12 weeks ≈ 4 vials (~39 mg total), 16 weeks ≈ 7 vials (~63 mg total)",
        "Insulin Syringes (U‑100) or 1 mL Luer‑lock Syringes: Per week: 1 syringe (once weekly), 8 weeks: 8 syringes, 12 weeks: 12 syringes, 16 weeks: 16 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 2.0 mL per vial for reconstitution. 16 weeks (7 vials): 14 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each week. 16 weeks: 32 swabs → recommend 1 × 100-count box"
    ]
    p['supplies'] = json.dumps(supplies)
    
    p['protocol_goal'] = "Support metabolic improvement and weight management through dual GLP‑1/glucagon receptor activation[1][3]."
    p['protocol_schedule'] = "Weekly subcutaneous injections for 12–16 weeks (or longer as studied in phase 3 trials)."
    p['protocol_dose_range'] = "0.6–6.0 mg weekly with gradual titration over 10–12 weeks."
    p['protocol_start_dose'] = "0.6 mg weekly"
    p['protocol_target_dose'] = "4.8–6.0 mg weekly by weeks 11–13."
    
    p['storage_lyophilized'] = "Store at ≤−20 °C (≤−4 °F) in dry, dark conditions; minimize moisture exposure."
    p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); protect from light and avoid repeated freeze–thaw cycles. Allow vials to reach room temperature before opening to reduce condensation uptake."
    
    important_notes = [
        "Use new sterile syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document weekly dose, injection site, and any tolerability observations.",
        "For doses exceeding 100 units (1.0 mL), consider using a 1 mL Luer‑lock syringe or splitting into two injections."
    ]
    p['important_notes'] = json.dumps(important_notes)
    
    p['mechanism'] = "Survodutide is a dual agonist that activates both GLP‑1 and glucagon receptors[1]. The GLP‑1 component enhances satiety and improves glycemic control, while the glucagon component increases energy expenditure and promotes hepatic lipid oxidation[3]. This dual mechanism is hypothesized to provide additive or synergistic effects on body weight and liver fat beyond GLP‑1 agonism alone[4]."
    
    benefits = [
        "Dose‑dependent weight loss of 12.5–14.9% (vs placebo) over 46 weeks in phase 2 obesity trials[1].",
        "Improvements in liver‑related biomarkers in NAFLD/NASH populations[2].",
        "Meta‑analysis confirms consistent weight‑loss efficacy across multiple randomized controlled trials[5]."
    ]
    p['benefits'] = json.dumps(benefits)
    
    side_effects = [
        "Adverse effects are primarily gastrointestinal: nausea, vomiting, diarrhea, and constipation (most common during dose escalation)[1][2].",
        "Gradual titration helps mitigate GI tolerability issues."
    ]
    p['side_effects'] = json.dumps(side_effects)
    
    p['lifestyle_factors'] = "Pair with a balanced, protein‑forward diet tailored to energy needs; GLP‑1 agonists can reduce appetite significantly.\nCombine resistance training and aerobic activity to preserve lean mass during weight loss.\nStay well hydrated, especially if experiencing GI side effects.\nPrioritize sleep and stress management to support metabolic health and adherence."
    
    p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[7][8].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[7].\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10]."
    
    references = [
        {"title": "Lancet Diabetes & Endocrinology (2024)", "description": "Le Roux et al. Phase 2 trial of once‑weekly SC survodutide (0.6–4.8 mg) in obesity; dose‑dependent weight loss of 12.5–14.9%", "url": "#"},
        {"title": "Journal of Hepatology (2023)", "description": "Guo et al. Efficacy, tolerability, and pharmacokinetics of survodutide in NAFLD/NASH patients (cirrhosis cohort)", "url": "#"},
        {"title": "Obesity (Silver Spring) (2024)", "description": "Wharton et al. SYNCHRONIZE‑1 & 2 phase 3 trial design for survodutide in obesity", "url": "#"},
        {"title": "JACC: Heart Failure (2024)", "description": "Kosiborod et al. SYNCHRONIZE‑CVOT design: survodutide in patients at cardiovascular risk", "url": "#"},
        {"title": "Diabetology & Metabolic Syndrome (2024)", "description": "Wan et al. Meta‑analysis of survodutide weight‑loss efficacy across randomized controlled trials", "url": "#"},
        {"title": "Nature Reviews Endocrinology (2023)", "description": "GLP‑1/glucagon dual agonism: mechanistic overview and therapeutic potential", "url": "#"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site guidance; no aspiration required)", "url": "#"},
        {"title": "CDC (Subcut Injection PDF)", "description": "Technique diagram and site guidance for subcutaneous injections", "url": "#"},
        {"title": "MedlinePlus (NIH)", "description": "Giving an insulin injection: patient guide for subcutaneous technique", "url": "#"},
        {"title": "Veterans Affairs (2023)", "description": "Insulin injection: how to use and where to inject (injection sites, rotation guidance)", "url": "#"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "#"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "#"},
        {"title": "Pure Lab Peptides", "description": "Survodutide (10 mg) product page (quality and batch documentation)", "url": "#"}
    ]
    p['references'] = json.dumps(references)
    
    protocol_md = """# Survodutide (10 mg Vial) Dosage Protocol

Survodutide 10mg vial - Survodutide dosage protocol

## Quickstart Highlights
Survodutide (BI 456906) is an investigational dual GLP‑1/glucagon receptor agonist under development for obesity and metabolic liver disease[1][2]. In phase 2 trials, once‑weekly subcutaneous dosing (0.6–4.8 mg) produced dose‑dependent weight loss of 12.5–14.9% versus placebo over 46 weeks[1]. This educational protocol presents a once‑weekly subcutaneous titration approach using a practical dilution for clear insulin‑syringe measurements.

* **Reconstitute**: Add 2.0 mL bacteriostatic water \u2192 5 mg/mL (5000 mcg/mL) concentration.
* **Typical weekly range**: 0.6–6.0 mg once weekly (gradual titration over 10–12 weeks).
* **Easy measuring**: At 5 mg/mL, 1 unit = 0.01 mL = 50 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: freeze at \u2264\u221220 \u00b0C (\u2264\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); protect from light.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and weekly dosing*

### Standard / Gradual Titration (2 mL = 5 mg/mL)
Route & Frequency: Subcutaneous injection once weekly (all clinical trials used weekly dosing)[1][2].

| Week | Weekly Dose (mg) | Weekly Dose (mcg) | Units (mL) |
| :--- | :--- | :--- | :--- |
| Weeks 1\u20132 | 0.6 mg | 600 mcg | 12 units (0.12 mL) |
| Weeks 3\u20134 | 1.2 mg | 1200 mcg | 24 units (0.24 mL) |
| Weeks 5\u20136 | 1.8 mg | 1800 mcg | 36 units (0.36 mL) |
| Weeks 7\u20138 | 2.4 mg | 2400 mcg | 48 units (0.48 mL) |
| Weeks 9\u201310 | 3.6 mg | 3600 mcg | 72 units (0.72 mL) |
| Weeks 11\u201312 | 4.8 mg | 4800 mcg | 96 units (0.96 mL) |
| Week 13+ | 6.0 mg | 6000 mcg | 120 units (1.20 mL)* |

*Note: The 6.0 mg maintenance dose (120 units / 1.20 mL) exceeds a standard 100‑unit (1 mL) insulin syringe. Use a 1 mL or 3 mL Luer‑lock syringe with appropriate needle, or administer as two separate injections.

### Reconstitution Steps
1. Draw 2.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8\u201316 week weekly protocol with gradual titration.*

* **Peptide Vials (Survodutide, 10 mg each)**:
  * 8 weeks \u2248 2 vials (~17 mg total)
  * 12 weeks \u2248 4 vials (~39 mg total)
  * 16 weeks \u2248 7 vials (~63 mg total)
* **Insulin Syringes (U\u2011100) or 1 mL Luer\u2011lock Syringes**:
  * Per week: 1 syringe (once weekly)
  * 8 weeks: 8 syringes
  * 12 weeks: 12 syringes
  * 16 weeks: 16 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 2.0 mL per vial for reconstitution.
  * 8 weeks (2 vials): 4 mL \u2192 1 \u00d7 10 mL bottle
  * 12 weeks (4 vials): 8 mL \u2192 1 \u00d7 10 mL bottle
  * 16 weeks (7 vials): 14 mL \u2192 2 \u00d7 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each week.
  * Per week: 2 swabs
  * 8 weeks: 16 swabs
  * 12 weeks: 24 swabs
  * 16 weeks: 32 swabs \u2192 recommend 1 \u00d7 100\u2011count box

<SupplierLinks
  peptide={{ name: \"Survodutide 10mg vial - Survodutide dosage protocol\", link: \"#\" }}
  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"#\" }}
  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"#\" }}
  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"#\" }}
/>

## Protocol Overview
*Concise summary of the once\u2011weekly regimen.*

* **Goal:** Support metabolic improvement and weight management through dual GLP\u20111/glucagon receptor activation[1][3].
* **Schedule:** Weekly subcutaneous injections for 12\u201316 weeks (or longer as studied in phase 3 trials).
* **Dose Range:** 0.6\u20136.0 mg weekly with gradual titration over 10\u201312 weeks.
* **Reconstitution:** 2.0 mL per 10 mg vial (5 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; protect from light and avoid freeze\u2013thaw.

## Dosing Protocol
*Suggested weekly titration approach based on clinical trial designs[1][2].*

* **Start:** 0.6 mg weekly; increase by 0.6 mg every 2 weeks as tolerated.
* **Target:** 4.8\u20136.0 mg weekly by weeks 11\u201313.
* **Frequency:** Once per week (subcutaneous).
* **Cycle Length:** 12\u201316 weeks minimum; phase 3 trials extend to 48\u201372 weeks.
* **Timing:** Same day each week; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at \u2264\u221220 \u00b0C (\u2264\u22124 \u00b0F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted:** Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); protect from light and avoid repeated freeze\u2013thaw cycles.
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile syringes; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document weekly dose, injection site, and any tolerability observations.
* For doses exceeding 100 units (1.0 mL), consider using a 1 mL Luer\u2011lock syringe or splitting into two injections.

## How This Works
Survodutide is a dual agonist that activates both GLP\u20111 and glucagon receptors[1]. The GLP\u20111 component enhances satiety and improves glycemic control, while the glucagon component increases energy expenditure and promotes hepatic lipid oxidation[3]. This dual mechanism is hypothesized to provide additive or synergistic effects on body weight and liver fat beyond GLP\u20111 agonism alone[4]. In phase 2 trials, survodutide demonstrated substantial weight loss alongside improvements in liver enzyme markers[1][2].

## Potential Benefits & Side Effects
*Observations from clinical literature.*

* Dose\u2011dependent weight loss of 12.5\u201314.9% (vs placebo) over 46 weeks in phase 2 obesity trials[1].
* Improvements in liver\u2011related biomarkers in NAFLD/NASH populations[2].
* Meta\u2011analysis confirms consistent weight\u2011loss efficacy across multiple randomized controlled trials[5].
* Adverse effects are primarily gastrointestinal: nausea, vomiting, diarrhea, and constipation (most common during dose escalation)[1][2].
* Gradual titration helps mitigate GI tolerability issues.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a balanced, protein\u2011forward diet tailored to energy needs; GLP\u20111 agonists can reduce appetite significantly.
* Combine resistance training and aerobic activity to preserve lean mass during weight loss.
* Stay well hydrated, especially if experiencing GI side effects.
* Prioritize sleep and stress management to support metabolic health and adherence.

## Injection Technique
*General subcutaneous guidance from clinical best\u2011practice resources[9].*

1. Clean the vial stopper and skin with alcohol; allow to dry.
2. Pinch a skinfold; insert the needle at 45\u201390\u00b0 into subcutaneous tissue[7][8].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[7].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10].

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. Lancet Diabetes & Endocrinology (2024)  
**\u2014 Le Roux et al. Phase 2 trial of once\u2011weekly SC survodutide (0.6\u20134.8 mg) in obesity; dose\u2011dependent weight loss of 12.5\u201314.9%**  
[View Source](#)

2. Journal of Hepatology (2023)  
**\u2014 Guo et al. Efficacy, tolerability, and pharmacokinetics of survodutide in NAFLD/NASH patients (cirrhosis cohort)**  
[View Source](#)

3. Obesity (Silver Spring) (2024)  
**\u2014 Wharton et al. SYNCHRONIZE\u20111 & 2 phase 3 trial design for survodutide in obesity**  
[View Source](#)

4. JACC: Heart Failure (2024)  
**\u2014 Kosiborod et al. SYNCHRONIZE\u2011CVOT design: survodutide in patients at cardiovascular risk**  
[View Source](#)

5. Diabetology & Metabolic Syndrome (2024)  
**\u2014 Wan et al. Meta\u2011analysis of survodutide weight\u2011loss efficacy across randomized controlled trials**  
[View Source](#)

6. Nature Reviews Endocrinology (2023)  
**\u2014 GLP\u20111/glucagon dual agonism: mechanistic overview and therapeutic potential**  
[View Source](#)

7. CDC  
**\u2014 Vaccine administration: subcutaneous route (angle/site guidance; no aspiration required)**  
[View Source](#)

8. CDC (Subcut Injection PDF)  
**\u2014 Technique diagram and site guidance for subcutaneous injections**  
[View Source](#)

9. MedlinePlus (NIH)  
**\u2014 Giving an insulin injection: patient guide for subcutaneous technique**  
[View Source](#)

10. Veterans Affairs (2023)  
**\u2014 Insulin injection: how to use and where to inject (injection sites, rotation guidance)**  
[View Source](#)

11. NCBI Bookshelf  
**\u2014 Best practices for injection (asepsis, preparation, and administration)**  
[View Source](#)

12. Subcutaneous Drug Injection Review (PMC)  
**\u2014 Pharmacologic considerations of the subcutaneous route**  
[View Source](#)

13. Pure Lab Peptides  
**\u2014 Survodutide (10 mg) product page (quality and batch documentation)**  
[View Source](#)
"""
    p['protocol'] = protocol_md

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully updated {target_slug} in {json_path}")

if __name__ == "__main__":
    update_survodutide()
