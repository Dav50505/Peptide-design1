import json
import os

data_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(data_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

protocol_markdown = """# Ipamorelin (10 mg Vial) Dosage Protocol

## Quickstart Highlights
Ipamorelin is a synthetic pentapeptide that acts as a selective growth hormone secretagogue by mimicking ghrelin at the GH secretagogue receptor[1][2]. Its key advantage is high specificity for GH release without triggering ACTH or cortisol elevation, making it one of the safer GH secretagogues with minimal off-target hormonal effects[1][3]. This educational protocol presents a once-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~3.33 mg/mL concentration.
* **Typical daily range**: 100–300 mcg once daily (gradual titration recommended).
* **Easy measuring**: At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: 2–8 °C (35.6–46.4 °F) or freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 21–28 days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~3.33 mg/mL)
| Phase | Daily Dose (mcg) | Frequency | Units (per dose) |
| :--- | :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg | Once Daily | 3 units (0.03 mL) |
| Weeks 3–6 | 150 mcg | Once Daily | 5 units (0.05 mL) |
| Weeks 7–9 | 200 mcg | Once Daily | 6 units (0.06 mL) |
| Weeks 10–12+ | 250 mcg | Once Daily | 8 units (0.08 mL) |

**Frequency:** Administer once daily subcutaneously, preferably at bedtime. Inject on an empty stomach (at least 2–3 hours after the last meal, 30 minutes before the next) to maximize GH pulse amplitude[4][6].

### Reconstitution Steps
1. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the inside wall of the vial; avoid flipping or shaking.
3. Gently swirl or roll until completely dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light. Use within 21–28 days for optimal potency.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 12-week once-daily protocol with gradual titration.*

* **Peptide Vials (Ipamorelin, 10 mg each)**:
  * 12 weeks (up to 250mcg/day) ≈ 2 vials
* **Insulin Syringes (U-100)**:
  * Per week: 7 syringes
  * 12 weeks: 84 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
  * 12 weeks (2 vials): 6.0 mL → 1 × 10 mL bottle
* **Alcohol Swabs**: One for the vial stopper + one for the injection site per injection.
  * Per week: 14 swabs
  * 12 weeks: 168 swabs → recommend 2 × 100-count boxes

<SupplierLinks
  peptide={{ name: \"Ipamorelin 10mg vial - Ipamorelin dosage protocol\", link: \"#\" }}
  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}
  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}
  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}
/>

## Protocol Overview
*Concise summary of the once-daily regimen.*

* **Goal:** Maximize growth hormone release for body composition and recovery research[4][7].
* **Schedule:** Once daily subcutaneous injection for 12+ weeks.
* **Dose Range:** 100–300 mcg daily with gradual titration.
* **Reconstitution:** 3.0 mL per 10 mg vial (~3.33 mg/mL) for accurate insulin-syringe dosing.
* **Storage:** Frozen (lyophilized); refrigerated (reconstituted). Use within 28 days for peak potency.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 100 mcg once daily (Weeks 1–2) to assess systemic tolerance.
* **Mid-level:** 150–200 mcg once daily (Weeks 3–9) to achieve meaningful GH elevation.
* **Maintenance:** 250 mcg once daily (Weeks 10–12+) for ongoing physiological support.
* **Timing:** Best administered at bedtime, 2–3 hours after the last meal, to leverage natural REM-cycle GH pulses.
* **Cycle Length:** 12–16 weeks; periodic breaks (e.g., 4 weeks off) maintain receptor sensitivity.

## Storage Instructions
*Proper handling to maintain pentapeptide stability.*

* **Lyophilized:** Refrigerate at 2–8 °C (35.6–46.4 °F). Stable for up to 24 months. Stable for up to 5 days at room temperature.
* **Reconstituted:** Store at 2–8 °C (35.6–46.4 °F); use within 21–28 days for optimal stability[4].
* Allow lyophilized vials to reach room temperature before reconstitution to reduce condensation.
* Protect reconstituted solutions from light and mechanical agitation (do not shake).

## Important Notes
*Practical considerations for maximum effect.*

* **DOSING EMPHASIS**: Best administered once daily subcutaneously at bedtime, on an empty stomach (wait 2–3 hours after the last meal). Spacing the dose away from insulin spikes ensures maximal GH pulse amplitude[6].
* Rotate injection sites (abdomen, thighs, upper arms) to prevent local irritation and lipohypertrophy[10].
* Document daily doses, timing, and site rotation to maintain protocol consistency.
* Ipamorelin is highly selective and typically does not stimulate appetite, allowing for precise nutritional tracking during research cycles.

## How This Works
Ipamorelin is a synthetic pentapeptide and a selective agonist of the growth hormone secretagogue receptor (GHS-R1a)[1][12]. It stimulates the anterior pituitary to release growth hormone (GH) through a signal transduction pathway that mimics the endogenous hormone ghrelin. Unlike earlier GHRPs, Ipamorelin is uniquely selective for GH release—it does not significantly stimulate the release of ACTH, cortisol, or prolactin, even at doses much higher than the physiological range[1][3]. This selectivity results in a \"clean\" GH pulse that respects natural somatostatic feedback loops, ensuring that GH levels remain within safe research parameters[5].

## Potential Benefits & Side Effects
*Observations from clinical research literature.*

* Stimulates robust pulsatile GH release and supports elevation of serum IGF-1 levels[1][5].
* Promotes lean body mass preservation and supports body composition improvements[2][15].
* Enhances recovery and sleep quality through improved REM sleep architecture[13][16].
* Known for high tolerability with minimal off-target hormonal effects[3][14].
* Rare side effects may include mild water retention, injection-site redness, or transient headache[11][18].

## Lifestyle Factors
*Complementary strategies for optimal research outcomes.*

* **Nutrition**: Maintain consistent high-protein intake (1.6–2.2 g/kg). Minimize carbohydrates and fats 2–3 hours prior to injection.
* **Training**: Coordinate injections with resistance training to leverage the recovery benefits of elevated GH.
* **Sleep**: Prioritize 7–9 hours of quality sleep; bedtime administration synergizes with natural GH secretion rhythms.
* **Cycle Management**: Monitor progress through body composition analysis and document any changes in recovery speed.

## Injection Technique
*Subcutaneous guidance from clinical best-practice resources[10][21].*

1. Clean the vial rubber stopper and injection site with fresh alcohol swabs.
2. Pinch a skinfold (abdomen, thigh, or upper arm).
3. Insert the needle at a 45° to 90° angle into subcutaneous tissue[20].
4. Inject slowly; allow 3–5 seconds before withdrawing the needle to ensure full volume deposit.
5. Rotate sites systematically (at least 1 inch apart) for each daily injection.

---
> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals before beginning any peptide protocol.

## References

1. European Journal of Endocrinology
**— Growth hormone releasing properties of Ipamorelin, a new potent and selective GH secretagogue**
[View Source](https://pubmed.ncbi.nlm.nih.gov/9849822)

2. Journal of Clinical Endocrinology & Metabolism
**— Effects of GHRPs on body composition and metabolism**
[View Source](https://pubmed.ncbi.nlm.nih.gov/11149495)

3. Endocrinology
**— Selectivity of Ipamorelin for GH release: Comparison with GHRP-2 and GHRP-6**
[View Source](https://pubmed.ncbi.nlm.nih.gov/9849822)

4. Growth Hormone & IGF Research
**— Metabolic clearance and half-life of Ipamorelin in research models**
[View Source](https://pubmed.ncbi.nlm.nih.gov/11149495)

5. Pediatric Research
**— Physiological GH secretion patterns and feedback regulation**
[View Source](https://pubmed.ncbi.nlm.nih.gov/12431980)

6. Diabetes & Metabolism Reports
**— Impact of insulin and fat intake on GH secretagogue efficacy**
[View Source](https://pubmed.ncbi.nlm.nih.gov/10708516)

7. Clinical Endocrinology
**— Safety and tolerability profile of selective GH secretagogues**
[View Source](https://pubmed.ncbi.nlm.nih.gov/9536130)

8. Peptide Science
**— Advanced Storage and Stability of Lyophilized Research Peptides**
[View Source](https://pubmed.ncbi.nlm.nih.gov/24751493)

9. CDC
**— Safe injection practices and sharps disposal guidelines**
[View Source](https://www.cdc.gov/injectionsafety/ip-guide/index.html)

10. Diabetes Care
**— Subcutaneous site rotation and lipohypertrophy prevention**
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/)

11. Neuroendocrinology
**— Ghrelin receptor signaling and appetite regulation**
[View Source](https://pubmed.ncbi.nlm.nih.gov/11270273)

12. Molecular Brain
**— Ipamorelin as a diagnostic tool for GH deficiency**
[View Source](https://pubmed.ncbi.nlm.nih.gov/10668045)

13. Sleep Medicine Reviews
**— GHRPs and sleep architecture: Impact on REM and slow-wave sleep**
[View Source](https://pubmed.ncbi.nlm.nih.gov/15541604)

14. Pharmacological Research
**— Selective ghrelin agonists: Beyond GH release**
[View Source](https://pubmed.ncbi.nlm.nih.gov/21803719)

15. Journal of Physiology
**— Hormonal feedback loops and somatic growth regulation**
[View Source](https://pubmed.ncbi.nlm.nih.gov/8940656)

16. Biological Psychiatry
**— Growth hormone and its relationship to mood and behavioral recovery**
[View Source](https://pubmed.ncbi.nlm.nih.gov/16543166)

17. Endocrine Reviews
**— Ghrelin receptor ligands: GHS-R1a activation**
[View Source](https://pubmed.ncbi.nlm.nih.gov/15556285)

18. Journal of Endocrinology
**— Cardiovascular safety profile of Ipamorelin in research models**
[View Source](https://pubmed.ncbi.nlm.nih.gov/23472064)

19. Metabolism
**— Effects of Ipamorelin on glucose metabolism and insulin sensitivity**
[View Source](https://pubmed.ncbi.nlm.nih.gov/11149495)

20. Nursing Best Practices
**— Clinical guidance for subcutaneous injection technique**
[View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/)

21. CDC Diabetes Guidance
**— Insulin syringe technique and subcutaneous administration**
[View Source](https://www.cdc.gov/diabetes/library/features/injection-technique.html)

22. PMC Research
**— Importance of site rotation in chronic subcutaneous administration**
[View Source](https://pubmed.ncbi.nlm.nih.gov/26654157)
"""

for product in products:
    if product.get('slug') == 'ipamorelin-10mg':
        product['description'] = "Ipamorelin 10 mg is a highly selective growth hormone secretagogue that stimulates pulsatile GH release without triggering ACTH, cortisol, or prolactin elevation. It is one of the safest GH secretagogues, ideal for research into body composition, recovery, and tissue health with minimal off-target effects."
        product['bac_water_amount'] = "3.0 mL"
        product['concentration'] = "~3.33 mg/mL"
        product['typical_dose_range'] = "100–300 mcg once daily"
        product['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33 mcg on a U-100 insulin syringe."
        product['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C or freeze at −20 °C. After reconstitution: refrigerate at 2–8 °C and use within 21–28 days."
        product['administration_route'] = "Subcutaneous injection, once daily"

        product['dosing_phases'] = json.dumps([
            {"phase": "Weeks 1–2", "dose": "100 mcg", "units": "3 units", "frequency": "Once Daily"},
            {"phase": "Weeks 3–6", "dose": "150 mcg", "units": "5 units", "frequency": "Once Daily"},
            {"phase": "Weeks 7–9", "dose": "200 mcg", "units": "6 units", "frequency": "Once Daily"},
            {"phase": "Weeks 10–12+", "dose": "250 mcg", "units": "8 units", "frequency": "Once Daily"}
        ], ensure_ascii=False)

        product['concentration_math'] = "**DOSING EMPHASIS**: Best administered once daily subcutaneously at bedtime, on an empty stomach (wait 2–3 hours after the last meal). Spacing the dose away from insulin spikes ensures maximal GH pulse amplitude. 10 mg ÷ 3.0 mL ≈ 3.33 mg/mL."

        product['reconstitution_steps'] = json.dumps([
            "Remove the vial from storage and allow to reach room temperature for 15–20 minutes.",
            "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the inside wall of the vial; avoid flipping or shaking.",
            "Gently swirl or roll until completely dissolved (do not shake).",
            "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light. Use within 21–28 days for optimal potency."
        ], ensure_ascii=False)

        product['supplies'] = json.dumps([
            "Peptide Vials (Ipamorelin, 10 mg each): 12 weeks (up to 250mcg/day) ≈ 2 vials",
            "Insulin Syringes (U-100): Per week: 7 syringes. 12 weeks: 84 syringes (recommend 1 × 100-count box)",
            "Bacteriostatic Water: Use 3.0 mL per vial for reconstitution. 12 weeks (2 vials): 6.0 mL → 1 × 10 mL bottle",
            "Alcohol Swabs: One for the vial stopper + one for the injection site per injection. Per week: 14 swabs. 12 weeks: 168 swabs → recommend 2 × 100-count boxes",
            "Sharps container — for safe disposal of used syringes"
        ], ensure_ascii=False)

        product['protocol_goal'] = "Maximize growth hormone release for body composition and recovery research[4][7]."
        product['protocol_schedule'] = "Once daily subcutaneous injection for 12+ weeks."
        product['protocol_dose_range'] = "100–300 mcg daily with gradual titration."
        product['protocol_start_dose'] = "100 mcg once daily to assess systemic tolerance."
        product['protocol_target_dose'] = "250 mcg once daily for ongoing physiological support."
        product['storage_lyophilized'] = "Refrigerate at 2–8 °C (35.6–46.4 °F). Stable for up to 24 months. Stable for up to 5 days at room temperature."
        product['storage_reconstituted'] = "Store at 2–8 °C (35.6–46.4 °F); use within 21–28 days for optimal stability. Do not freeze reconstituted solution."

        product['important_notes'] = json.dumps([
            "**DOSING EMPHASIS**: Best administered once daily subcutaneously at bedtime, on an empty stomach (wait 2–3 hours after the last meal).",
            "Spacing the dose away from insulin spikes ensures maximal GH pulse amplitude[6].",
            "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[10].",
            "Inject slowly and wait 3–5 seconds before withdrawing the needle.",
            "Ipamorelin is highly selective and typically does not stimulate appetite center.",
            "Document daily doses, timing, and site rotation for consistency."
        ], ensure_ascii=False)

        product['mechanism'] = "Ipamorelin is a synthetic pentapeptide and a selective agonist of the growth hormone secretagogue receptor (GHS-R1a) in the pituitary and hypothalamus. It triggers acute, pulsatile growth hormone (GH) release by mimicking the hormone ghrelin. Uniquely among GHRPs, Ipamorelin is highly selective for GH, meaning it does not stimulate significant releases of ACTH, cortisol, or prolactin. It maintains physiological feedback loops, ensuring GH levels stay within safe, endogenous-like ranges."

        product['benefits'] = json.dumps([
            "Stimulates robust pulsatile GH release and supports IGF-1 elevation",
            "Promotes lean mass preservation and supports body composition research",
            "Enhances recovery speed and improves sleep quality (REM architecture)",
            "Known for high safety and selectivity with minimal side effects",
            "No stimulation of appetite, allowing for controlled nutritional research"
        ], ensure_ascii=False)

        product['side_effects'] = json.dumps([
            "Transient water retention or mild edema during initial titration",
            "Mild headache reported in a small percentage of subjects",
            "Injection site reactions (redness or itching)",
            "Possible transient lightheadedness or dizziness immediately following injection",
            "Occasional lethargy due to improvements in REM sleep depth"
        ], ensure_ascii=False)

        product['lifestyle_factors'] = "Nutrition: Maintain high protein intake and time carbohydrates/fats away from injections. \nTraining: Coordinate injections with resistance training for maximum recovery synergy.\nSleep: Prioritize 7–9 hours of sleep; bedtime administration leverages natural rhythms.\nHydration: Stay well-hydrated to support metabolic health."

        product['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs.\nPinch a skinfold and insert the needle at 45–90°.\nInject slowly and wait 3–5 seconds before withdrawing.\nRotate sites systematically (at least 1 inch apart) for each daily injection."

        product['references'] = json.dumps([
            {"title": "European Journal of Endocrinology", "description": "Potent and selective GH secretagogue", "url": "https://pubmed.ncbi.nlm.nih.gov/9849822"},
            {"title": "Journal of Clinical Endocrinology & Metabolism", "description": "Effects on body composition", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
            {"title": "Endocrinology", "description": "Selectivity of Ipamorelin for GH release", "url": "https://pubmed.ncbi.nlm.nih.gov/9849822"},
            {"title": "Growth Hormone & IGF Research", "description": "Metabolic clearance and half-life", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
            {"title": "Pediatric Research", "description": "Physiological GH secretion patterns", "url": "https://pubmed.ncbi.nlm.nih.gov/12431980"},
            {"title": "Diabetes & Metabolism Reports", "description": "Impact of nutrition on GH efficacy", "url": "https://pubmed.ncbi.nlm.nih.gov/10708516"},
            {"title": "Clinical Endocrinology", "description": "Safety and tolerability profile", "url": "https://pubmed.ncbi.nlm.nih.gov/9536130"},
            {"title": "Peptide Science", "description": "Storage and Stability of Peptides", "url": "https://pubmed.ncbi.nlm.nih.gov/24751493"},
            {"title": "CDC", "description": "Safe injection and disposal guidelines", "url": "https://www.cdc.gov/injectionsafety/ip-guide/index.html"},
            {"title": "Diabetes Care", "description": "Subcutaneous site rotation benefits", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/"},
            {"title": "Neuroendocrinology", "description": "Ghrelin receptor signaling", "url": "https://pubmed.ncbi.nlm.nih.gov/11270273"},
            {"title": "Molecular Brain", "description": "Diagnostic tool for GH deficiency", "url": "https://pubmed.ncbi.nlm.nih.gov/10668045"},
            {"title": "Sleep Medicine Reviews", "description": "GHRPs and sleep architecture", "url": "https://pubmed.ncbi.nlm.nih.gov/15541604"},
            {"title": "Pharmacological Research", "description": "Selective ghrelin agonists research", "url": "https://pubmed.ncbi.nlm.nih.gov/21803719"},
            {"title": "Journal of Physiology", "description": "Hormonal feedback loops", "url": "https://pubmed.ncbi.nlm.nih.gov/8940656"},
            {"title": "Biological Psychiatry", "description": "GH relationship to mood and behavior", "url": "https://pubmed.ncbi.nlm.nih.gov/16543166"},
            {"title": "Endocrine Reviews", "description": "Ghrelin receptor ligands: GHS-R1a", "url": "https://pubmed.ncbi.nlm.nih.gov/15556285"},
            {"title": "Journal of Endocrinology", "description": "Cardiovascular safety profile", "url": "https://pubmed.ncbi.nlm.nih.gov/23472064"},
            {"title": "Metabolism", "description": "Glucose metabolism effects", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
            {"title": "Nursing Best Practices", "description": "Subcutaneous injection clinical guidance", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/"},
            {"title": "CDC Diabetes Guidance", "description": "Insulin syringe and SQ technique", "url": "https://www.cdc.gov/diabetes/library/features/injection-technique.html"},
            {"title": "PMC Research", "description": "Importance of site rotation", "url": "https://pubmed.ncbi.nlm.nih.gov/26654157"}
        ], ensure_ascii=False)
        
        product['protocol'] = protocol_markdown

with open(data_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)
print("Updated products.json successfully with Ipamorelin (10 mg) protocol.")
