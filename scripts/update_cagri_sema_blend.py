import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

# Helper to find/replace or insert
def upsert_product(new_product):
    # Standardize all existing fields to avoid missing metadata
    target_slug = 'cagrilintide-semaglutide-10mg-blend'
    template = next((p for p in products if p['slug'] == target_slug), products[0]).copy()
    for key in template:
        if key not in new_product:
            new_product[key] = template[key] if key != 'id' and key != 'slug' and key != 'name' else None

    for i, p in enumerate(products):
        if p['slug'] == new_product['slug']:
            # Preserve original ID if it already exists
            new_product['id'] = p['id']
            products[i] = new_product
            print(f"Updated product {new_product['slug']}")
            return
    # If not found, insert
    products.append(new_product)
    print(f"Added product {new_product['slug']}")

# Cagrilintide + Semaglutide (10 mg Blend)
cagri_sema_10mg = {
    "name": "Cagrilintide + Semaglutide",
    "slug": "cagrilintide-semaglutide-10mg-blend",
    "description": "Cagrilintide + Semaglutide is a dual‑agonist combination blending an amylin analog (cagrilintide) with a GLP‑1 receptor agonist (Semaglutide). Clinical trials demonstrate superior weight reduction versus either agent alone, with the combination targeting complementary satiety pathways[1][2]. This educational protocol presents a once‑weekly subcutaneous approach using a practical dilution for clear insulin‑syringe measurements.",
    "category": "Blend",
    "vial_size": "10 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "3.33 mg/mL total (1.67 mg/mL each peptide)",
    "typical_dose_range": "0.25–2.4 mg of each peptide once weekly",
    "syringe_units_note": "At 3.33 mg/mL total, 1 unit = 0.01 mL ≈ 16.7 mcg each peptide on a U‑100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C; after reconstitution, refrigerate at 2–8 °C; use within 30 days.",
    "administration_route": "Subcutaneous injection, once weekly.",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–4", "dose": "250 mcg (0.25 mg) each", "units": "15 units (0.15 mL)"},
        {"phase": "Weeks 5–8", "dose": "500 mcg (0.50 mg) each", "units": "30 units (0.30 mL)"},
        {"phase": "Weeks 9–12", "dose": "1000 mcg (1.0 mg) each", "units": "60 units (0.60 mL)"},
        {"phase": "Weeks 13–16", "dose": "1700 mcg (1.7 mg) each", "units": "102 units (1.02 mL)"},
        {"phase": "Week 17+", "dose": "2400 mcg (2.4 mg) each", "units": "144 units (1.44 mL)"}
    ]),
    "concentration_math": "10 mg total ÷ 3.0 mL = 3.33 mg/mL total (1.67 mg/mL each peptide). Per unit (U‑100 syringe): 3333 mcg/mL × 0.01 mL = 33.3 mcg total per unit (16.7 mcg each peptide).",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until fully dissolved (do not shake).",
        "Label with date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 30 days[7]."
    ]),
    "supplies": json.dumps([
        "Peptide Vials (Cagrilintide + Semaglutide, 10 mg blend each): 8 weeks ≈ 1 vial (~6 mg total used); 12 weeks ≈ 2 vials (~14 mg total used); 16 weeks ≈ 3 vials (~27.6 mg total used)",
        "Insulin Syringes (U-100): Per week: 1 syringe (once weekly); 8 weeks: 8 syringes; 12 weeks: 12 syringes; 16 weeks: 16 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (1 vial): 3 mL → 1 × 10 mL bottle; 12 weeks (2 vials): 6 mL → 1 × 10 mL bottle; 16 weeks (3 vials): 9 mL → 1 × 10 mL bottle",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each week. Per week: 2 swabs; 8 weeks: 16 swabs; 12 weeks: 24 swabs; 16 weeks: 32 swabs → recommend 1 × 100‑count box",
        "Sharps container — for safe disposal of used syringes"
    ]),
    "protocol_goal": "Support significant weight reduction through dual amylin + GLP‑1 receptor agonism[1][2].",
    "protocol_schedule": "Weekly subcutaneous injections for 16+ weeks (maintenance thereafter).",
    "protocol_dose_range": "0.25–2.4 mg each peptide weekly with gradual titration.",
    "protocol_start_dose": "0.25 mg each weekly for 4 weeks[3].",
    "protocol_target_dose": "2.4 mg each weekly by Week 17+[1].",
    "mechanism": "Cagrilintide is a long‑acting amylin analog that reduces appetite via central satiety pathways, while Semaglutide activates GLP‑1 receptors to enhance glucose‑dependent insulin secretion and suppress glucagon[4][5]. The combination leverages complementary mechanisms: amylin primarily delays gastric emptying and signals satiety through the area postrema, while GLP‑1 enhances pancreatic β‑cell function and central appetite suppression[1]. Clinical trials of the co‑administered regimen (CagriSema) show greater body‑weight reduction than either agent alone[2].",
    "benefits": json.dumps([
        "Weight reduction: Phase 2 trials report mean body‑weight loss of ~15–17% at 32 weeks with the combination, exceeding Semaglutide monotherapy[2].",
        "Glycemic control: In type 2 diabetes, HbA1c reductions were observed alongside weight loss[1].",
        "GI tolerability: Nausea, vomiting, and diarrhea are the most common adverse events; gradual titration minimizes severity[3].",
        "Injection‑site reactions: Mild and transient in clinical reports."
    ]),
    "side_effects": json.dumps([
        "Commonly reported: nausea, vomiting, diarrhea, and constipation.",
        "Injection‑site reactions: occasional mild redness or irritation at subcutaneous injection sites.",
        "Higher doses may increase GI side effects; titrate gradually[3]."
    ]),
    "lifestyle_factors": "Pair with a balanced, protein‑forward diet tailored to energy needs. Combine resistance training and aerobic activity to reinforce metabolic adaptations. Prioritize sleep and stress management to support adherence and recovery. Stay hydrated and eat slowly to reduce GI discomfort.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[8]. Do not aspirate for subcutaneous injections; inject slowly and steadily[9]. Rotate sites systematically (abdomen, thighs, upper arms) weekly to avoid lipohypertrophy[6]. For volumes exceeding 1 mL (e.g., 1.44 mL at maintenance dose), inject slowly over several seconds.",
    "references": json.dumps([
        {"title": "Lancet Diabetes Endocrinology (2024)", "description": "Efficacy and safety of co‑administered once‑weekly cagrilintide 2.4 mg with Semaglutide 2.4 mg in type 2 diabetes: phase 2 trial", "url": "View Source"},
        {"title": "Lancet (2021)", "description": "Safety, tolerability, pharmacokinetics, and pharmacodynamics of concomitant cagrilintide with Semaglutide 2.4 mg: phase 1b trial", "url": "View Source"},
        {"title": "Lancet (2021)", "description": "Once‑weekly cagrilintide for weight management: dose‑finding phase 2 trial in overweight/obesity", "url": "View Source"},
        {"title": "StatPearls (2025)", "description": "Semaglutide: pharmacology, indications, and clinical use overview", "url": "View Source"},
        {"title": "Cureus (2024)", "description": "Semaglutide: risks and benefits review (PMC)", "url": "View Source"},
        {"title": "WHO (2010)", "description": "Best practices for injection and related procedures (WHO toolkit)", "url": "View Source"},
        {"title": "Sigma‑Aldrich (2016)", "description": "Peptide Handling Guide: storage, reconstitution, and stability", "url": "View Source"},
        {"title": "LibreTexts (2020)", "description": "Intradermal and subcutaneous injections: clinical procedures", "url": "View Source"},
        {"title": "CDC (2024)", "description": "Vaccine administration: subcutaneous injection technique", "url": "View Source"},
        {"title": "PubMed (2024)", "description": "Cagrilintide‑Semaglutide in adults with overweight/obesity and type 2 diabetes", "url": "View Source"},
        {"title": "ScienceDirect (2024)", "description": "Efficacy and safety of CagriSema 2.4 mg + 2.4 mg in type 2 diabetes", "url": "View Source"},
        {"title": "PMC (2019)", "description": "Subcutaneous drug injection: pharmacologic review", "url": "View Source"},
        {"title": "Pure Lab Peptides", "description": "Cagrilintide + Semaglutide (10 mg Blend) product page", "url": "View Source"}
    ]),
    "protocol": """# Cagrilintide + Semaglutide (10 mg Blend) Dosage Protocol

Cagrilintide 5mg vial - Cagrilintide dosage protocol

## Quickstart Highlights
Cagrilintide + Semaglutide is a dual‑agonist combination blending an amylin analog (cagrilintide) with a GLP‑1 receptor agonist (Semaglutide). Clinical trials demonstrate superior weight reduction versus either agent alone, with the combination targeting complementary satiety pathways[1][2]. This educational protocol presents a once‑weekly subcutaneous approach using a practical dilution for clear insulin‑syringe measurements.

*   **Reconstitute**: Add 3.0 mL bacteriostatic water \u2192 ~3.33 mg/mL total (1.67 mg/mL each peptide).
*   **Typical weekly range**: 0.25–2.4 mg of each peptide once weekly (gradual titration over 16+ weeks).
*   **Easy measuring**: At 3.33 mg/mL total, 1 unit = 0.01 mL \u2248 16.7 mcg each peptide on a U‑100 insulin syringe.
*   **Storage**: Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 30 days; avoid freeze\u2013thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and weekly dosing*


### Standard / Gradual Titration (3 mL = ~3.33 mg/mL total)
Route: Subcutaneous injection. Frequency: Once weekly[1][3].

| Week/Phase | Dose per Peptide (mcg / mg) | Units (mL) |
| :--- | :--- | :--- |
| Weeks 1\u20134 | 250 mcg (0.25 mg) each | 15 units (0.15 mL) |
| Weeks 5\u20138 | 500 mcg (0.50 mg) each | 30 units (0.30 mL) |
| Weeks 9\u201312 | 1000 mcg (1.0 mg) each | 60 units (0.60 mL) |
| Weeks 13\u201316 | 1700 mcg (1.7 mg) each | 102 units (1.02 mL) |
| Week 17+ | 2400 mcg (2.4 mg) each | 144 units (1.44 mL) |

**Note:** Each dose delivers equivalent amounts of both cagrilintide and Semaglutide (e.g., 0.25 mg cagrilintide + 0.25 mg Semaglutide at Week 1). The 2.4 mg target mirrors clinical trial protocols[1][2].

### Reconstitution Math
*   **Vial contents**: 5 mg cagrilintide + 5 mg Semaglutide = 10 mg total blend
*   **Add**: 3.0 mL bacteriostatic water
*   **Concentration**: 10 mg \u00f7 3.0 mL = 3.33 mg/mL total (1.67 mg/mL each peptide)
*   **Per unit (U\u2011100 syringe)**: 3333 mcg/mL \u00d7 0.01 mL = 33.3 mcg total per unit (16.7 mcg each peptide)

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until fully dissolved (do not shake).
4. Label with date and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light; use within 30 days[7].

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.


## Supplies Needed
*Plan based on an 8\u201316 week weekly protocol with gradual titration.*

*   **Peptide Vials (Cagrilintide + Semaglutide, 10 mg blend each)**:
    *   8 weeks \u2248 1 vial (~6 mg total used)
    *   12 weeks \u2248 2 vials (~14 mg total used)
    *   16 weeks \u2248 3 vials (~27.6 mg total used)
*   **Insulin Syringes (U-100)**:
    *   Per week: 1 syringe (once weekly)
    *   8 weeks: 8 syringes
    *   12 weeks: 12 syringes
    *   16 weeks: 16 syringes
*   **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
    *   8 weeks (1 vial): 3 mL \u2192 1 \u00d7 10 mL bottle
    *   12 weeks (2 vials): 6 mL \u2192 1 \u00d7 10 mL bottle
    *   16 weeks (3 vials): 9 mL \u2192 1 \u00d7 10 mL bottle
*   **Alcohol Swabs**: One for the vial stopper + one for the injection site each week.
    *   Per week: 2 swabs
    *   8 weeks: 16 swabs
    *   12 weeks: 24 swabs
    *   16 weeks: 32 swabs \u2192 recommend 1 \u00d7 100\u2011count box

<SupplierLinks
  peptide={{ name: "Cagrilintide + Semaglutide (10 mg Blend) product page", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>


## Protocol Overview
*Concise summary of the once\u2011weekly regimen.*

*   **Goal**: Support significant weight reduction through dual amylin + GLP\u20111 receptor agonism[1][2].
*   **Schedule**: Weekly subcutaneous injections for 16+ weeks (maintenance thereafter).
*   **Dose Range**: 0.25\u20132.4 mg each peptide weekly with gradual titration.
*   **Reconstitution**: 3.0 mL per 10 mg vial (~3.33 mg/mL total) for accurate unit measurements.
*   **Storage**: Lyophilized frozen; reconstituted refrigerated; use within 30 days.

## Dosing Protocol
*Suggested weekly titration approach.*

*   **Start**: 0.25 mg each weekly for 4 weeks[3].
*   **Escalate**: Increase stepwise every 4 weeks (0.5 \u2192 1.0 \u2192 1.7 \u2192 2.4 mg each).
*   **Target**: 2.4 mg each weekly by Week 17+[1].
*   **Frequency**: Once per week (subcutaneous), same day each week.
*   **Timing**: Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality[7].*

*   **Lyophilized**: Store at \u221220 \u00b0C (\u22124 \u00b0F) in dry, dark conditions; minimize moisture exposure.
*   **Reconstituted**: Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 30 days and avoid freeze\u2013thaw.
*   Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

*   Use new sterile insulin syringes; dispose in a sharps container.
*   Rotate injection sites (abdomen, thighs, upper arms) weekly to reduce local irritation[6].
*   Inject slowly; wait a few seconds before withdrawing the needle.
*   Document weekly dose and site rotation to maintain consistency.
*   Higher doses may increase GI side effects (nausea, reduced appetite); titrate gradually[3].

## How This Works
Cagrilintide is a long\u2011acting amylin analog that reduces appetite via central satiety pathways, while Semaglutide activates GLP\u20111 receptors to enhance glucose\u2011dependent insulin secretion and suppress glucagon[4][5]. The combination leverages complementary mechanisms: amylin primarily delays gastric emptying and signals satiety through the area postrema, while GLP\u20111 enhances pancreatic \u03b2\u2011cell function and central appetite suppression[1]. Clinical trials of the co\u2011administered regimen (CagriSema) show greater body\u2011weight reduction than either agent alone[2].


## Potential Benefits & Side Effects
*Observations from clinical literature.*

*   **Weight reduction**: Phase 2 trials report mean body\u2011weight loss of ~15\u201317% at 32 weeks with the combination, exceeding Semaglutide monotherapy[2].
*   **Glycemic control**: In type 2 diabetes, HbA1c reductions were observed alongside weight loss[1].
*   **GI tolerability**: Nausea, vomiting, and diarrhea are the most common adverse events; gradual titration minimizes severity[3].
*   **Injection\u2011site reactions**: Mild and transient in clinical reports.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

*   Pair with a balanced, protein\u2011forward diet tailored to energy needs.
*   Combine resistance training and aerobic activity to reinforce metabolic adaptations.
*   Prioritize sleep and stress management to support adherence and recovery.
*   Stay hydrated and eat slowly to reduce GI discomfort.

## Injection Technique
*General subcutaneous guidance from clinical best\u2011practice resources[8][9].*

1.  Clean the vial stopper and skin with alcohol; allow to dry.
2.  Pinch a skinfold; insert the needle at 45\u201390\u00b0 into subcutaneous tissue[8].
3.  Do not aspirate for subcutaneous injections; inject slowly and steadily[9].
4.  Rotate sites systematically (abdomen, thighs, upper arms) weekly to avoid lipohypertrophy[6].
5.  For volumes exceeding 1 mL (e.g., 1.44 mL at maintenance dose), inject slowly over several seconds.

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.


## References

1.  **Lancet Diabetes Endocrinology (2024)**  
    \u2014 Efficacy and safety of co\u2011administered once\u2011weekly cagrilintide 2.4 mg with Semaglutide 2.4 mg in type 2 diabetes: phase 2 trial  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

2.  **Lancet (2021)**  
    \u2014 Safety, tolerability, pharmacokinetics, and pharmacodynamics of concomitant cagrilintide with Semaglutide 2.4 mg: phase 1b trial  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

3.  **Lancet (2021)**  
    \u2014 Once\u2011weekly cagrilintide for weight management: dose\u2011finding phase 2 trial in overweight/obesity  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

4.  **StatPearls (2025)**  
    \u2014 Semaglutide: pharmacology, indications, and clinical use overview  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

5.  **Cureus (2024)**  
    \u2014 Semaglutide: risks and benefits review (PMC)  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

6.  **WHO (2010)**  
    \u2014 Best practices for injection and related procedures (WHO toolkit)  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

7.  **Sigma\u2011Aldrich (2016)**  
    \u2014 Peptide Handling Guide: storage, reconstitution, and stability  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

8.  **LibreTexts (2020)**  
    \u2014 Intradermal and subcutaneous injections: clinical procedures  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

9.  **CDC (2024)**  
    \u2014 Vaccine administration: subcutaneous injection technique  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

10. **PubMed (2024)**  
    \u2014 Cagrilintide\u2011Semaglutide in adults with overweight/obesity and type 2 diabetes  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

11. **ScienceDirect (2024)**  
    \u2014 Efficacy and safety of CagriSema 2.4 mg + 2.4 mg in type 2 diabetes  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

12. **PMC (2019)**  
    \u2014 Subcutaneous drug injection: pharmacologic review  
    [View Source](https://pubmed.ncbi.nlm.nih.gov/)

13. **Pure Lab Peptides**  
    \u2014 Cagrilintide + Semaglutide (10 mg Blend) product page  
    [View Source](https://purelabpeptides.com/)
"""
}

upsert_product(cagri_sema_10mg)

with open(filepath, 'w') as f:
    json.dump(products, f, indent=2)

print("Product Cagrilintide + Semaglutide (10 mg blend) updated successfully.")
