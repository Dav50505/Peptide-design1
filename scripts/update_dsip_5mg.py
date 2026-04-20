import json
import sqlite3
import os

def update_dsip_5mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'dsip-5mg'

    dosing_phases = [
        {"phase": "Week 1", "dose": "100 mcg", "units": "6 units", "volume": "0.06 mL"},
        {"phase": "Week 2", "dose": "150 mcg", "units": "9 units", "volume": "0.09 mL"},
        {"phase": "Week 3", "dose": "200 mcg", "units": "12 units", "volume": "0.12 mL"},
        {"phase": "Weeks 4–8", "dose": "250–300 mcg", "units": "15–18 units", "volume": "0.15–0.18 mL"}
    ]
    
    supplies = [
        "Peptide Vials (DSIP, 5 mg each): 8 weeks at ~200 mcg/day avg ≈ 2–3 vials, 12 weeks at ~200 mcg/day avg ≈ 3–4 vials, 12 weeks at ~300 mcg/day avg ≈ 5–6 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 3 vials: 9 mL → 1 × 10 mL bottle, 5 vials: 15 mL → 2 × 10 mL bottles, 6 vials: 18 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day), 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Schoenenberger GA, Monnier M (1977)", "description": "Characterization of a delta-electroencephalogram (-sleep)-inducing peptide. Proc Natl Acad Sci USA", "url": "https://pubmed.ncbi.nlm.nih.gov/269389/"},
        {"title": "European Journal of Anaesthesiology (2001)", "description": "Delta sleep-inducing peptide: editorial review of mechanisms and clinical context", "url": "https://pubmed.ncbi.nlm.nih.gov/11269992/"},
        {"title": "Schneider-Helmert D, Schoenenberger GA (1983)", "description": "Effects of DSIP in man: multifunctional psychophysiological properties. Neuropsychobiology", "url": "https://pubmed.ncbi.nlm.nih.gov/6198642/"},
        {"title": "Sudakov KV et al. (2004)", "description": "Delta-sleep-inducing peptide sequelae: stress protective effect. Ann N Y Acad Sci", "url": "https://pubmed.ncbi.nlm.nih.gov/15539497/"},
        {"title": "Schneider-Helmert D (1981)", "description": "Acute and delayed effects of DSIP on human sleep behavior. Int J Clin Pharmacol Ther Toxicol", "url": "https://pubmed.ncbi.nlm.nih.gov/7287010/"},
        {"title": "Graf MV, Kastin AJ (1984)", "description": "Delta-sleep-inducing peptide (DSIP): a review. Neurosci Biobehav Rev", "url": "https://pubmed.ncbi.nlm.nih.gov/6368212/"},
        {"title": "Iyer KS et al. (1988)", "description": "Sleep-inducing effect of low doses of DSIP in rats. Indian J Exp Biol", "url": "https://pubmed.ncbi.nlm.nih.gov/3052820/"},
        {"title": "Manning MC et al. (2010)", "description": "Stability of protein pharmaceuticals: an update. Pharm Res", "url": "https://pubmed.ncbi.nlm.nih.gov/20127263/"},
        {"title": "Wang W (2000)", "description": "Lyophilization and development of solid protein pharmaceuticals. Int J Pharm", "url": "https://pubmed.ncbi.nlm.nih.gov/10967406/"},
        {"title": "Yehuda S, Carasso RL (1988)", "description": "DSIP: brain mechanisms and function. Int J Neurosci", "url": "https://pubmed.ncbi.nlm.nih.gov/2852233/"},
        {"title": "Khvatova EM et al. (2003)", "description": "Delta sleep-inducing peptide: effect on oxidative stress in brain during different models. Biull Eksp Biol Med", "url": "https://pubmed.ncbi.nlm.nih.gov/12910287/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site; no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html"},
        {"title": "NCBI Bookshelf", "description": "Medication Administration: Subcutaneous Injections (Open RN Nursing Skills)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK593161/"},
        {"title": "Pure Lab Peptides", "description": "DSIP (5 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/dsip-5mg/?wpam_id=14"}
    ]

    benefits = [
        "May promote deeper, more restorative slow-wave sleep and improve subjective sleep quality[3][5].",
        "Research suggests potential stress-protective and anxiolytic-like effects[4][11].",
        "Some studies indicate DSIP does not induce pharmacological tolerance with continued use[2]."
    ]
    
    side_effects = [
        "Generally well tolerated in human studies; occasional mild injection-site reactions may occur with subcutaneous administration.",
        "Limited long-term safety data; periodic breaks are recommended as a precaution[6]."
    ]

    important_notes = [
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Some research suggests DSIP effects may persist for multiple nights after dosing[2]; adjust frequency as needed."
    ]

    protocol_md = """# DSIP dosage protocol
## Quickstart Highlights
Delta Sleep-Inducing Peptide (DSIP) is a naturally occurring nonapeptide (9 amino acids) first isolated from rabbit brain tissue and studied for its effects on sleep architecture and stress modulation[1][2]. Research indicates DSIP may promote delta-wave (slow-wave) sleep, modulate cortisol and ACTH levels, and exhibit stress-protective properties[3][4]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Typical daily range**: 100–300 mcg once daily (gradual titration); advanced up to 500 mcg.
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~1.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Week 1 | 100 mcg | 6 units (0.06 mL) |
| Week 2 | 150 mcg | 9 units (0.09 mL) |
| Week 3 | 200 mcg | 12 units (0.12 mL) |
| Weeks 4–8 | 250–300 mcg | 15–18 units (0.15–0.18 mL) |

**Frequency:** Inject once daily subcutaneously, typically in the evening before bedtime[5][6]. *For ≤10-unit (≤0.10 mL) administrations (Weeks 1–2), consider 30- or 50-unit insulin syringes for improved readability.*

### Advanced / Extended Approach
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Week 5 | 350–400 mcg | 21–24 units (0.21–0.24 mL) |
| Weeks 6–8+ | 400–500 mcg | 24–30 units (0.24–0.30 mL) |

*Note: Advanced dosing (beyond 300 mcg) is based on anecdotal experience; formal human studies have primarily used doses up to ~300 mcg daily[7]. Use the minimum effective dose and increase only if needed.*

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–12 week daily protocol with gradual titration.*

* **Peptide Vials (DSIP, 5 mg each)**:
  * 8 weeks at ~200 mcg/day avg ≈ 2–3 vials
  * 12 weeks at ~200 mcg/day avg ≈ 3–4 vials
  * 12 weeks at ~300 mcg/day avg ≈ 5–6 vials
* **Insulin Syringes (U-100)**:
  * Per week: 7 syringes (1/day)
  * 8 weeks: 56 syringes
  * 12 weeks: 84 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
  * 3 vials: 9 mL → 1 × 10 mL bottle
  * 5 vials: 15 mL → 2 × 10 mL bottles
  * 6 vials: 18 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes

<SupplierLinks
  peptide={{ name: "DSIP 5mg vial - DSIP dosage protocol", link: "https://purelabpeptides.com/product/dsip-5mg/?wpam_id=14\" }}
  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}
  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}
  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Support healthy sleep architecture and stress modulation over time[3][4].
* **Schedule:** Daily subcutaneous injections for 4–8 weeks (extend to 12 weeks if desired).
* **Dose Range:** 100–300 mcg daily with gradual titration; advanced up to 500 mcg.
* **Reconstitution:** 3.0 mL per 5 mg vial (~1.67 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 100 mcg daily; increase by ~50 mcg every 1–2 weeks as tolerated.
* **Target:** 250–300 mcg daily by Weeks 4–8.
* **Frequency:** Once per day (subcutaneous), typically before bedtime.
* **Cycle Length:** 4–8 weeks; optional extension to 12 weeks with periodic breaks.
* **Timing:** Evening administration preferred; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[8].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within ~4 weeks and avoid freeze–thaw[9].
* *Allow vials to reach room temperature before opening to reduce condensation uptake.*

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.
* Some research suggests DSIP effects may persist for multiple nights after dosing[2]; adjust frequency as needed.

## How This Works
DSIP (Trp-Ala-Gly-Gly-Asp-Ala-Ser-Gly-Glu) was first characterized in 1977 as a sleep-modulating factor isolated from rabbit brain[1]. Mechanistic studies suggest DSIP may influence sleep by modulating GABAergic transmission and interacting with opioid receptor systems[10]. Research indicates it can increase delta-wave (slow-wave) sleep duration without significantly altering REM sleep architecture[3]. Beyond sleep, DSIP has demonstrated stress-protective and adaptogenic properties in various models, potentially through modulation of the hypothalamic-pituitary-adrenal axis[4][11].

## Potential Benefits & Side Effects
*Observations from preclinical and clinical literature.*

* **Benefits:** 
  * May promote deeper, more restorative slow-wave sleep and improve subjective sleep quality[3][5].
  * Research suggests potential stress-protective and anxiolytic-like effects[4][11].
  * Some studies indicate DSIP does not induce pharmacological tolerance with continued use[2].
* **Side Effects:** 
  * Generally well tolerated in human studies; occasional mild injection-site reactions may occur with subcutaneous administration.
  * Limited long-term safety data; periodic breaks are recommended as a precaution[6].

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Maintain consistent sleep-wake schedules to reinforce circadian rhythms.
* Limit blue light exposure and stimulants (caffeine, nicotine) in the hours before bed.
* Create a cool, dark, quiet sleep environment.
* Incorporate regular physical activity, ideally earlier in the day.
* Manage stress through relaxation techniques (meditation, deep breathing).

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[12].*

1. Clean the vial stopper and skin with alcohol; allow to dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[12][13].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[12].
4. Rotate sites systematically (abdomen at least 2 inches from navel, thighs, upper arms) to avoid lipohypertrophy[13].

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/dsip-5mg/?wpam_id=14) for high-purity DSIP (5 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

<Button href=\"https://purelabpeptides.com/product/dsip-5mg/?wpam_id=14\" variant=\"primary\">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is for educational purposes only and is not medical advice.

## References

1. Schoenenberger GA, Monnier M (1977)  
**— Characterization of a delta-electroencephalogram (-sleep)-inducing peptide.** *Proc Natl Acad Sci USA*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/269389/)

2. European Journal of Anaesthesiology (2001)  
**— Delta sleep-inducing peptide: editorial review of mechanisms and clinical context**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11269992/)

3. Schneider-Helmert D, Schoenenberger GA (1983)  
**— Effects of DSIP in man: multifunctional psychophysiological properties.** *Neuropsychobiology*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/6198642/)

4. Sudakov KV et al. (2004)  
**— Delta-sleep-inducing peptide sequelae: stress protective effect.** *Ann N Y Acad Sci*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/15539497/)

5. Schneider-Helmert D (1981)  
**— Acute and delayed effects of DSIP on human sleep behavior.** *Int J Clin Pharmacol Ther Toxicol*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/7287010/)

6. Graf MV, Kastin AJ (1984)  
**— Delta-sleep-inducing peptide (DSIP): a review.** *Neurosci Biobehav Rev*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/6368212/)

7. Iyer KS et al. (1988)  
**— Sleep-inducing effect of low doses of DSIP in rats.** *Indian J Exp Biol*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/3052820/)

8. Manning MC et al. (2010)  
**— Stability of protein pharmaceuticals: an update.** *Pharm Res*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/20127263/)

9. Wang W (2000)  
**— Lyophilization and development of solid protein pharmaceuticals.** *Int J Pharm*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10967406/)

10. Yehuda S, Carasso RL (1988)  
**— DSIP: brain mechanisms and function.** *Int J Neurosci*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/2852233/)

11. Khvatova EM et al. (2003)  
**— Delta sleep-inducing peptide: effect on oxidative stress in brain during different models.** *Biull Eksp Biol Med*  
[View Source](https://pubmed.ncbi.nlm.nih.gov/12910287/)

12. CDC  
**— Vaccine administration: subcutaneous route (angle/site; no aspiration)**  
[View Source](https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html)

13. NCBI Bookshelf  
**— Medication Administration: Subcutaneous Injections (Open RN Nursing Skills)**  
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK593161/)

14. Pure Lab Peptides  
**— DSIP (5 mg) product page (quality and batch documentation)**  
[View Source](https://purelabpeptides.com/product/dsip-5mg/?wpam_id=14)
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Delta Sleep-Inducing Peptide (DSIP) is a naturally occurring nonapeptide (9 amino acids) first isolated from rabbit brain tissue and studied for its effects on sleep architecture and stress modulation[1][2]. Research indicates DSIP may promote delta-wave (slow-wave) sleep, modulate cortisol and ACTH levels, and exhibit stress-protective properties[3][4]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~1.67 mg/mL"
            p['typical_dose_range'] = "100–300 mcg once daily (gradual titration); advanced up to 500 mcg."
            p['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "5 mg ÷ 3.0 mL = ~1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support healthy sleep architecture and stress modulation over time[3][4]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 4–8 weeks (extend to 12 weeks if desired)."
            p['protocol_dose_range'] = "100–300 mcg daily with gradual titration; advanced up to 500 mcg."
            p['protocol_start_dose'] = "100 mcg daily; increase by ~50 mcg every 1–2 weeks as tolerated."
            p['protocol_target_dose'] = "250–300 mcg daily by Weeks 4–8."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[8]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within ~4 weeks and avoid freeze–thaw[9]."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "DSIP (Trp-Ala-Gly-Gly-Asp-Ala-Ser-Gly-Glu) was first characterized in 1977 as a sleep-modulating factor isolated from rabbit brain[1]. Mechanistic studies suggest DSIP may influence sleep by modulating GABAergic transmission and interacting with opioid receptor systems[10]. Research indicates it can increase delta-wave (slow-wave) sleep duration without significantly altering REM sleep architecture[3]. Beyond sleep, DSIP has demonstrated stress-protective and adaptogenic properties in various models, potentially through modulation of the hypothalamic-pituitary-adrenal axis[4][11]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Maintain consistent sleep-wake schedules to reinforce circadian rhythms.\nLimit blue light exposure and stimulants (caffeine, nicotine) in the hours before bed.\nCreate a cool, dark, quiet sleep environment.\nIncorporate regular physical activity, ideally earlier in the day.\nManage stress through relaxation techniques (meditation, deep breathing)."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[12][13]. Do not aspirate for subcutaneous injections; inject slowly and steadily[12]. Rotate sites systematically (abdomen at least 2 inches from navel, thighs, upper arms) to avoid lipohypertrophy[13]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_md
            
            item_data = p
            break
    else:
        print("DSIP 5mg not found in JSON")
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
            item_data.get('description', ''),
            item_data.get('bac_water_amount', ''),
            item_data.get('concentration', ''),
            item_data.get('typical_dose_range', ''),
            item_data.get('syringe_units_note', ''),
            item_data.get('storage_quick_note', ''),
            item_data.get('dosing_phases', ''),
            item_data.get('concentration_math', ''),
            item_data.get('reconstitution_steps', ''),
            item_data.get('supplies', ''),
            item_data.get('protocol_goal', ''),
            item_data.get('protocol_schedule', ''),
            item_data.get('protocol_dose_range', ''),
            item_data.get('protocol_start_dose', ''),
            item_data.get('protocol_target_dose', ''),
            item_data.get('storage_lyophilized', ''),
            item_data.get('storage_reconstituted', ''),
            item_data.get('important_notes', ''),
            item_data.get('mechanism', ''),
            item_data.get('benefits', ''),
            item_data.get('side_effects', ''),
            item_data.get('lifestyle_factors', ''),
            item_data.get('injection_technique', ''),
            item_data.get('references', ''),
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_dsip_5mg()
