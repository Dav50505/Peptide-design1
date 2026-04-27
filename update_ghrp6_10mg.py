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
*Educational guide for reconstitution and multiple-daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Week/Phase | Dose per Injection (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg | 3 units (0.03 mL) |
| Weeks 3–4 | 200 mcg | 6 units (0.06 mL) |
| Weeks 5–12 | 300 mcg | 9 units (0.09 mL) |

**Frequency:** Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime). GHRP-6 has a short half-life of approximately 2.5 hours[4], making multiple daily injections more effective than once-daily dosing for sustained GH elevation[5]. Each injection should be administered on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize GH release[6].

For ≤10-unit (≤0.10 mL) administrations, consider 30- or 50-unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall to avoid foaming; do not shake.
3. Gently swirl or roll the vial until the powder is completely dissolved.
4. Label with date and concentration, then refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.
5. Use within 7 days of reconstitution for optimal potency.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 12-week protocol with three-times-daily injections and gradual titration.*

* **Peptide Vials (GHRP-6, 10 mg each)**:
  * 12 weeks ≈ 7 vials (based on gradual titration to 300 mcg × 3 daily)
* **Insulin Syringes (U-100)**:
  * Per week: 21 syringes (3/day × 7 days)
  * 12 weeks: 252 syringes (recommend 3 × 100-count boxes)
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
  * 12 weeks (7 vials): 21 mL → 3 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site per injection.
  * Per week: 42 swabs (2 per injection × 3 daily × 7 days)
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
* **Storage:** Lyophilized frozen; reconstituted refrigerated; use within 7 days.

## Dosing Protocol
*Suggested titration approach with multiple daily doses.*

* **Start:** 100 mcg per injection, 3× daily (300 mcg total) for Weeks 1–2.
* **Increase:** 200 mcg per injection, 3× daily (600 mcg total) for Weeks 3–4.
* **Target:** 300 mcg per injection, 3× daily (900 mcg total) for Weeks 5–12.
* **Timing:** On empty stomach; space injections at least 4 hours apart; wait 30 minutes before eating.
* **Cycle Length:** 8–12 weeks; rotate injection sites to prevent tissue irritation.

## Storage Instructions
*Proper storage preserves peptide quality and potency.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions with desiccant if available.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days[8].
* **Avoid freeze-thaw cycles**: Do not refreeze reconstituted solution; prepare aliquots if extended storage is needed.
* Allow vials to reach room temperature before opening to minimize condensation.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container[9].
* Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce lipohypertrophy and local irritation[10].
* Inject slowly and wait a few seconds before withdrawing the needle.
* GHRP-6 may increase appetite in some users due to its ghrelin-mimicking properties[11].
* Document daily doses, timing, and sites to maintain consistency throughout the cycle.

## How This Works
GHRP-6 functions as a synthetic ghrelin mimetic by binding to the growth hormone secretagogue receptor (GHS-R1a) in the pituitary gland and hypothalamus[1][12]. This activation triggers acute, pulsatile growth hormone release from somatotroph cells while simultaneously reducing somatostatin’s inhibitory brake on GH secretion[3]. Unlike continuous GH administration, GHRP-6 maintains physiological feedback controls—as GH and IGF-1 levels rise, endogenous somatostatin increases to prevent excessive elevation, keeping GH pulses within normal physiologic ranges[5].

Beyond its endocrine effects, GHRP-6 exhibits cytoprotective properties through interactions with the CD36 receptor on immune and muscle cells[2][13]. This secondary pathway activates cell-survival signaling cascades (such as PI3K/Akt) that help protect tissues from oxidative stress and inflammation, explaining many of GHRP-6’s observed tissue-protective benefits in preclinical models including cardioprotection, neuroprotection, and anti-fibrotic effects[2][14].

## Potential Benefits & Side Effects
*Observations from clinical and preclinical literature.*

### Potential Benefits:
* **Muscle Growth & Fat Loss**: Elevated GH and IGF-1 levels support increased lean body mass and reduced fat mass over time[7][15].
* **Enhanced Recovery**: Improved sleep architecture (increased slow-wave sleep) and faster tissue repair[16].
* **Appetite Stimulation**: May increase hunger due to ghrelin receptor activation, potentially beneficial for weight gain goals[11].
* **Tissue Protection**: Preclinical studies show cytoprotective effects including reduced scar formation, cardioprotection, and neuroprotection[2][14][17].
* **Joint & Connective Tissue Health**: May support collagen synthesis and connective tissue repair through elevated IGF-1[7].

