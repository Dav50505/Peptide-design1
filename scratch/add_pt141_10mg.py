# -*- coding: utf-8 -*-
import json
import os

new_product = {
    "id": 118,
    "name": "PT-141",
    "slug": "pt-141-10mg",
    "category": "Sexual Health",
    "dosage": "10 mg vial",
    "price": None,
    "status": "active",
    "description": "PT-141 (bremelanotide) is a synthetic cyclic heptapeptide and non-selective melanocortin receptor agonist (MC3R/MC4R) derived as an active metabolite of Melanotan II. FDA-approved in 2019 for hypoactive sexual desire disorder (HSDD) in premenopausal women, bremelanotide enhances sexual desire by activating MC4R in brain reward and arousal pathways, increasing dopamine release in the nucleus accumbens and medial preoptic area. This educational protocol presents a once-daily subcutaneous approach with gradual titration using a practical dilution for clear insulin-syringe measurements.",
    "image_url": None,
    "vial_size": "10 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~3.33 mg/mL",
    "typical_dose_range": "500–1500 mcg",
    "syringe_units_note": "At ~3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.",
    "administration_route": "Subcutaneous, once daily",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–8", "dose": "500 mcg (0.5 mg)", "volume": "15 units (0.15 mL)"},
        {"phase": "Weeks 9–12", "dose": "1000 mcg (1.0 mg)", "volume": "30 units (0.30 mL)"},
        {"phase": "Weeks 13–16", "dose": "1500 mcg (1.5 mg)", "volume": "45 units (0.45 mL)"}
    ]),
    "concentration_math": "10 mg ÷ 3.0 mL ≈ 3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]),
    "supplies": json.dumps([
        "Peptide Vials (PT-141, 10 mg each): 8 weeks ≈ 3 vials; 12 weeks ≈ 6 vials; 16 weeks ≈ 10 vials",
        "Insulin Syringes (U-100): 1/day; 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle; 12 weeks (6 vials): 18 mL → 2 × 10 mL bottles; 16 weeks (10 vials): 30 mL → 3 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day); 8 weeks: 112 swabs → recommend 2 × 100-count boxes; 12 weeks: 168 swabs → recommend 2 × 100-count boxes; 16 weeks: 224 swabs → recommend 3 × 100-count boxes"
    ]),
    "protocol_goal": "Support sexual desire and arousal through central melanocortin receptor activation[3].",
    "protocol_schedule": "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).",
    "protocol_dose_range": "500–1500 mcg daily with gradual titration.",
    "protocol_start_dose": "500 mcg daily for the first 8 weeks to assess tolerance.",
    "protocol_target_dose": "1500 mcg daily during Weeks 13–16 if well tolerated.",
    "storage_lyophilized": "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[9].",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); use within approximately 30 days and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes (27–30G, 5/8-inch needle) for each injection; dispose in a sharps container[7].",
        "Rotate injection sites (abdomen, thighs) on different days to avoid lipodystrophy or irritation[6].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Nausea is the most common side effect and tends to be transient; flushing and headache may also occur[3].",
        "Document daily dose and site rotation to maintain consistency."
    ]),
    "mechanism": "Bremelanotide is a synthetic analog of α-melanocyte-stimulating hormone that acts as a non-selective melanocortin receptor agonist, predominantly targeting MC3R and MC4R[3]. In the central nervous system, MC4R activation enhances dopamine release in key brain reward and arousal regions including the nucleus accumbens and medial preoptic area, which increases sexual motivation and desire[3]. Unlike PDE5 inhibitors, bremelanotide does not directly affect the nitric oxide pathway; in men, its erectogenic effect is secondary to this central mechanism stimulating nitric oxide production in penile tissue[3]. Peripheral MC1R agonism accounts for side effects such as transient blood pressure elevation and skin hyperpigmentation (tanning)[3][5].",
    "benefits": json.dumps([
        "Clinical trials in premenopausal women with HSDD demonstrated significant improvements in sexual desire scores (FSFI-Desire) and reduced distress (FSDS-DAO) versus placebo[3]",
        "Early studies also suggest potential benefit in men, with intranasal PT-141 improving erectile responses and increasing arousal measures in women[1]",
        "Adverse effects are usually mild and transient: most commonly nausea (~40%), flushing, headache, and injection-site reactions[3][5]",
        "Transient increases in blood pressure have been reported; bremelanotide is not recommended for individuals with uncontrolled hypertension or cardiovascular disease[5][10]",
        "Skin darkening (hyperpigmentation) may occur with repeated use due to peripheral MC1R activation and is generally reversible[3]"
    ]),
    "side_effects": json.dumps([
        "Nausea (~40%), flushing, headache, and injection-site reactions",
        "Transient increases in blood pressure",
        "Skin darkening (hyperpigmentation)"
    ]),
    "lifestyle_factors": "Maintain a balanced diet and regular exercise routine to support overall hormonal health.\nPrioritize sleep quality, as poor sleep can negatively affect libido and hormonal balance.\nManage stress through mindfulness, therapy, or relaxation techniques, as chronic stress can suppress sexual desire.\nLimit alcohol consumption, which may dampen the effects of melanocortin receptor activation.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry[7].\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[7][8].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[7].\nRotate sites systematically (abdomen, thighs) to avoid lipohypertrophy[6][11].\nDiscard needles and syringes in a sharps container after one use[7].",
    "references": json.dumps([
        {"title": "ScienceDirect", "description": "Bremelanotide: pharmacology, toxicology, and therapeutic overview (active metabolite of Melanotan II)", "url": "https://www.sciencedirect.com/"},
        {"title": "FDA", "description": "Vyleesi (bremelanotide) prescribing information; approved 2019 for HSDD in premenopausal women", "url": "https://www.fda.gov/"},
        {"title": "PMC (2022)", "description": "Bremelanotide for treatment of female hypoactive sexual desire: mechanism, trials, and safety review", "url": "https://pmc.ncbi.nlm.nih.gov/"},
        {"title": "ResearchGate (2022)", "description": "Effect of bremelanotide on body weight of obese women: data from two phase 1 randomized controlled trials", "url": "https://www.researchgate.net/"},
        {"title": "Mayo Clinic", "description": "Bremelanotide (subcutaneous route): side effects, dosage, and precautions", "url": "https://www.mayoclinic.org/"},
        {"title": "MedlinePlus", "description": "Patient instructions for subcutaneous injections: site rotation and technique", "url": "https://medlineplus.gov/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle, site, and no-aspiration guidance)", "url": "https://www.cdc.gov/"},
        {"title": "CDC", "description": "Vaccine administration best practices: during the injection (technique diagram)", "url": "https://www.cdc.gov/"},
        {"title": "CDC", "description": "Storage and handling of immunobiologics: cold-chain and lyophilized product guidance", "url": "https://www.cdc.gov/"},
        {"title": "PMC (2019)", "description": "Bremelanotide: first approval (comprehensive drug profile including cardiovascular considerations)", "url": "https://pmc.ncbi.nlm.nih.gov/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides", "description": "PT-141 (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/pt-141/"},
        {"title": "Diamond LE et al., J Sex Med (2006)", "description": "Double-blind, placebo-controlled evaluation of intranasal bremelanotide (PT-141) in men with erectile dysfunction", "url": "https://pubmed.ncbi.nlm.nih.gov/16490021/"},
        {"title": "Diamond LE et al., J Sex Med (2006)", "description": "An effect on the subjective sexual response in premenopausal women with sexual arousal disorder by bremelanotide (PT-141)", "url": "https://pubmed.ncbi.nlm.nih.gov/16490022/"},
        {"title": "Molinoff PB et al., Ann N Y Acad Sci (2003)", "description": "PT-141: a melanocortin agonist for the treatment of sexual dysfunction (pharmacology and early clinical data)", "url": "https://pubmed.ncbi.nlm.nih.gov/12853303/"},
        {"title": "Kingsberg SA et al., Obstet Gynecol (2019)", "description": "Bremelanotide for the treatment of hypoactive sexual desire disorder: two randomized phase 3 trials (RECONNECT; SC vs IN development context)", "url": "https://pubmed.ncbi.nlm.nih.gov/31599840/"}
    ]),
    "protocol": """# PT-141 (10 mg Vial) Dosage Protocol

## Quickstart Highlights
PT-141 (bremelanotide) is a synthetic cyclic heptapeptide and non-selective melanocortin receptor agonist (MC3R/MC4R) derived as an active metabolite of Melanotan II[1]. FDA-approved in 2019 for hypoactive sexual desire disorder (HSDD) in premenopausal women[2], bremelanotide enhances sexual desire by activating MC4R in brain reward and arousal pathways, increasing dopamine release in the nucleus accumbens and medial preoptic area[3]. This educational protocol presents a once-daily subcutaneous approach with gradual titration using a practical dilution for clear insulin-syringe measurements.

* **Reconstitute:** Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range:** 500–1500 mcg once daily (gradual titration over 16 weeks).
* **Easy measuring:** At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.
* **Storage:** Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–8 | 500 mcg (0.5 mg) | 15 units (0.15 mL) |
| Weeks 9–12 | 1000 mcg (1.0 mg) | 30 units (0.30 mL) |
| Weeks 13–16 | 1500 mcg (1.5 mg) | 45 units (0.45 mL) |

**Route & Frequency:** Inject once daily subcutaneously (abdomen or thigh). The subcutaneous route provides approximately 100% bioavailability and is better tolerated than intranasal delivery[3]. The FDA-approved on-demand regimen uses 1.75 mg SC before intercourse (max 8 doses/month)[3]; however, daily protocols at 2.5 mg have been studied in obese women for appetite and weight reduction[4], suggesting daily use can be tolerated. This schedule uses a conservative titration starting below the FDA on-demand dose.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (PT-141, 10 mg each):**
  * 8 weeks (56 days × 500 mcg = 28 mg) ≈ 3 vials
  * 12 weeks (56 × 500 + 28 × 1000 = 56 mg) ≈ 6 vials
  * 16 weeks (56 × 500 + 28 × 1000 + 28 × 1500 = 98 mg) ≈ 10 vials
* **Insulin Syringes (U-100):**
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
  * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles):** Use ~3.0 mL per vial for reconstitution.
  * 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle
  * 12 weeks (6 vials): 18 mL → 2 × 10 mL bottles
  * 16 weeks (10 vials): 30 mL → 3 × 10 mL bottles
* **Alcohol Swabs:** One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes
  * 16 weeks: 224 swabs → recommend 3 × 100-count boxes

<SupplierLinks
  peptide={{ name: "PT 141 10mg vial - PT 141 dosage protocol", link: "https://purelabpeptides.com/product/pt-141-10mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Support sexual desire and arousal through central melanocortin receptor activation[3].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).
* **Dose Range:** 500–1500 mcg daily with gradual titration.
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 500 mcg daily for the first 8 weeks to assess tolerance.
* **Escalate:** Increase to 1000 mcg daily during Weeks 9–12.
* **Target:** 1500 mcg daily during Weeks 13–16 if well tolerated.
* **Frequency:** Once per day (subcutaneous).
* **Timing:** Any consistent time; rotate injection sites between abdomen and thighs.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[9].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within approximately 30 days and avoid freeze–thaw.
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes (27–30G, 5/8-inch needle) for each injection; dispose in a sharps container[7].
* Rotate injection sites (abdomen, thighs) on different days to avoid lipodystrophy or irritation[6].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Nausea is the most common side effect and tends to be transient; flushing and headache may also occur[3].
* Document daily dose and site rotation to maintain consistency.

## How This Works
Bremelanotide is a synthetic analog of α-melanocyte-stimulating hormone that acts as a non-selective melanocortin receptor agonist, predominantly targeting MC3R and MC4R[3]. In the central nervous system, MC4R activation enhances dopamine release in key brain reward and arousal regions including the nucleus accumbens and medial preoptic area, which increases sexual motivation and desire[3]. Unlike PDE5 inhibitors, bremelanotide does not directly affect the nitric oxide pathway; in men, its erectogenic effect is secondary to this central mechanism stimulating nitric oxide production in penile tissue[3]. Peripheral MC1R agonism accounts for side effects such as transient blood pressure elevation and skin hyperpigmentation (tanning)[3][5].

## Potential Benefits & Side Effects
*Observations from clinical trials and peer-reviewed literature.*

* Clinical trials in premenopausal women with HSDD demonstrated significant improvements in sexual desire scores (FSFI-Desire) and reduced distress (FSDS-DAO) versus placebo[3].
* Early studies also suggest potential benefit in men, with intranasal PT-141 improving erectile responses and increasing arousal measures in women[1].
* Adverse effects are usually mild and transient: most commonly nausea (~40%), flushing, headache, and injection-site reactions[3][5].
* Transient increases in blood pressure have been reported; bremelanotide is not recommended for individuals with uncontrolled hypertension or cardiovascular disease[5][10].
* Skin darkening (hyperpigmentation) may occur with repeated use due to peripheral MC1R activation and is generally reversible[3].

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Maintain a balanced diet and regular exercise routine to support overall hormonal health.
* Prioritize sleep quality, as poor sleep can negatively affect libido and hormonal balance.
* Manage stress through mindfulness, therapy, or relaxation techniques, as chronic stress can suppress sexual desire.
* Limit alcohol consumption, which may dampen the effects of melanocortin receptor activation.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[11].*

* Clean the vial stopper and skin with alcohol; allow to dry[7].
* Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[7][8].
* Do not aspirate for subcutaneous injections; inject slowly and steadily[7].
* Rotate sites systematically (abdomen, thighs) to avoid lipohypertrophy[6][11].
* Discard needles and syringes in a sharps container after one use[7].

## Intranasal (IN) Research Summary
*Bremelanotide was initially developed and studied via the intranasal route before the subcutaneous formulation was selected for FDA approval. The following bullets summarize reported findings from peer-reviewed literature. This section reports study data only and does not constitute a protocol or recommendation.*

* **Route studied:** Intranasal (IN) delivery via metered-dose nasal spray was the primary route in early-phase clinical trials of PT-141 for both male erectile dysfunction and female sexual arousal disorder (reported in studies)[14][15].
* **Male ED trials (human, RCT):** A double-blind, placebo-controlled, at-home study in men with erectile dysfunction evaluated intranasal bremelanotide at administered amounts of 7 mg and 20 mg via nasal spray. The study reported statistically significant improvements in erectile function versus placebo (reported in studies)[14].
* **Female arousal trials (human, RCT):** Intranasal bremelanotide was studied in premenopausal women with female sexual arousal disorder. Administered amounts of 20 mg IN were reported, with significant increases in subjective arousal and desire versus placebo (reported in studies)[15].
* **Bioavailability comparison:** The subcutaneous route demonstrated approximately 100% bioavailability, whereas intranasal bioavailability was substantially lower and more variable across subjects. This pharmacokinetic limitation contributed to the selection of subcutaneous injection for the approved Vyleesi product (reported in studies)[3][10].
* **Blood pressure concerns:** Intranasal administration was associated with more pronounced transient increases in blood pressure compared with subcutaneous delivery, which was a factor in the route switch during clinical development (reported in studies)[10][16].
* **Delivery form and device:** Studies used aqueous solution delivered via a metered-dose nasal spray pump. Specific device specifications (delivered volume per actuation) were not consistently reported across publications[14][15].
* **Nausea incidence:** Nausea was the most commonly reported adverse event with intranasal bremelanotide, occurring at higher rates with higher administered amounts. This side effect was also dose-limiting in some subjects (reported in studies)[3][16].
* **PK variability:** Inter-subject variability in Cmax and AUC was notably higher with the intranasal route than with subcutaneous injection, attributed to differences in nasal mucosal absorption, mucus clearance, and technique (reported in studies)[3][17].
* **Key limitation:** The intranasal route for bremelanotide was ultimately not pursued for regulatory approval due to the combination of lower and more variable bioavailability, higher incidence of blood pressure elevation, and less predictable pharmacokinetics compared with the subcutaneous route (reported in studies)[10][17].

## Nasal Spray Device Output & Conversion Math
*Important: Nasal spray pumps vary in delivered volume per actuation depending on manufacturer, model, and priming state. The mcg delivered per spray is entirely dependent on the specific device used. Always verify the delivered volume per actuation from the manufacturer’s specifications or by direct gravimetric measurement. This section provides a parameterized measurement framework only and does not suggest any particular administration regimen.*

### Parameterized Framework
**Inputs:**
* `concentration_mcg_per_mL` — peptide concentration after reconstitution (or convert: mg/mL × 1000 = mcg/mL)
* `pump_output_mL_per_actuation` — delivered volume per spray (from manufacturer specs or direct measurement)

**Output:**
* `amount_mcg_per_actuation = concentration_mcg_per_mL × pump_output_mL_per_actuation`

### Optional Volume Mapping (U-100 Convention)
If "units" are used as a volume shorthand (where 100 units = 1.0 mL on a U-100 scale):
* `pump_output_mL_per_actuation = units_per_actuation / 100`
* `amount_mcg_per_actuation = concentration_mcg_per_mL × (units_per_actuation / 100)`

### Nasal Actuation Calculation Table (Placeholders)
| Concentration (mcg/mL) | Pump Output (mL/actuation) | Amount per Actuation (mcg) | Actuations per mL | Total Actuations in Reconstituted Volume |
| :--- | :--- | :--- | :--- | :--- |
| [A] | [B] | [A] × [B] | 1 / [B] | [Recon. vol. mL] × (1 / [B]) |
| [C] | [D] | [C] × [D] | 1 / [D] | [Recon. vol. mL] × (1 / [D]) |

### Worked Examples (Placeholders Only)
* **Example 1 (mL-based pump):** If concentration = 3333 mcg/mL (i.e., 10 mg reconstituted in 3.0 mL) and pump output = 0.10 mL/actuation, then amount per actuation = 3333 × 0.10 = 333.3 mcg/spray. Actuations per mL = 1 / 0.10 = 10. Total actuations in 3.0 mL = 30.
* **Example 2 (units-based):** If concentration = 3333 mcg/mL and pump delivers 13 units/actuation, then pump output = 13 / 100 = 0.13 mL. Amount per actuation = 3333 × 0.13 = 433.3 mcg/spray. Actuations per mL = 1 / 0.13 ≈ 7.7. Total actuations in 3.0 mL ≈ 23.

*These examples use the PT-141 10 mg / 3.0 mL reconstitution concentration for illustrative math only. They do not represent recommended administered amounts. Device-specific calibration is essential.*

## Recommended Source
We recommend **Pure Lab Peptides** for high-purity PT-141 (10 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/pt-141-10mg/?wpam_id=14)

***

**Important Note:** This content is for educational purposes only and is not medical advice.
"""
}

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
with open(file_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

# Check for duplicate slug
existing_slugs = [p['slug'] for p in products]
if 'pt-141-10mg' in existing_slugs:
    print("WARNING: pt-141-10mg already exists! Aborting.")
    exit(1)

# Append the new product
products.append(new_product)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Successfully added {new_product['name']} (ID {new_product['id']}) to products.json")
print(f"Total products now: {len(products)}")
