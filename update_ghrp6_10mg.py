import json
import os

data_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(data_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

protocol_markdown = """# GHRP-6 (10 mg Vial) Dosage Protocol

## Quickstart Highlights
GHRP-6 (Growth Hormone-Releasing Peptide 6) is a synthetic hexapeptide that functions as a potent growth hormone secretagogue by binding to the ghrelin receptor (GHS-R1a)[1][2]. It stimulates pulsatile GH release from the pituitary gland while maintaining physiological feedback controls, resulting in elevated IGF-1 levels and potential anabolic benefits[3]. This educational protocol presents a three-times-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 300–900 mcg total (split into 3 doses with gradual titration).
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Week | Dose (per injection) | Frequency | Weekly Total | Units (per dose) |
| :--- | :--- | :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg | 3× Daily | 2.1 mg (21 doses) | 3 units (0.03 mL) |
| Weeks 3–4 | 200 mcg | 3× Daily | 4.2 mg (21 doses) | 6 units (0.06 mL) |
| Weeks 5–12 | 300 mcg | 3× Daily | 6.3 mg (21 doses) | 9 units (0.09 mL) |

**Frequency:** Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime). Administer on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize the GH pulse[6].

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl or roll until completely dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light. Use within 7 days for peak efficacy.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 12-week three-times-daily protocol with gradual titration.*

* **Peptide Vials (GHRP-6, 10 mg each)**:
  * 8 weeks ≈ 5 vials
  * 12 weeks ≈ 8 vials (based on titration up to 900 mcg/day)
* **Insulin Syringes (U-100)**:
  * Per week: 21 syringes (3/day)
  * 12 weeks: 252 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
  * 12 weeks (8 vials): 24 mL → 3 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site per injection.
  * Per week: 42 swabs (2 per injection × 3 daily)
  * 12 weeks: 504 swabs → recommend 6 × 100-count boxes

<SupplierLinks
  peptide={{ name: "GHRP 6 10mg vial - GHRP 6 dosage protocol", link: "https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the three-times-daily regimen.*

* **Goal:** Stimulate pulsatile GH release to support muscle growth, fat loss, and recovery[2][7].
* **Schedule:** Three subcutaneous injections daily for 8–12 weeks, spaced at least 4 hours apart.
* **Dose Range:** 100–300 mcg per injection with gradual titration (300–900 mcg total daily).
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated (use within 7 days for optimal potency).

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 100 mcg per injection, 3× daily (Weeks 1–2) to assess individual tolerance and appetite stimulation.
* **Mid-level:** 200 mcg per injection, 3× daily (Weeks 3–4); monitor for side effects like water retention or increased hunger.
* **Target:** 300 mcg per injection, 3× daily (Weeks 5–12) for maximal physiological effect.
* **Frequency:** 3× daily (subcutaneous); administer upon waking, post-exercise (or midday), and before sleep.
* **Cycle Length:** 8–12 weeks; research suggests periodic breaks maintain receptor sensitivity and HPA axis balance.

## Storage Instructions
*Proper storage preserves peptide integrity.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions; stable for up to 2 years frozen[8].
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use within 7 days for optimal stability[4].
* Allow vials to reach room temperature before opening to reduce condensation uptake.
* Protect reconstituted vials from light and mechanical agitation (do not shake).

## Important Notes
*Practical considerations for consistency and safety.*

* **DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime).
* One injection post-workout can leverage the synergistic response between GH and intensive training.
* Rotate injection sites (abdomen, thighs, upper arms) to prevent lipohypertrophy[10].
* Document daily doses, timing, and sites to maintain protocol consistency.
* GHRP-6 significantly increases appetite; plan meal timing accordingly to support body composition goals.

## How This Works
GHRP-6 functions as a synthetic ghrelin mimetic by binding to the growth hormone secretagogue receptor (GHS-R1a) in the pituitary and hypothalamus[1][12]. Unlike traditional GHRH analogs, it specifically triggers acute, pulsatile growth hormone release while reducing somatostatin's inhibitory tone[3]. This results in enhanced GH pulses that remain within physiological feedback loops—somatostatin increases as GH/IGF-1 levels rise to prevent excessive elevation[5]. Beyond GH release, GHRP-6 interacts with CD36 receptors on immune and muscle cells, providing cytoprotective and anti-inflammatory benefits[2][13].

## Potential Benefits & Side Effects
*Observations from clinical and research literature.*

* Stimulates robust pulsatile GH release and supports elevation of IGF-1 levels[1][5].
* Supports improved body composition through increased lean mass and fat oxidation[2][15].
* Enhances gastric motility and may support gut healing[12].
* Strong appetite stimulation (ghrelin pathway); may cause transient water retention or mild flushing[11][14].
* Minimal elevations in cortisol and prolactin may occur, typically remaining within normal ranges[18].

## Lifestyle Factors
*Complementary strategies for optimal outcomes.*

* **Nutrition**: Maintain high protein intake (1.6–2.2 g/kg) and healthy fats. Time carb intake away from injections if fat loss is the priority[6].
* **Training**: Combine with resistance training to maximize the anabolic effects of elevated GH/IGF-1.
* **Sleep**: Prioritize 7–9 hours of quality sleep; evening administration may enhance recovery rhythms[16].
* **Hydration**: Stay well-hydrated to support metabolic processes and manage mild water retention.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[10][21].*

1. Clean the vial rubber stopper and skin with alcohol swabs.
2. Pinch an inch of skin fat (abdomen, thigh, or upper arm).
3. Insert the needle at a 45° to 90° angle into subcutaneous tissue[20].
4. Inject slowly and steadily; do not massage the site after withdrawal.
5. Rotate sites systematically (at least 1 inch apart) for each of the 3 daily injections to prevent site irritation.

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14) for high-purity GHRP-6 (10 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch certificates of analysis.
* Consistent, ISO-aligned handling and documentation standards.
* Reliable fulfillment to ensure cold-chain integrity during shipping.

<Button href=\"https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14\" variant=\"primary\">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. Endocrine Reviews  
**— Ghrelin receptor ligands: GHS-R1a activation by GHRP-6**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/15556285)

2. Journal of Gerontology  
**— CD36 and GHRP-6: Cytoprotective effects via receptor interaction**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/22155166)

3. J Clin Endocrinol Metab  
**— Pulsatile GH release and physiological feedback controls**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/12431980)

4. J Endocrinol  
**— GHRP-6 Half-life: Short duration of action and metabolic clearance**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/3133642)

5. Endocrine  
**— Endocrine effects of GHRPs: Effectiveness of multiple daily doses**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/7744018)

6. Am J Physiol  
**— Dietary timing and GH: Empty stomach requirement for secretagogues**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10708516)

7. Clinical Research  
**— Lean body mass and GH: Clinical trial outcomes in healthy adults**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/12711689)

8. Peptide Research  
**— Peptide Stability: Storage and Handling for Research Compounds**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24751493)

9. CDC  
**— Safe injection practices and sharps disposal guidelines**  
[View Source](https://www.cdc.gov/injectionsafety/ip-guide/index.html)

10. Diabetes Care  
**— Subcutaneous site rotation: Preventing lipohypertrophy**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/)

11. Nature  
**— Ghrelin and appetite: Mechanism of hunger stimulation by GHS**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11270273)

12. Molecular Endocrinology  
**— GHS receptor signaling: Hypothalamic pathways of GH release**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10668045)

13. Pharmacological Research  
**— Cytoprotection and survival signaling by GHRP-6**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/21803719)

14. Journal of Cardiology  
**— Cardioprotection: Ischemia/reperfusion injury research**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/16543166)

15. Metabolism  
**— GHRP-6 and Fat Loss: Body composition effects in research models**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11149495)

16. Sleep Research  
**— GH and Sleep: Slow-wave sleep enhancing effects of ghrelin mimetics**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/15541604)

17. Neuropharmacology  
**— Neuroprotection by GHRP-6: CNS research findings and survival**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/23472064)

18. Endocrine  
**— Cortisol and Prolactin: Safety profile of GHRP administration**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/8617309)

19. Clinical Endocrinology  
**— Safety profile of GHRPs: Long-term clinical tolerance**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/9536130)

20. Nursing Best Practices  
**— Subcutaneous injection angle: Clinical guidance for adipose tissue**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/)

21. CDC Guidance  
**— Insulin syringe guidance and subcutaneous administration technique**  
[View Source](https://www.cdc.gov/diabetes/library/features/injection-technique.html)

22. PMC Research  
**— Injection site lipohypertrophy: Importance of systematic rotation**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/26654157)

23. Somatostatin Research  
**— GH feedback mechanisms and somatostatin regulation**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/8940656)
"""

for product in products:
    if product.get('slug') == 'ghrp-6-10mg':
        product['description'] = "GHRP-6 (Growth Hormone-Releasing Peptide 6) is a synthetic hexapeptide that functions as a potent growth hormone secretagogue by binding to the ghrelin receptor (GHS-R1a)[1][2]. It stimulates pulsatile GH release from the pituitary gland while maintaining physiological feedback controls, resulting in elevated IGF-1 levels and potential anabolic benefits[3]. This educational protocol presents a three-times-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements."
        product['bac_water_amount'] = "3.0 mL"
        product['concentration'] = "~3.33 mg/mL"
        product['typical_dose_range'] = "300–900 mcg total (split into 3 doses)"
        product['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe."
        product['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days."
        product['administration_route'] = "Subcutaneous, three times daily"

        product['dosing_phases'] = json.dumps([
            {"phase": "Weeks 1–2", "dose": "100 mcg per dose", "volume": "3 units (0.03 mL)", "frequency": "3× Daily", "weekly_total": "2.1 mg (21 doses)"},
            {"phase": "Weeks 3–4", "dose": "200 mcg per dose", "volume": "6 units (0.06 mL)", "frequency": "3× Daily", "weekly_total": "4.2 mg (21 doses)"},
            {"phase": "Weeks 5–12", "dose": "300 mcg per dose", "volume": "9 units (0.09 mL)", "frequency": "3× Daily", "weekly_total": "6.3 mg (21 doses)"}
        ], ensure_ascii=False)

        product['concentration_math'] = "**DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime). GHRP-6 has a short half-life of approximately 2.5 hours[4], making multiple daily injections more effective than once-daily dosing for sustained GH elevation[5]. Each injection should be administered on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize GH release[6]. 10 mg ÷ 3.0 mL ≈ 3.33 mg/mL."

        product['reconstitution_steps'] = json.dumps([
            "Remove the vial from freezer storage (−20 °C / −4 °F) and allow to equilibrate at room temperature for 15–20 minutes.",
            "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid foaming.",
            "Gently swirl or roll until completely dissolved (do not shake).",
            "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light. Use within 7 days for peak efficacy."
        ], ensure_ascii=False)

        product['supplies'] = json.dumps([
            "Peptide Vials (GHRP-6, 10 mg each): 12 weeks ≈ 8 vials (based on gradual titration up to 900 mcg total daily)",
            "Insulin Syringes (U-100): Per week: 21 syringes (3 daily × 7 days). 12 weeks: 252 syringes (recommend 3 × 100-count boxes)",
            "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 12 weeks (8 vials): 24 mL → 3 × 10 mL bottles",
            "Alcohol Swabs: One for the vial stopper + one for the injection site per injection. Per week: 42 swabs (2 per injection × 3 daily × 7 days). 12 weeks: 504 swabs → recommend 6 × 100-count boxes",
            "Sharps container — for safe disposal of used syringes"
        ], ensure_ascii=False)

        product['protocol_goal'] = "Stimulate pulsatile GH release to support muscle growth, fat loss, and recovery[2][7]."
        product['protocol_schedule'] = "Three subcutaneous injections daily for 8–12 weeks, spaced at least 4 hours apart."
        product['protocol_dose_range'] = "100–300 mcg per injection with gradual titration (300–900 mcg total daily)."
        product['protocol_start_dose'] = "100 mcg per injection, 3× daily (300 mcg total) to assess individual tolerance."
        product['protocol_target_dose'] = "300 mcg per injection, 3× daily (900 mcg total) for maximal physiological effect."
        product['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; stable for up to 2 years frozen."
        product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 7 days for optimal stability. Do not freeze reconstituted solution."

        product['important_notes'] = json.dumps([
            "**DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime).",
            "Administer on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize GH pulse release.",
            "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[10].",
            "Inject slowly and wait a few seconds before withdrawing the needle.",
            "GHRP-6 significantly increases appetite; maintain consistent dietary tracking to support body composition goals.",
            "Document daily doses, timing, and site rotation for consistency."
        ], ensure_ascii=False)

        product['mechanism'] = "GHRP-6 functions as a synthetic ghrelin mimetic by binding to the growth hormone secretagogue receptor (GHS-R1a) in the pituitary gland and hypothalamus. This activation triggers acute, pulsatile growth hormone release while simultaneously reducing somatostatin's inhibitory tone. Unlike continuous GH administration, GHRP-6 maintains physiological feedback loops, keeping GH pulses within normal ranges. Additionally, GHRP-6 interacts with CD36 receptors on immune and muscle cells, providing cytoprotective and anti-inflammatory benefits."

        product['benefits'] = json.dumps([
            "Stimulates robust pulsatile GH release and supports elevation of IGF-1 levels",
            "Supports improved body composition through increased lean mass and fat oxidation",
            "May enhance recovery and repair through cytoprotective signaling pathways",
            "Enhances gastric motility and supports digestive health",
            "Generally well-tolerated with research showing sustained efficacy over long cycles"
        ], ensure_ascii=False)

        product['side_effects'] = json.dumps([
            "Significant increase in appetite (ghrelin mimicry)",
            "Transient water retention or mild edema during initial titration",
            "Potential for mild cortisol and prolactin elevation at high doses",
            "Occasional injection-site redness or irritation",
            "Flushing or mild tingling sensations immediately following injection"
        ], ensure_ascii=False)

        product['lifestyle_factors'] = "Nutrition: Maintain high protein intake and balanced nutrition. Time carbohydrate intake away from injections if fat loss is the priority.\nTraining: Combine with resistance training to leverage elevated GH/IGF-1 for tissue growth.\nSleep: Prioritize 7–9 hours of sleep; evening administration may improve recovery rhythms.\nHydration: Stay well-hydrated to support metabolic health and manage water retention."

        product['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs.\nPinch a skinfold (abdomen, thigh, or upper arm).\nInsert needle at 45–90° into subcutaneous tissue.\nInject slowly and steadily; do not massage the site.\nRotate sites systematically (at least 1 inch apart) for each of the 3 daily injections."

        product['references'] = json.dumps([
            {"title": "Endocrine Reviews", "description": "Ghrelin receptor ligands: GHS-R1a activation by GHRP-6", "url": "https://pubmed.ncbi.nlm.nih.gov/15556285"},
            {"title": "Journal of Gerontology", "description": "CD36 and GHRP-6: Cytoprotective effects via receptor interaction", "url": "https://pubmed.ncbi.nlm.nih.gov/22155166"},
            {"title": "J Clin Endocrinol Metab", "description": "Pulsatile GH release and physiological feedback controls", "url": "https://pubmed.ncbi.nlm.nih.gov/12431980"},
            {"title": "J Endocrinol", "description": "GHRP-6 Half-life: Short duration of action", "url": "https://pubmed.ncbi.nlm.nih.gov/3133642"},
            {"title": "Endocrine", "description": "Endocrine effects of GHRPs: Multiple daily dosing effectiveness", "url": "https://pubmed.ncbi.nlm.nih.gov/7744018"},
            {"title": "Am J Physiol", "description": "Dietary timing and GH: Empty stomach requirement", "url": "https://pubmed.ncbi.nlm.nih.gov/10708516"},
            {"title": "Clinical Research", "description": "Lean body mass and GH: Clinical trial outcomes", "url": "https://pubmed.ncbi.nlm.nih.gov/12711689"},
            {"title": "Peptide Research", "description": "Peptide Stability: Storage and Handling", "url": "https://pubmed.ncbi.nlm.nih.gov/24751493"},
            {"title": "CDC", "description": "Safe injection practices and sharps disposal", "url": "https://www.cdc.gov/injectionsafety/ip-guide/index.html"},
            {"title": "Diabetes Care", "description": "Subcutaneous site rotation: Preventing lipohypertrophy", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/"},
            {"title": "Nature", "description": "Ghrelin and appetite: Mechanism of hunger stimulation", "url": "https://pubmed.ncbi.nlm.nih.gov/11270273"},
            {"title": "Molecular Endocrinology", "description": "GHS receptor signaling: Hypothalamic pathways", "url": "https://pubmed.ncbi.nlm.nih.gov/10668045"},
            {"title": "Pharmacological Research", "description": "Cytoprotection and survival signaling", "url": "https://pubmed.ncbi.nlm.nih.gov/21803719"},
            {"title": "Journal of Cardiology", "description": "Cardioprotection: Ischemia/reperfusion injury research", "url": "https://pubmed.ncbi.nlm.nih.gov/16543166"},
            {"title": "Metabolism", "description": "GHRP-6 and Fat Loss: Body composition effects", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
            {"title": "Sleep Research", "description": "GH and Sleep: Slow-wave sleep enhancing effects", "url": "https://pubmed.ncbi.nlm.nih.gov/15541604"},
            {"title": "Neuropharmacology", "description": "Neuroprotection by GHRP-6: CNS research findings", "url": "https://pubmed.ncbi.nlm.nih.gov/23472064"},
            {"title": "Endocrine", "description": "Cortisol and Prolactin safety profile", "url": "https://pubmed.ncbi.nlm.nih.gov/8617309"},
            {"title": "Clinical Endocrinology", "description": "Safety profile and long-term clinical tolerance", "url": "https://pubmed.ncbi.nlm.nih.gov/9536130"},
            {"title": "Nursing Best Practices", "description": "Subcutaneous injection angle and technique", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/"},
            {"title": "CDC Guidance", "description": "Insulin syringe guidance and SQ technique", "url": "https://www.cdc.gov/diabetes/library/features/injection-technique.html"},
            {"title": "PMC Research", "description": "Injection site lipohypertrophy risks", "url": "https://pubmed.ncbi.nlm.nih.gov/26654157"},
            {"title": "Somatostatin Research", "description": "GH feedback and somatostatin regulation", "url": "https://pubmed.ncbi.nlm.nih.gov/8940656"}
        ], ensure_ascii=False)
        
        product['protocol'] = protocol_markdown

with open(data_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)
print("Updated products.json successfully with GHRP-6 (10 mg) protocol.")