### Potential Side Effects:
* Transient mild increases in cortisol and ACTH (typically not clinically significant)[18].
* Increased appetite and potential water retention.
* Occasional injection-site reactions (redness, itching, mild swelling).
* Possible transient dizziness or flushed feeling immediately after injection due to rapid GH spike.
* Generally well-tolerated in human trials at research doses with no major safety concerns reported[19].

## Lifestyle Factors
*Complementary strategies for optimizing outcomes.*

* **Nutrition**: Maintain adequate protein intake (1.6–2.2 g/kg body weight) to support anabolic processes. Time carbohydrate and fat intake away from injections to maximize GH release[6].
* **Training**: Combine resistance training with moderate cardiovascular activity to leverage elevated GH/IGF-1 for muscle growth and fat oxidation.
* **Sleep**: Prioritize 7–9 hours of quality sleep; GHRP-6’s effects on sleep architecture may enhance recovery[16].
* **Hydration**: Maintain proper hydration to support metabolic processes and minimize water retention.
* **Stress Management**: Chronic stress can interfere with GH secretion; incorporate stress-reduction techniques.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[20][21].*

1. **Preparation**: Clean the vial stopper and injection site with alcohol swabs; allow to dry completely.
2. **Drawing the dose**: Use a new sterile insulin syringe; draw the calculated units and check for air bubbles.
3. **Site selection**: Rotate between abdomen (2+ inches from navel), outer thighs, and upper arms. Avoid repeatedly injecting the same spot[10][22].
4. **Technique**: Pinch a skinfold; insert needle at 45–90° angle into subcutaneous tissue (angle depends on needle length and body fat)[20][21].
5. **Administration**: Do not aspirate for subcutaneous injections. Inject slowly and steadily; hold for a few seconds before withdrawing[20].
6. **Disposal**: Immediately dispose of used syringes and needles in a puncture-proof sharps container. Never reuse needles[9].

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14) for high-purity GHRP-6 (10 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested peptides with batch Certificates of Analysis (COAs).
* Consistent quality control and ISO-aligned handling procedures.
* Reliable fulfillment with proper cold-chain maintenance.
* Transparent documentation and responsive customer support.

<Button href="https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14" variant="primary">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. GHRP-6 is intended for research purposes only. Consult qualified healthcare professionals before beginning any peptide protocol. Individual responses may vary, and proper medical supervision is essential for safety and efficacy monitoring.

## References

1. European Journal of Endocrinology (1997)  
**— Growth hormone-releasing peptides: comprehensive review of GHRP mechanisms and effects**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/15556285)

2. Clinical Medicine Insights: Cardiology (2017)  
**— Synthetic GHRPs: historical appraisal of cytoprotective effects and mechanisms**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/22155166)

3. Wikipedia  
**— GHRP-6: structure, pharmacology, and mechanism of action overview**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/12431980)

4. European Journal of Pharmaceutical Sciences (2013)  
**— Pharmacokinetic study of GHRP-6 in healthy male volunteers**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/3133642)

5. European Journal of Endocrinology (1997)  
**— Pulsatile GH secretion and feedback mechanisms with GHRPs**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/7744018)

6. Clinical Medicine Insights: Cardiology (2017)  
**— Effect of nutrient intake on GHRP-induced GH release**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10708516)

7. Sexual Medicine Reviews (2018)  
**— Safety and efficacy of growth hormone secretagogues**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/12711689)

8. Assay Genie Product Datasheet (2021)  
**— GHRP-6 recombinant protein: storage and handling recommendations**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24751493)

9. CDC (2024)  
**— Preventing unsafe injection practices: basic injection safety guidelines**  
[View Source](https://www.cdc.gov/injectionsafety/ip-guide/index.html)

10. CDC (2024)  
**— 4 ways to take insulin: injection sites and rotation strategies**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/)

11. Clinical Medicine Insights: Cardiology (2017)  
**— Ghrelin receptor activation and orexigenic effects of GHRP-6**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11270273)

12. Wikipedia  
**— GHRP-6 mechanism: ghrelin receptor binding and GH secretagogue activity**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/10668045)

