import json
import os

def update_tb500_10mg():
    json_path = 'src/data/products.json'
    target_slug = 'tb-500-10mg'

    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Dosing phases
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "500 mcg", "volume": "15 units (0.15 mL)"},
        {"phase": "Weeks 3–4", "dose": "600 mcg", "volume": "18 units (0.18 mL)"},
        {"phase": "Weeks 5–8", "dose": "750 mcg", "volume": "23 units (0.23 mL)"},
        {"phase": "Weeks 9–12", "dose": "1000 mcg", "volume": "30 units (0.30 mL)"}
    ]

    # Reconstitution steps
    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label with date and concentration; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    # Supplies
    supplies = [
        "Peptide Vials (TB-500, 10 mg each): 8 weeks ≈ 4 vials, 12 weeks ≈ 7 vials, 16 weeks ≈ 10 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day."
    ]

    # Important notes
    important_notes = [
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and lipohypertrophy[9].",
        "Inject slowly; wait a few seconds before withdrawing the needle to prevent backflow.",
        "Document daily dose, injection site, and any observations to maintain consistency.",
        "Regulatory Note: TB-500 is banned by WADA for athletic use and is not FDA-approved for human administration[10]."
    ]

    # Benefits
    benefits = [
        "Supports accelerated wound healing and tissue repair through enhanced angiogenesis and cell migration[5][6].",
        "May reduce inflammation and fibrosis indirectly via thymosin pathways observed in animal models[11].",
        "Generally well tolerated in veterinary studies; occasional mild injection-site reactions (redness, tenderness) reported.",
        "Human safety data is limited; no large-scale clinical trials have been completed for TB-500 specifically[13]."
    ]

    # Side effects
    side_effects = [
        "Occasional mild injection-site reactions (redness, tenderness) reported in veterinary studies.",
        "Human safety data is limited; no large-scale clinical trials have been completed for TB-500 specifically[13]."
    ]

    # References
    references = [
        {"title": "FASEB Journal", "description": "Biological activities of thymosin β4 defined by active peptide sequences (TB-500 fragment identification)", "url": "https://faseb.onlinelibrary.wiley.com/"},
        {"title": "Journal of Chromatography A (PubMed)", "description": "Doping control analysis of TB-500 as synthetic thymosin β4 fragment in biological samples", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "WADA Scientific Research", "description": "Investigation of TB-500 metabolism, synthesis of metabolites, and detection limits", "url": "https://www.wada-ama.org/"},
        {"title": "Racing Medication & Testing Consortium", "description": "Thymosin β4 regulatory bulletin (TB-500 use in equine sports medicine)", "url": "https://rmtcnet.com/"},
        {"title": "Journal of Investigative Dermatology (PubMed)", "description": "Thymosin beta4 accelerates wound healing (preclinical wound healing model)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "FASEB Journal (PubMed)", "description": "Active site mapping of thymosin β4 fragments for angiogenesis and cell migration", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Verified Peptides Storage Guide", "description": "Lyophilized peptide storage best practices (temperature, humidity, light protection)", "url": "https://www.verifiedpeptides.com/"},
        {"title": "Empower Pharmacy", "description": "Bacteriostatic water injection guidelines (0.9% benzyl alcohol, multi-dose vial stability)", "url": "https://www.empowerpharmacy.com/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for subcutaneous injection (aseptic technique, site rotation)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK562214/"},
        {"title": "WADA Prohibited List", "description": "TB-500 classification as prohibited substance in competitive sports", "url": "https://www.wada-ama.org/en/prohibited-list"},
        {"title": "Journal of Investigative Dermatology", "description": "Thymosin β4 wound healing mechanisms (collagen deposition, angiogenesis, granulation tissue)", "url": "https://www.jidonline.org/"},
        {"title": "Journal of Chromatography B (PubMed)", "description": "Quantification of TB-500 metabolites and wound healing activity screening (prodrug hypothesis)", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "CenterWatch Clinical Trials", "description": "Clinical trial registry for thymosin β4 in acute myocardial infarction (no TB-500 specific trials)", "url": "https://www.centerwatch.com/"},
        {"title": "Nursing Journal (LWW)", "description": "How to administer subcutaneous injections (clinical technique guidelines)", "url": "https://journals.lww.com/nursing/"},
        {"title": "University of Michigan Health", "description": "Patient education guide for subcutaneous injection technique", "url": "https://www.uofmhealth.org/"},
        {"title": "Pure Lab Peptides", "description": "TB-500 (10 mg) product page (purity specifications and batch documentation)", "url": "https://purelabpeptides.com/product/tb-500-10mg/"}
    ]

    protocol_md = """# TB-500 (10 mg Vial) Dosage Protocol

TB 500 10mg vial - TB 500 dosage protocol

## Quickstart Highlights
TB‑500 is a synthetic peptide fragment corresponding to the active region of thymosin beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein involved in tissue repair and regeneration[1][2]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for accurate insulin‑syringe measurements in research settings.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 500–1000 mcg once daily (gradual titration recommended).
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: store at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Phase | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 500 mcg | 15 units (0.15 mL) |
| Weeks 3–4 | 600 mcg | 18 units (0.18 mL) |
| Weeks 5–8 | 750 mcg | 23 units (0.23 mL) |
| Weeks 9–12 | 1000 mcg | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously. This schedule uses the largest practical dilution (3.0 mL) to keep per‑injection units in a comfortable range for accurate measurement. Total weekly dose averages ~5 mg, consistent with research protocols[3][4].

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label with date and concentration; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. TB‑500 is not FDA‑approved for human use and is for research purposes only.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (TB‑500, 10 mg each)**:
    * 8 weeks ≈ 4 vials
    * 12 weeks ≈ 7 vials
    * 16 weeks ≈ 10 vials
* **Insulin Syringes (U‑100)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
    * 8 weeks (4 vials): 12 mL → 2 × 10 mL bottles
    * 12 weeks (7 vials): 21 mL → 3 × 10 mL bottles
    * 16 weeks (10 vials): 30 mL → 3 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes
    * 16 weeks: 224 swabs → recommend 3 × 100‑count boxes

<SupplierLinks
  peptide={{ name: "TB 500 10mg vial - TB 500 dosage protocol", link: "https://purelabpeptides.com/product/tb-500-10mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the once‑daily regimen.*

* **Goal**: Support tissue repair, wound healing, and angiogenesis through the active thymosin beta‑4 fragment mechanism[5][6].
* **Schedule**: Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if research goals require).
* **Dose Range**: 500–1000 mcg daily with gradual titration (~5 mg/week average).
* **Reconstitution**: 3.0 mL per 10 mg vial (~3.33 mg/mL) for accurate unit measurements.
* **Storage**: Lyophilized frozen; reconstituted refrigerated; avoid freeze–thaw cycles of reconstituted solution.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start**: 500 mcg daily; increase by ~100–150 mcg every 2 weeks as tolerated.
* **Target**: 750–1000 mcg daily by Weeks 5–12.
* **Frequency**: Once per day (subcutaneous).
* **Cycle Length**: 8–12 weeks; optional extension to 16 weeks based on research protocol.
* **Timing**: Any consistent time daily; rotate injection sites systematically.

## Storage Instructions
*Proper storage preserves peptide quality and activity.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[7].
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution as freezing can denature peptides.
* Allow vials to reach room temperature before opening to reduce condensation uptake.
* Use reconstituted vials within 28 days when stored with bacteriostatic water preservative[8].

## Important Notes
*Practical considerations for consistency and safety in research protocols.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and lipohypertrophy[9].
* Inject slowly; wait a few seconds before withdrawing the needle to prevent backflow.
* Document daily dose, injection site, and any observations to maintain consistency.
* **Regulatory Note**: TB‑500 is banned by WADA for athletic use and is not FDA‑approved for human administration[10].

## How This Works
TB‑500 represents the N‑terminal active fragment of thymosin beta‑4, specifically the heptapeptide sequence Ac‑LKKTETQ[1][2]. This region is responsible for the actin‑binding and cell‑migration properties of the full thymosin molecule. Preclinical studies demonstrate that TB‑500 promotes angiogenesis, accelerates wound healing, and supports tissue regeneration by upregulating cell motility and blood vessel formation[5][6]. Research in animal models shows enhanced collagen deposition and reduced healing time in injury sites treated with thymosin fragments[11]. Recent metabolic studies suggest TB‑500 may act as a prodrug, cleaving to an active pentapeptide metabolite that drives biological activity[12].

## Potential Benefits & Side Effects
*Observations from preclinical and veterinary literature.*

* Supports accelerated wound healing and tissue repair through enhanced angiogenesis and cell migration[5][6].
* May reduce inflammation and fibrosis indirectly via thymosin pathways observed in animal models[11].
* Generally well tolerated in veterinary studies; occasional mild injection‑site reactions (redness, tenderness) reported.
* Human safety data is limited; no large‑scale clinical trials have been completed for TB‑500 specifically[13].

## Lifestyle Factors
*Complementary strategies for optimal research outcomes.*

* Maintain adequate protein intake to support tissue repair and regeneration processes.
* Combine with appropriate physical activity; avoid overtraining during injury recovery phases.
* Prioritize sleep (7–9 hours) to maximize natural recovery and repair mechanisms.
* Manage stress levels through evidence‑based practices to support overall healing.

## Injection Technique
*General subcutaneous guidance from clinical best‑practice resources[14][15].*

1. Clean the vial stopper and skin with alcohol; allow to air dry completely.
2. Pinch a skinfold at the injection site; insert the needle at 45–90° into subcutaneous tissue[14].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[14].
4. Rotate sites systematically within approved areas (abdomen, thighs, upper arms) to avoid lipohypertrophy[9].
5. Wait 5–10 seconds after injection before withdrawing needle to prevent medication leakage.

## Recommended Source
We recommend **Pure Lab Peptides** for high‑purity TB‑500 (10 mg).

### Why Pure Lab Peptides?
* High‑purity peptides (≥99%) with third‑party testing and batch‑specific COAs.
* Consistent quality control and ISO‑aligned handling procedures.
* Reliable fulfillment with proper cold‑chain shipping to maintain peptide integrity.
* Transparent documentation for research compliance.

[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/tb-500-10mg/)

---
**Important Note**: This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. TB‑500 is not approved by the FDA for human use and is for research purposes only. TB‑500 is a prohibited substance in competitive sports under WADA regulations.

## References
1. **FASEB Journal** — Biological activities of thymosin β4 defined by active peptide sequences (TB‑500 fragment identification)
2. **Journal of Chromatography A (PubMed)** — Doping control analysis of TB‑500 as synthetic thymosin β4 fragment in biological samples
3. **WADA Scientific Research** — Investigation of TB‑500 metabolism, synthesis of metabolites, and detection limits
4. **Racing Medication & Testing Consortium** — Thymosin β4 regulatory bulletin (TB‑500 use in equine sports medicine)
5. **Journal of Investigative Dermatology (PubMed)** — Thymosin beta4 accelerates wound healing (preclinical wound healing model)
6. **FASEB Journal (PubMed)** — Active site mapping of thymosin β4 fragments for angiogenesis and cell migration
7. **Verified Peptides Storage Guide** — Lyophilized peptide storage best practices (temperature, humidity, light protection)
8. **Empower Pharmacy** — Bacteriostatic water injection guidelines (0.9% benzyl alcohol, multi‑dose vial stability)
9. **NCBI Bookshelf** — Best practices for subcutaneous injection (aseptic technique, site rotation)
10. **WADA Prohibited List** — TB‑500 classification as prohibited substance in competitive sports
11. **Journal of Investigative Dermatology** — Thymosin β4 wound healing mechanisms (collagen deposition, angiogenesis, granulation tissue)
12. **Journal of Chromatography B (PubMed)** — Quantification of TB‑500 metabolites and wound healing activity screening (prodrug hypothesis)
13. **CenterWatch Clinical Trials** — Clinical trial registry for thymosin β4 in acute myocardial infarction (no TB‑500 specific trials)
14. **Nursing Journal (LWW)** — How to administer subcutaneous injections (clinical technique guidelines)
15. **University of Michigan Health** — Patient education guide for subcutaneous injection technique
16. **Pure Lab Peptides** — TB‑500 (10 mg) product page (purity specifications and batch documentation)
"""

    found = False
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "TB‑500 is a synthetic peptide fragment corresponding to the active region of thymosin beta‑4 (Tβ4), a naturally occurring 43‑amino‑acid protein involved in tissue repair and regeneration. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for accurate insulin‑syringe measurements in research settings."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~3.33 mg/mL"
            p['typical_dose_range'] = "500–1000 mcg once daily (gradual titration recommended)"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: store at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution."
            p['administration_route'] = "Subcutaneous injection, once daily."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "10 mg ÷ 3.0 mL ≈ 3.33 mg/mL. To find volume: desired dose (mg) ÷ 3.33 mg/mL = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support tissue repair, wound healing, and angiogenesis through the active thymosin beta‑4 fragment mechanism[5][6]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if research goals require)."
            p['protocol_dose_range'] = "500–1000 mcg daily with gradual titration (~5 mg/week average)."
            p['protocol_start_dose'] = "500 mcg daily."
            p['protocol_target_dose'] = "750–1000 mcg daily by Weeks 5–12."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[7]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); do not freeze reconstituted solution as freezing can denature peptides[8]. Use within 28 days."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "TB-500 represents the N-terminal active fragment of thymosin beta-4, specifically the heptapeptide sequence Ac-LKKTETQ[1][2]. This region is responsible for the actin-binding and cell-migration properties of the full thymosin molecule. Preclinical studies demonstrate that TB-500 promotes angiogenesis, accelerates wound healing, and supports tissue regeneration by upregulating cell motility and blood vessel formation[5][6]. Research in animal models shows enhanced collagen deposition and reduced healing time in injury sites treated with thymosin fragments[11]. Recent metabolic studies suggest TB-500 may act as a prodrug, cleaving to an active pentapeptide metabolite that drives biological activity[12]."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Maintain adequate protein intake to support tissue repair and regeneration processes. Combine with appropriate physical activity; avoid overtraining during injury recovery phases. Prioritize sleep (7–9 hours) to maximize natural recovery and repair mechanisms. Manage stress levels through evidence-based practices to support overall healing."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to air dry completely. Pinch a skinfold at the injection site; insert the needle at 45–90° into subcutaneous tissue[14]. Do not aspirate for subcutaneous injections; inject slowly and steadily[14]. Rotate sites systematically within approved areas (abdomen, thighs, upper arms) to avoid lipohypertrophy[9]. Wait 5–10 seconds after injection before withdrawing needle to prevent medication leakage."
            p['references'] = json.dumps(references)
            p['protocol'] = protocol_md
            found = True
            break
    
    if not found:
        print(f"Error: {target_slug} not found")
        return

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully updated {target_slug} in {json_path}")

if __name__ == "__main__":
    update_tb500_10mg()
