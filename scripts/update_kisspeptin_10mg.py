#!/usr/bin/env python3
import json
import sqlite3
import os

def update_kisspeptin_10mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'kisspeptin-10mg'

    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "100 mcg", "volume": "3 units (0.03 mL)"},
        {"phase": "Weeks 3–8 (or 3–12)", "dose": "200 mcg", "volume": "6 units (0.06 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (Kisspeptin, 10 mg each): 8 weeks ≈ 1 vial; 12 weeks ≈ 2 vials; 16 weeks ≈ 3 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial. 8-16 weeks → 1 × 10 mL bottle",
        "Alcohol Swabs: 2 per day (vial + site). 8 weeks: 112 swabs; 12 weeks: 168 swabs; 16 weeks: 224 swabs",
        "Sharps container — for safe disposal of used syringes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Important: This guide is for educational purposes only and is not medical advice. For research use only."
    ]

    references = [
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Emerging Therapeutic Potential of Kisspeptin and Neurokinin B", "url": "https://academic.oup.com/edrv/article/39/1/1/4653556"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Kisspeptin stimulation of GnRH and downstream LH/FSH secretion", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "KiSS-1 gene discovery and role in metastasis suppression", "url": "https://academic.oup.com/edrv/article/24/6/797/2424364"},
        {"title": "Kisspeptin-10 Clinical Reference Sheet", "description": "Starting dose recommendations and titration guidance", "url": "#"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Dose-response relationships and titration protocols", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Tachyphylaxis considerations with prolonged kisspeptin exposure", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Kisspeptin mechanism: GPR54 receptor binding and GnRH release", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "HPG axis cascade: GnRH stimulation of pituitary LH/FSH", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "GnRH-dependent action of kisspeptin (antagonist studies)", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Physiologic advantage of kisspeptin vs. direct GnRH/hCG", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Kisspeptin-10 Clinical Reference Sheet", "description": "Endogenous testosterone increases via LH pathway", "url": "#"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Functional hypothalamic amenorrhea: restoration of GnRH pulsatility", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Journal of Clinical Investigation", "description": "Kisspeptin-54 triggers egg maturation in IVF with reduced OHSS risk", "url": "https://www.jci.org/articles/view/75730"},
        {"title": "Endocrine Reviews (Oxford Academic)", "description": "Ovulation trigger applications and OHSS prevention", "url": "https://academic.oup.com/edrv/article/34/4/514/2354728"},
        {"title": "Prospec Bio", "description": "Lyophilized peptide storage recommendations", "url": "https://www.prospecbio.com/peptide_storage"},
        {"title": "Peptide Systems", "description": "Research peptide reconstitution and stability protocols", "url": "https://peptidesystems.com/protocols"},
        {"title": "Empower Pharmacy", "description": "Bacteriostatic Water handling and 28-day discard guidelines", "url": "https://www.empowerpharmacy.com/drugs/bacteriostatic-water-for-injection"},
        {"title": "Clinical Procedures for Safer Patient Care", "description": "Subcutaneous injection technique: angle and site guidance", "url": "https://opentextbc.ca/clinicalproceduresfortheoreticalpractice/chapter/7-3-subcutaneous-injections/"},
        {"title": "CDC Vaccine Administration Guidelines", "description": "Subcutaneous route: no aspiration required", "url": "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html"},
        {"title": "NCBI Bookshelf", "description": "Parenteral medication administration: sterile technique and disposal", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Pure Lab Peptides", "description": "Kisspeptin (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/kisspeptin-10mg/"}
    ]

    benefits = [
        "Physiological Sex Hormone Stimulation: Increases endogenous testosterone and estrogen levels by amplifying the body’s own LH/FSH signals without suppressing the HPG axis[11].",
        "Fertility Restoration: Shows promise in functional hypothalamic amenorrhea by rekindling GnRH/LH pulsatility and resuming menstrual cycles[12].",
        "IVF Ovulation Trigger: Can induce robust LH surge to mature oocytes while potentially lowering the risk of ovarian hyperstimulation syndrome[13][14].",
        "Safety Profile: Generally well tolerated; occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration."
    ]
    
    side_effects = [
        "Generally well tolerated.",
        "Occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration."
    ]

    important_notes = [
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[13].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Discard bacteriostatic water after 28 days once opened[17]."
    ]

    protocol_md = """# Kisspeptin (10 mg Vial) Dosage Protocol

## Quickstart Highlights
Kisspeptin (also known as metastin) is a naturally occurring neuroendocrine peptide that plays a pivotal role in human reproduction by stimulating gonadotropin-releasing hormone (GnRH) secretion[1]. This educational protocol presents a once-daily subcutaneous approach for research use.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 100–200 mcg once daily (gradual titration).
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F).

> [!IMPORTANT]
> ## Dosing & Reconstitution Guide
> *Educational guide for reconstitution and daily dosing*
>
> ### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
> | Week | Daily Dose (mcg) | Units (per injection) (mL) |
> | :--- | :--- | :--- |
> | Weeks 1–2 | 100 mcg | 3 units (0.03 mL) |
> | Weeks 3–8 (or 3–12) | 200 mcg | 6 units (0.06 mL) |
>
> **Frequency:** Inject once daily subcutaneously. This schedule follows a conservative titration to assess individual response[4][5].

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (Kisspeptin, 10 mg each)**: 8 weeks ≈ 1 vial; 12 weeks ≈ 2 vials; 16 weeks ≈ 3 vials
* **Insulin Syringes (U-100)**: 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
* **Alcohol Swabs**: Per week: 14 swabs (2/day).

<SupplierLinks
  peptide={{ name: "Kisspeptin 10mg vial - Kisspeptin dosage protocol", link: "https://purelabpeptides.com/product/kisspeptin-10mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
* **Goal:** Support physiological reproductive hormone signaling through upstream GnRH stimulation[1].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks.
* **Dose Range:** 100–200 mcg daily with gradual titration.
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for precise low-volume measurements.

## Dosing Protocol
* **Start:** 100 mcg daily for 1–2 weeks to assess sensitivity[4].
* **Titrate:** Increase to 200 mcg daily if tolerated and necessary[5].
* **Frequency:** Once per day (subcutaneous).
* **Cycle Length:** 8–12 weeks; avoid prolonged continuous use[6].
* **Timing:** Any consistent time; rotate injection sites.

## How This Works
Kisspeptin rapidly binds to kisspeptin receptors (GPR54) on GnRH neurons in the hypothalamus, causing immediate release of GnRH[7]. This in turn stimulates the anterior pituitary to secrete LH and FSH, which act on the gonads to boost sex steroid production and support gametogenesis[8].

## Potential Benefits
* **Physiological Sex Hormone Stimulation:** Increases endogenous testosterone and estrogen without suppressing the HPG axis[11].
* **Fertility Restoration:** Shows promise in resuming menstrual cycles[12].
* **IVF Ovulation Trigger:** Can induce robust LH surge with potentially lower risk of OHSS[13][14].

## Storage Instructions
* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions[15].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); stable up to ~4 weeks[16]; avoid freeze–thaw.

## Injection Technique
1. Clean the vial stopper and skin with alcohol.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[18].
3. Inject slowly and steadily; do not aspirate[19].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation[13].

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the product
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Kisspeptin (also known as metastin) is a naturally occurring neuroendocrine peptide that plays a pivotal role in human reproduction by stimulating gonadotropin-releasing hormone (GnRH) secretion. This educational protocol presents a once-daily subcutaneous approach for research use, emphasizing precise 3.33 mg/mL reconstitution for low-volume dosing."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~3.33 mg/mL"
            p['typical_dose_range'] = "100–200 mcg"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['administration_route'] = "Subcutaneous injection, once daily"
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "10 mg ÷ 3.0 mL = ~3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support physiological reproductive hormone signaling through upstream GnRH stimulation."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks."
            p['protocol_dose_range'] = "100–200 mcg daily."
            p['protocol_start_dose'] = "100 mcg daily for 1–2 weeks to assess sensitivity."
            p['protocol_target_dose'] = "200 mcg daily."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions with desiccant if possible[15]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); stable up to ~4 weeks[16]; avoid freeze–thaw."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Kisspeptin binds to GPR54 receptors on GnRH neurons in the hypothalamus, triggering pulsatile GnRH release. This stimulates the anterior pituitary to secrete LH and FSH, which boost sex steroid production and support gametogenesis. This action is GnRH-dependent, providing a physiologic pattern of hormone release."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Maintain adequate nutrition and healthy body weight to support hormone production. Prioritize sleep and stress management, as cortisol impacts the HPG axis. Monitor for changes in reproductive function."
            p['injection_technique'] = "Clean vial and skin with alcohol. Pinch skinfold; insert needle at 45–90° into subcutaneous tissue. Inject slowly and steadily; do not aspirate. Rotate sites systematically (abdomen, thighs, upper arms) to avoid tissue irritation."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            item_data = p
            break
    else:
        print(f"Slug {target_slug} not found in JSON")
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
            description = ?, bac_water_amount = ?, concentration = ?,
            typical_dose_range = ?, syringe_units_note = ?, storage_quick_note = ?,
            administration_route = ?, dosing_phases = ?, concentration_math = ?,
            reconstitution_steps = ?, supplies = ?, protocol_goal = ?,
            protocol_schedule = ?, protocol_dose_range = ?, protocol_start_dose = ?,
            protocol_target_dose = ?, storage_lyophilized = ?, storage_reconstituted = ?,
            important_notes = ?, mechanism = ?, benefits = ?, side_effects = ?,
            lifestyle_factors = ?, injection_technique = ?, "references" = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            item_data.get('description'),
            item_data.get('bac_water_amount'),
            item_data.get('concentration'),
            item_data.get('typical_dose_range'),
            item_data.get('syringe_units_note'),
            item_data.get('storage_quick_note'),
            item_data.get('administration_route'),
            item_data.get('dosing_phases'),
            item_data.get('concentration_math'),
            item_data.get('reconstitution_steps'),
            item_data.get('supplies'),
            item_data.get('protocol_goal'),
            item_data.get('protocol_schedule'),
            item_data.get('protocol_dose_range'),
            item_data.get('protocol_start_dose'),
            item_data.get('protocol_target_dose'),
            item_data.get('storage_lyophilized'),
            item_data.get('storage_reconstituted'),
            item_data.get('important_notes'),
            item_data.get('mechanism'),
            item_data.get('benefits'),
            item_data.get('side_effects'),
            item_data.get('lifestyle_factors'),
            item_data.get('injection_technique'),
            item_data.get('references'),
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_kisspeptin_10mg()