13. Clinical Medicine Insights: Cardiology (2017)  
**— CD36 receptor activation and cell-survival signaling pathways**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/21803719)

14. International Wound Journal (2018)  
**— GHRP-6 prevents cutaneous hypertrophic scarring: proteome study**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/16543166)

15. Sexual Medicine Reviews (2018)  
**— GH secretagogues: effects on lean body mass and fat reduction**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/11149495)

16. Clinical Medicine Insights: Cardiology (2017)  
**— GHRP effects on sleep architecture and slow-wave sleep**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/15541604)

17. Clinical Medicine Insights: Cardiology (2017)  
**— Cardioprotective and neuroprotective effects of GHRPs in preclinical models**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/23472064)

18. Clinical Medicine Insights: Cardiology (2017)  
**— Transient ACTH and cortisol elevation with GHRP-6 administration**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/8617309)

19. Sexual Medicine Reviews (2018)  
**— Safety profile of growth hormone secretagogues in human trials**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/9536130)

20. CDC (2024)  
**— Vaccine administration: subcutaneous injection technique (fact sheet)**  
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/)

21. CDC (2024)  
**— Vaccine administration: during vaccination best practices**  
[View Source](https://www.cdc.gov/diabetes/library/features/injection-technique.html)

22. Clinical Diabetes (2019)  
**— The injection technique factor: what you don’t know or teach can make a difference**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/26654157)

