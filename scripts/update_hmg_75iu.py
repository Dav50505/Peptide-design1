import json
import sqlite3
import os

def update_hmg_75iu():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'hmg-75-iu'

    # New data from user
    description = "Human Menopausal Gonadotropin (HMG) is a purified gonadotropin preparation containing equal amounts of follicle-stimulating hormone (FSH) and luteinizing hormone (LH) activity[1][2]. In males, HMG is used alongside hCG to stimulate spermatogenesis in cases of hypogonadotropic hypogonadism or infertility[3][4]. This educational protocol presents a thrice-weekly subcutaneous approach for male fertility support."
    
    dosing_phases = [
        {"phase": "Weeks 1–12", "dose": "75 IU (0.15 mg)", "volume": "3.0 mL (300 units)"},
        {"phase": "Weeks 13–16 (optional extension)", "dose": "75 IU (0.15 mg)", "volume": "3.0 mL (300 units)"}
    ]
    
    supplies = [
        "Peptide Vials (HMG, 75 IU / 0.15 mg each): 12 weeks ≈ 36 vials (3 per week × 12 weeks); 16 weeks ≈ 48 vials (3 per week × 16 weeks)",
        "Syringes (3 mL): Per week: 3 syringes (one per injection); 12 weeks: 36 syringes; 16 weeks: 48 syringes. Note: If using 1 mL insulin syringes, multiply counts by 3.",
        "Bacteriostatic Water (30 mL bottles): Use 3.0 mL per vial for reconstitution. 12 weeks (36 vials): 108 mL → 4 × 30 mL bottles; 16 weeks (48 vials): 144 mL → 5 × 30 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for each injection site. Per week: 6 swabs (2 per injection day); 12–16 weeks: recommend 1 × 100-count box"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile 3 mL syringe.",
        "Inject slowly down the vial wall to avoid foaming.",
        "Gently swirl or roll the vial until fully dissolved (do not shake).",
        "Label with date and time; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "For optimal potency, use reconstituted solution promptly or within a few days[9]."
    ]

    references = [
        {"title": "Metrovan Urology – hMG (Menotropin) Overview", "description": "hMG composition: 1:1 blend of FSH and LH derived from postmenopausal urine", "url": "https://metrovanurology.com/sites/default/files/hMG%20Instruction%20Sheet.pdf"},
        {"title": "Menopur® (Menotropins) Product Monograph", "description": "Human menopausal gonadotropin for subcutaneous administration; 75 IU FSH + 75 IU LH", "url": "https://www.ferring.ca/media/1084/menopur-pm-en.pdf"},
        {"title": "ASRM Practice Committee 2020 – Gonadotropin Use for Ovulation Induction", "description": "Clinical guidance on gonadotropin therapy; low-dose protocols (37.5–75 IU)", "url": "https://www.asrm.org/practice-guidance/practice-committee-documents/"},
        {"title": "ASRM Patient Fact Sheet – Medications for Inducing Ovulation", "description": "Typical gonadotropin protocols and monitoring requirements", "url": "https://www.reproductivefacts.org/news-and-publications/patient-fact-sheets-and-booklets/"},
        {"title": "Metrovan Urology – Hormones and Male Infertility Treatment", "description": "hMG added at 75–150 IU three times weekly if hCG alone insufficient", "url": "https://metrovanurology.com/surgical-services/male-infertility/treatments"},
        {"title": "Metrovan Urology – Combined hCG and hMG Therapy", "description": "hCG given 2–3 times weekly; hMG provides FSH activity to stimulate sperm production", "url": "https://metrovanurology.com/"},
        {"title": "International Journal of Reproductive BioMedicine (2014)", "description": "Randomized trial: HMG 75 IU subcutaneously three times weekly significantly improved sperm parameters", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4248154/"},
        {"title": "Menopur® Monograph – Administration and Reconstitution", "description": "Subcutaneous administration and reconstitution guidance", "url": "https://www.ferring.ca/"},
        {"title": "Menopur® Monograph – Stability and Storage", "description": "Stability data for lyophilized and reconstituted menotropin", "url": "https://www.ferring.ca/"},
        {"title": "MedlinePlus – Subcutaneous Injection Instructions", "description": "Technique for SC injections including site selection and rotation", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "MedlinePlus – Injection Site Rotation", "description": "Maintaining skin health by alternating injection sites", "url": "https://medlineplus.gov/ency/patientinstructions/000216.htm"},
        {"title": "Reproductive Medicine and Biology (2018) – Gonadotropin Therapy for Male Infertility", "description": "Review of hCG and hMG combination therapy for hypogonadotropic hypogonadism", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6135835/"},
        {"title": "Pure Lab Peptides", "description": "HMG 75 IU product page with quality documentation and batch testing information", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Stimulates spermatogenesis in men with hypogonadotropic hypogonadism or secondary infertility[3][4].",
        "Improves sperm motility, morphology, and concentration when combined with hCG therapy[7][12].",
        "Significantly increases pregnancy rates in couples undergoing fertility treatment[7].",
        "Supports normal testicular function and hormone production[5][6]."
    ]

    side_effects = [
        "Injection site reactions (redness, swelling, mild pain)[8].",
        "Headache, fatigue, or mood changes (uncommon).",
        "Gynecomastia (breast tissue development) due to hormonal stimulation.",
        "Overstimulation effects if dosing is excessive (rare in males with proper monitoring).",
        "Allergic reactions (rare); discontinue if hypersensitivity occurs."
    ]

    important_notes = [
        "HMG therapy typically requires concurrent hCG administration for optimal results in males[5][6].",
        "Use new sterile syringes for each injection; dispose in a sharps container[10].",
        "Rotate injection sites (abdomen, thighs, upper arms) at least 1 inch apart to prevent lipohypertrophy or irritation[11].",
        "The 3.0 mL injection volume may require splitting into multiple smaller injections or using larger-capacity syringes.",
        "Monitor semen parameters and hormone levels throughout therapy to assess response.",
        "Clinical response typically requires at least 12 weeks; spermatogenesis may take 3–6 months to fully develop[7]."
    ]

    # Protocol Markdown
    protocol_md = """# HMG (0.15 mg / 75 IU Vial) Dosage Protocol

## HMG 75iu vial - HMG dosage protocol
### Quickstart Highlights
Human Menopausal Gonadotropin (HMG) is a purified gonadotropin preparation containing equal amounts of follicle-stimulating hormone (FSH) and luteinizing hormone (LH) activity[1][2]. In males, HMG is used alongside hCG to stimulate spermatogenesis in cases of hypogonadotropic hypogonadism or infertility[3][4]. This educational protocol presents a thrice-weekly subcutaneous approach for male fertility support.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → 25 IU/mL concentration.
* **Typical protocol**: 75 IU three times weekly for 12–16 weeks, usually combined with hCG therapy.
* **Volume consideration**: Each 75 IU dose = 3.0 mL, requiring a 3 mL syringe or multiple 1 mL injections.
* **Storage**: Lyophilized: refrigerate at 2–8 °C (35.6–46.4 °F); after reconstitution, use promptly or refrigerate and use within a few days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and thrice-weekly dosing*

### Male Fertility Protocol (3 mL = 25 IU/mL)
| Week/Phase | Dose per Injection | Volume per Injection |
| :--- | :--- | :--- |
| Weeks 1–12 | 75 IU (0.15 mg) | 3.0 mL (300 units) |
| Weeks 13–16 (optional extension) | 75 IU (0.15 mg) | 3.0 mL (300 units) |

**Frequency:** Inject three times per week subcutaneously (for example, Monday, Wednesday, and Friday)[3][4]. HMG therapy is typically combined with hCG injections to maximize testosterone production and spermatogenesis[5][6].

**Important Volume Note:** Each full 75 IU dose requires 3.0 mL, which exceeds standard 1 mL insulin syringe capacity. Options include:
* Use a 3 mL syringe (preferred for single injection)
* Split dose into three 1 mL injections at different sites (1 mL = 25 IU each)
* Consider smaller reconstitution volume (1 mL) per manufacturer guidance for reduced injection volume[8]

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile 3 mL syringe.
2. Inject slowly down the vial wall to avoid foaming.
3. Gently swirl or roll the vial until fully dissolved (do not shake).
4. Label with date and time; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. For optimal potency, use reconstituted solution promptly or within a few days[9].

> **Important:** This guide is for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. For research use only.

## Supplies Needed
*Plan based on a 12–16 week male fertility protocol with thrice-weekly administration.*

* **Peptide Vials (HMG, 75 IU / 0.15 mg each)**:
  * 12 weeks ≈ 36 vials (3 per week × 12 weeks)
  * 16 weeks ≈ 48 vials (3 per week × 16 weeks)
* **Syringes (3 mL)**:
  * Per week: 3 syringes (one per injection)
  * 12 weeks: 36 syringes
  * 16 weeks: 48 syringes
  * *Note: If using 1 mL insulin syringes, multiply counts by 3 for split-dose administration.*
* **Bacteriostatic Water (30 mL bottles)**: Use 3.0 mL per vial for reconstitution.
  * 12 weeks (36 vials): 108 mL → 4 × 30 mL bottles
  * 16 weeks (48 vials): 144 mL → 5 × 30 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for each injection site.
  * Per week: 6 swabs (2 per injection day)
  * 12 weeks: 72 swabs → recommend 1 × 100-count box
  * 16 weeks: 96 swabs → recommend 1 × 100-count box

<SupplierLinks
  peptide={{ name: "HMG 75iu vial - HMG dosage protocol", link: "https://purelabpeptides.com/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://purelabpeptides.com/" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://purelabpeptides.com/" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://purelabpeptides.com/" }}
/>

## Protocol Overview
*Concise summary of the thrice-weekly male fertility regimen.*

* **Goal:** Stimulate spermatogenesis in males with hypogonadotropic hypogonadism or infertility[3][4].
* **Schedule:** Subcutaneous injections three times weekly for minimum 12 weeks (extend to 16 weeks if needed)[7].
* **Dose:** 75 IU (0.15 mg) per injection, typically combined with hCG therapy[5][6].
* **Reconstitution:** 3.0 mL per 75 IU vial (25 IU/mL) for calculation convenience.
* **Storage:** Lyophilized refrigerated; reconstituted solution used promptly or within days when refrigerated.

## Dosing Protocol
*Standard male fertility support approach.*

* **Dose:** 75 IU three times per week (e.g., Monday, Wednesday, Friday).
* **Combination Therapy:** Usually administered alongside hCG (2–3 times weekly) to support testosterone and maximize spermatogenesis[5][6].
* **Cycle Length:** Minimum 12 weeks; may extend to 16 weeks based on response[7].
* **Route:** Subcutaneous injection into fatty tissue (abdomen, thigh, or upper arm)[8].
* **Timing:** Maintain consistent injection days; rotate sites with each injection.

## Storage Instructions
*Proper storage maintains HMG stability and potency.*

* **Lyophilized (unopened):** Store at 2–8 °C (35.6–46.4 °F) away from light; stable at controlled room temperature up to 25 °C (77 °F)[9].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); for best potency use promptly (official guidance recommends immediate use with plain diluent)[9].
  * *With bacteriostatic water, reconstituted solution may be refrigerated and used within a few days.*
* **Protect from light** at all times; discard any unused solution if not used within recommended timeframe.

## Important Notes
*Practical considerations for safe and effective administration.*

* HMG therapy typically requires concurrent hCG administration for optimal results in males[5][6].
* Use new sterile syringes for each injection; dispose in a sharps container[10].
* Rotate injection sites (abdomen, thighs, upper arms) at least 1 inch apart to prevent lipohypertrophy or irritation[11].
* The 3.0 mL injection volume may require splitting into multiple smaller injections or using larger-capacity syringes.
* Monitor semen parameters and hormone levels throughout therapy to assess response.
* Clinical response typically requires at least 12 weeks; spermatogenesis may take 3–6 months to fully develop[7].

## How This Works
HMG provides both FSH and LH activity in a 1:1 ratio, derived from purified human menopausal urine[1][2]. In males with hypogonadotropic hypogonadism, FSH stimulation is essential for spermatogenesis (sperm production)[3]. When hCG alone fails to induce adequate sperm production, adding HMG provides the necessary FSH activity to support testicular function and fertility[5][6]. Clinical studies demonstrate that HMG combined with hCG significantly improves sperm parameters including motility, morphology, and concentration, with enhanced pregnancy rates in treated couples[7][12].

## Potential Benefits & Side Effects
*Observations from clinical fertility literature.*

### Potential Benefits:
* Stimulates spermatogenesis in men with hypogonadotropic hypogonadism or secondary infertility[3][4].
* Improves sperm motility, morphology, and concentration when combined with hCG therapy[7][12].
* Significantly increases pregnancy rates in couples undergoing fertility treatment[7].
* Supports normal testicular function and hormone production[5][6].

### Potential Side Effects:
* Injection site reactions (redness, swelling, mild pain)[8].
* Headache, fatigue, or mood changes (uncommon).
* Gynecomastia (breast tissue development) due to hormonal stimulation.
* Overstimulation effects if dosing is excessive (rare in males with proper monitoring).
* Allergic reactions (rare); discontinue if hypersensitivity occurs.

## Lifestyle Factors
*Complementary strategies to support fertility outcomes.*

* Maintain healthy body weight and balanced nutrition rich in antioxidants (zinc, selenium, vitamin C, vitamin E).
* Avoid excessive heat exposure to testes (hot tubs, saunas, tight clothing).
* Limit alcohol consumption and avoid tobacco and recreational drugs.
* Manage stress through adequate sleep, exercise, and relaxation techniques.
* Regular moderate exercise supports hormonal balance (avoid excessive endurance training).
* Consider coenzyme Q10, L-carnitine, or other evidence-based supplements after consultation.

## Injection Technique
*Proper subcutaneous injection technique for HMG administration[8][10][11].*

1. Wash hands thoroughly and gather supplies on a clean surface.
2. Clean the vial stopper with an alcohol swab and allow to dry.
3. Draw up the prescribed dose using a sterile syringe (3 mL capacity for full 75 IU dose).
4. Select an injection site with adequate subcutaneous fat (lower abdomen at least 2 inches from navel, outer thigh, or upper arm).
5. Clean the injection site with a fresh alcohol swab; let dry completely.
6. Pinch about an inch of skin to create a fold of subcutaneous tissue.
7. Insert needle at a 90° angle (or 45° if very little subcutaneous fat) into the tissue[10][11].
8. Release the pinch and slowly inject the medication over several seconds.
9. Withdraw the needle smoothly and apply gentle pressure with sterile gauze (do not rub the site).
10. Dispose of used syringe immediately in a sharps container[10].
11. Rotate injection sites with each administration, maintaining at least 1 inch spacing from previous sites[11].
* **For Split-Dose Administration:** If using 1 mL insulin syringes, divide the 3 mL total into three separate 1 mL injections at different sites (each containing 25 IU). Complete all three injections during the same administration session.

---
**Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. HMG therapy should only be undertaken under the supervision of a qualified healthcare provider with appropriate monitoring of hormone levels and semen parameters. For research use only. Not intended for human consumption.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    hmg_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['dosage'] = "0.15 mg / 75 IU Vial"
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "25 IU/mL"
            p['typical_dose_range'] = "75 IU three times weekly"
            p['syringe_units_note'] = "Each 75 IU dose requires 3.0 mL (300 units on a standard U-100 syringe). Requires a 3 mL syringe or multiple 1 mL injections."
            p['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C (35.6–46.4 °F); after reconstitution, use promptly or refrigerate and use within a few days."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "75 IU ÷ 3.0 mL = 25 IU/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe (e.g., 75 IU = 3.0 mL = 300 units)."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Stimulate spermatogenesis in males with hypogonadotropic hypogonadism or infertility[3][4]."
            p['protocol_schedule'] = "Subcutaneous injections three times weekly for minimum 12 weeks (extend to 16 weeks if needed)[7]."
            p['protocol_dose_range'] = "75 IU (0.15 mg) per injection."
            p['protocol_start_dose'] = "75 IU three times per week (e.g., Monday, Wednesday, Friday)."
            p['protocol_target_dose'] = "75 IU three times per week, typically combined with hCG therapy[5][6]."
            p['storage_lyophilized'] = "Store at 2–8 °C (35.6–46.4 °F) away from light; stable at controlled room temperature up to 25 °C (77 °F)[9]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); for best potency use promptly. With bacteriostatic water, use within a few days. Protect from light."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "HMG provides both FSH and LH activity in a 1:1 ratio, derived from purified human menopausal urine[1][2]. In males with hypogonadotropic hypogonadism, FSH stimulation is essential for spermatogenesis (sperm production)[3]. When hCG alone fails to induce adequate sperm production, adding HMG provides the necessary FSH activity to support testicular function and fertility[5][6]. Clinical studies demonstrate that HMG combined with hCG significantly improves sperm parameters including motility, morphology, and concentration, with enhanced pregnancy rates in treated couples[7][12]."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Maintain healthy body weight and balanced nutrition rich in antioxidants (zinc, selenium, vitamin C, vitamin E).\n\nAvoid excessive heat exposure to testes (hot tubs, saunas, tight clothing).\n\nLimit alcohol consumption and avoid tobacco and recreational drugs.\n\nManage stress through adequate sleep, exercise, and relaxation techniques.\n\nRegular moderate exercise supports hormonal balance (avoid excessive endurance training).\n\nConsider coenzyme Q10, L-carnitine, or other evidence-based supplements after consultation."
            p['injection_technique'] = "Wash hands thoroughly and gather supplies on a clean surface.\nClean the vial stopper with an alcohol swab and allow to dry.\nDraw up the prescribed dose using a sterile syringe (3 mL capacity for full 75 IU dose).\nSelect an injection site with adequate subcutaneous fat (lower abdomen at least 2 inches from navel, outer thigh, or upper arm).\nClean the injection site with a fresh alcohol swab; let dry completely.\nPinch about an inch of skin to create a fold of subcutaneous tissue.\nInsert needle at a 90° angle (or 45° if very little subcutaneous fat) into the tissue[10][11].\nRelease the pinch and slowly inject the medication over several seconds.\nWithdraw the needle smoothly and apply gentle pressure with sterile gauze (do not rub the site).\nDispose of used syringe immediately in a sharps container[10].\nRotate injection sites with each administration, maintaining at least 1 inch spacing from previous sites[11].\nFor Split-Dose Administration: If using 1 mL insulin syringes, divide the 3 mL total into three separate 1 mL injections at different sites (each containing 25 IU). Complete all three injections during the same administration session."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            hmg_data = p
            break
    else:
        print("HMG 75 IU not found in JSON")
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
            "references" = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            hmg_data['description'],
            hmg_data['dosage'],
            hmg_data['bac_water_amount'],
            hmg_data['concentration'],
            hmg_data['typical_dose_range'],
            hmg_data['syringe_units_note'],
            hmg_data['storage_quick_note'],
            hmg_data['dosing_phases'],
            hmg_data['concentration_math'],
            hmg_data['reconstitution_steps'],
            hmg_data['supplies'],
            hmg_data['protocol_goal'],
            hmg_data['protocol_schedule'],
            hmg_data['protocol_dose_range'],
            hmg_data['protocol_start_dose'],
            hmg_data['protocol_target_dose'],
            hmg_data['storage_lyophilized'],
            hmg_data['storage_reconstituted'],
            hmg_data['important_notes'],
            hmg_data['mechanism'],
            hmg_data['benefits'],
            hmg_data['side_effects'],
            hmg_data['lifestyle_factors'],
            hmg_data['injection_technique'],
            hmg_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_hmg_75iu()