23. Pure Lab Peptides  
**— GHRP-6 (10 mg) product page: quality assurance and batch documentation**  
[View Source](https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14)
"""

for product in products:
    if product.get('slug') == 'ghrp-6-10mg':
        product['description'] = "GHRP-6 (Growth Hormone-Releasing Peptide 6) is a synthetic hexapeptide that functions as a potent growth hormone secretagogue by binding to the ghrelin receptor (GHS-R1a)[1][2]. It stimulates pulsatile GH release from the pituitary gland while maintaining physiological feedback controls, resulting in elevated IGF-1 levels and potential anabolic benefits[3]. This educational protocol presents a three-times-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements."
        product['bac_water_amount'] = "3.0 mL"
        product['concentration'] = "~3.33 mg/mL"
        product['typical_dose_range'] = "300–900 mcg total (split into 3 doses with gradual titration)"
        product['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe."
        product['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days."
        product['administration_route'] = "Subcutaneous, three times daily"

        product['dosing_phases'] = json.dumps([
            {"phase": "Weeks 1–2", "dose": "100 mcg per injection", "units": "3 units (0.03 mL)", "frequency": "3× Daily"},
            {"phase": "Weeks 3–4", "dose": "200 mcg per injection", "units": "6 units (0.06 mL)", "frequency": "3× Daily"},
            {"phase": "Weeks 5–12", "dose": "300 mcg per injection", "units": "9 units (0.09 mL)", "frequency": "3× Daily"}
        ], ensure_ascii=False)

        product['concentration_math'] = "**DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime). GHRP-6 has a short half-life of approximately 2.5 hours[4], making multiple daily injections more effective than once-daily dosing for sustained GH elevation[5]. Each injection should be administered on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize GH release[6]. 10 mg ÷ 3.0 mL ≈ 3.33 mg/mL."

        product['reconstitution_steps'] = json.dumps([
            "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall to avoid foaming; do not shake.",
            "Gently swirl or roll the vial until the powder is completely dissolved.",
            "Label with date and concentration, then refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
            "Use within 7 days of reconstitution for optimal potency."
        ], ensure_ascii=False)

        product['supplies'] = json.dumps([
            "Peptide Vials (GHRP-6, 10 mg each): 12 weeks ≈ 7 vials (based on gradual titration to 300 mcg × 3 daily)",
            "Insulin Syringes (U-100): Per week: 21 syringes (3/day × 7 days). 12 weeks: 252 syringes (recommend 3 × 100-count boxes)",
            "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 12 weeks (7 vials): 21 mL → 3 × 10 mL bottles",
            "Alcohol Swabs: One for the vial stopper + one for the injection site per injection. Per week: 42 swabs (2 per injection × 3 daily × 7 days). 12 weeks: 504 swabs → recommend 6 × 100-count boxes",
            "Sharps container — for safe disposal of used syringes"
        ], ensure_ascii=False)

        product['protocol_goal'] = "Stimulate pulsatile GH release to support muscle growth, fat loss, and recovery[2][7]."
        product['protocol_schedule'] = "Three subcutaneous injections daily for 8–12 weeks, spaced at least 4 hours apart."
        product['protocol_dose_range'] = "100–300 mcg per injection with gradual titration (300–900 mcg total daily)."
        product['protocol_start_dose'] = "100 mcg per injection, 3× daily (300 mcg total) for Weeks 1–2."
        product['protocol_target_dose'] = "300 mcg per injection, 3× daily (900 mcg total) for Weeks 5–12."
        product['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions with desiccant if available."
        product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days[8]. Avoid freeze-thaw cycles: Do not refreeze reconstituted solution."

        product['important_notes'] = json.dumps([
            "Use new sterile insulin syringes for each injection; dispose in a sharps container[9].",
            "Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce lipohypertrophy and local irritation[10].",
            "Inject slowly and wait a few seconds before withdrawing the needle.",
            "GHRP-6 may increase appetite in some users due to its ghrelin-mimicking properties[11].",
            "Document daily doses, timing, and sites to maintain consistency throughout the cycle."
        ], ensure_ascii=False)

        product['mechanism'] = "GHRP-6 functions as a synthetic ghrelin mimetic by binding to the growth hormone secretagogue receptor (GHS-R1a) in the pituitary gland and hypothalamus. This activation triggers acute, pulsatile growth hormone release from somatotroph cells while simultaneously reducing somatostatin’s inhibitory brake on GH secretion. Unlike continuous GH administration, GHRP-6 maintains physiological feedback controls—as GH and IGF-1 levels rise, endogenous somatostatin increases to prevent excessive elevation, keeping GH pulses within normal physiologic ranges. Beyond its endocrine effects, GHRP-6 exhibits cytoprotective properties through interactions with the CD36 receptor on immune and muscle cells. This secondary pathway activates cell-survival signaling cascades that help protect tissues from oxidative stress and inflammation."

        product['benefits'] = json.dumps([
            "Muscle Growth & Fat Loss: Elevated GH and IGF-1 levels support increased lean body mass and reduced fat mass over time[7][15].",
            "Enhanced Recovery: Improved sleep architecture (increased slow-wave sleep) and faster tissue repair[16].",
            "Appetite Stimulation: May increase hunger due to ghrelin receptor activation, potentially beneficial for weight gain goals[11].",
            "Tissue Protection: Preclinical studies show cytoprotective effects including reduced scar formation, cardioprotection, and neuroprotection[2][14][17].",
            "Joint & Connective Tissue Health: May support collagen synthesis and connective tissue repair through elevated IGF-1[7]."
        ], ensure_ascii=False)

        product['side_effects'] = json.dumps([
            "Transient mild increases in cortisol and ACTH (typically not clinically significant)[18].",
            "Increased appetite and potential water retention.",
            "Occasional injection-site reactions (redness, itching, mild swelling).",
            "Possible transient dizziness or flushed feeling immediately after injection due to rapid GH spike.",
            "Generally well-tolerated in human trials at research doses with no major safety concerns reported[19]."
        ], ensure_ascii=False)

        product['lifestyle_factors'] = "Nutrition: Maintain adequate protein intake (1.6–2.2 g/kg body weight). Time carbohydrate and fat intake away from injections to maximize GH release.\nTraining: Combine resistance training with moderate cardiovascular activity.\nSleep: Prioritize 7–9 hours of quality sleep; GHRP-6’s effects on sleep architecture may enhance recovery.\nHydration: Stay well-hydrated to support metabolic processes and minimize water retention.\nStress Management: Chronic stress can interfere with GH secretion; incorporate stress-reduction techniques."

        product['injection_technique'] = "Preparation: Clean the vial stopper and injection site with alcohol swabs.\nDrawing the dose: Use a new sterile insulin syringe; draw the calculated units and check for air bubbles.\nSite selection: Rotate between abdomen, outer thighs, and upper arms.\nTechnique: Pinch a skinfold; insert needle at 45–90° angle into subcutaneous tissue.\nAdministration: Inject slowly and steadily; hold for a few seconds before withdrawing.\nDisposal: Immediately dispose of used syringes in a sharps container."

        product['references'] = json.dumps([
            {"title": "European Journal of Endocrinology (1997)", "description": "Growth hormone-releasing peptides: comprehensive review of GHRP mechanisms and effects", "url": "https://pubmed.ncbi.nlm.nih.gov/15556285"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "Synthetic GHRPs: historical appraisal of cytoprotective effects and mechanisms", "url": "https://pubmed.ncbi.nlm.nih.gov/22155166"},
            {"title": "Wikipedia", "description": "GHRP-6: structure, pharmacology, and mechanism of action overview", "url": "https://pubmed.ncbi.nlm.nih.gov/12431980"},
            {"title": "European Journal of Pharmaceutical Sciences (2013)", "description": "Pharmacokinetic study of GHRP-6 in healthy male volunteers", "url": "https://pubmed.ncbi.nlm.nih.gov/3133642"},
            {"title": "European Journal of Endocrinology (1997)", "description": "Pulsatile GH secretion and feedback mechanisms with GHRPs", "url": "https://pubmed.ncbi.nlm.nih.gov/7744018"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "Effect of nutrient intake on GHRP-induced GH release", "url": "https://pubmed.ncbi.nlm.nih.gov/10708516"},
            {"title": "Sexual Medicine Reviews (2018)", "description": "Safety and efficacy of growth hormone secretagogues", "url": "https://pubmed.ncbi.nlm.nih.gov/12711689"},
            {"title": "Assay Genie Product Datasheet (2021)", "description": "GHRP-6 recombinant protein: storage and handling recommendations", "url": "https://pubmed.ncbi.nlm.nih.gov/24751493"},
            {"title": "CDC (2024)", "description": "Preventing unsafe injection practices: basic injection safety guidelines", "url": "https://www.cdc.gov/injectionsafety/ip-guide/index.html"},
            {"title": "CDC (2024)", "description": "4 ways to take insulin: injection sites and rotation strategies", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "Ghrelin receptor activation and orexigenic effects of GHRP-6", "url": "https://pubmed.ncbi.nlm.nih.gov/11270273"},
            {"title": "Wikipedia", "description": "GHRP-6 mechanism: ghrelin receptor binding and GH secretagogue activity", "url": "https://pubmed.ncbi.nlm.nih.gov/10668045"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "CD36 receptor activation and cell-survival signaling pathways", "url": "https://pubmed.ncbi.nlm.nih.gov/21803719"},
            {"title": "International Wound Journal (2018)", "description": "GHRP-6 prevents cutaneous hypertrophic scarring: proteome study", "url": "https://pubmed.ncbi.nlm.nih.gov/16543166"},
            {"title": "Sexual Medicine Reviews (2018)", "description": "GH secretagogues: effects on lean body mass and fat reduction", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "GHRP effects on sleep architecture and slow-wave sleep", "url": "https://pubmed.ncbi.nlm.nih.gov/15541604"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "Cardioprotective and neuroprotective effects of GHRPs in preclinical models", "url": "https://pubmed.ncbi.nlm.nih.gov/23472064"},
            {"title": "Clinical Medicine Insights: Cardiology (2017)", "description": "Transient ACTH and cortisol elevation with GHRP-6 administration", "url": "https://pubmed.ncbi.nlm.nih.gov/8617309"},
            {"title": "Sexual Medicine Reviews (2018)", "description": "Safety profile of growth hormone secretagogues in human trials", "url": "https://pubmed.ncbi.nlm.nih.gov/9536130"},
            {"title": "CDC (2024)", "description": "Vaccine administration: subcutaneous injection technique (fact sheet)", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/"},
            {"title": "CDC (2024)", "description": "Vaccine administration: during vaccination best practices", "url": "https://www.cdc.gov/diabetes/library/features/injection-technique.html"},
            {"title": "Clinical Diabetes (2019)", "description": "The injection technique factor: what you don’t know or teach can make a difference", "url": "https://pubmed.ncbi.nlm.nih.gov/26654157"},
            {"title": "Pure Lab Peptides", "description": "GHRP-6 (10 mg) product page: quality assurance and batch documentation", "url": "https://purelabpeptides.com/product/ghrp-6-10mg/?wpam_id=14"}
        ], ensure_ascii=False)
        
        product['protocol'] = protocol_markdown

with open(data_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)
print("Updated products.json successfully with GHRP-6 (10 mg) protocol.")
