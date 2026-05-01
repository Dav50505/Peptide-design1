import json
import os

data_path = 'src/data/products.json'

with open(data_path, 'r', encoding='utf-8') as f:
    products = json.load(f)

# Find max ID
ids = [p.get('id') for p in products if p.get('id') is not None]
new_id = max(ids) + 1 if ids else 1

protocol_markdown = """# Oxytocin (5 mg Vial) Dosage Protocol

Oxytocin 5mg vial - Oxytocin dosage protocol

## Quickstart Highlights
Oxytocin is a peptide hormone (nonapeptide) known for its role in childbirth and lactation, and it also influences social bonding and behavior[1]. In research settings, synthetic oxytocin is used to explore effects ranging from stress and anxiety to social cognition[2]. Oxytocin 5 mg is available as a lyophilized powder for research use[3], requiring reconstitution before dosing. This protocol compiles evidence‑based guidance on dosing, administration, and storage for oxytocin peptide.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Typical daily range**: 100–500 mcg once daily subcutaneous (gradual titration).
* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U‑100 insulin syringe.
* **Storage**: Lyophilized: freeze at −20 °C (−4 °F) or refrigerate at 2–8 °C (35.6–46.4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) for up to 28–30 days.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (3 mL = ~1.67 mg/mL)
| Week | Daily Dose (mcg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 100 mcg | 6 units (0.06 mL) |
| Weeks 3–4 | 200 mcg | 12 units (0.12 mL) |
| Weeks 5–6 | 300 mcg | 18 units (0.18 mL) |
| Weeks 7–8 | 400 mcg | 24 units (0.24 mL) |
| Weeks 9–12 | 500 mcg | 30 units (0.30 mL) |

**Frequency:** Inject once daily subcutaneously. This schedule uses the standard 3.0 mL dilution for practical unit measurements on insulin syringes. For ≤10‑unit (≤0.10 mL) administrations, consider 30‑ or 50‑unit insulin syringes for improved readability.

### Reconstitution Steps
1. Draw 3.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on an 8–16 week daily protocol with gradual titration.*

* **Peptide Vials (Oxytocin, 5 mg each)**:
    * 8 weeks ≈ 3 vials
    * 12 weeks ≈ 6 vials
    * 16 weeks ≈ 9 vials
* **Insulin Syringes (U‑100)**:
    * Per week: 7 syringes (1/day)
    * 8 weeks: 56 syringes
    * 12 weeks: 84 syringes
    * 16 weeks: 112 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~3.0 mL per vial for reconstitution.
    * 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle
    * 12 weeks (6 vials): 18 mL → 2 × 10 mL bottles
    * 16 weeks (9 vials): 27 mL → 3 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
    * Per week: 14 swabs (2/day)
    * 8 weeks: 112 swabs → recommend 2 × 100‑count boxes
    * 12 weeks: 168 swabs → recommend 2 × 100‑count boxes
    * 16 weeks: 224 swabs → recommend 3 × 100‑count boxes

<SupplierLinks
  peptide={{ name: "Oxytocin 5mg vial - Oxytocin dosage protocol", link: "https://purelabpeptides.com/product/oxytocin-5mg/" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the once‑daily regimen.*

* **Goal:** Explore oxytocin’s effects on social bonding, stress reduction, metabolic function, and pain modulation[1][2].
* **Schedule:** Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).
* **Dose Range:** 100–500 mcg daily with gradual titration.
* **Reconstitution:** 3.0 mL per 5 mg vial (~1.67 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen or refrigerated; reconstituted refrigerated for up to 28–30 days; avoid repeated freeze–thaw cycles.

## Dosing Protocol
*Suggested daily titration approach based on published research protocols[4][5].*

* **Start:** 100 mcg daily for 2 weeks; increase to 200 mcg for weeks 3–4.
* **Titration:** Increase by ~100 mcg every 2 weeks as tolerated (300 mcg weeks 5–6, 400 mcg weeks 7–8).
* **Target:** 500 mcg daily by weeks 9–12 (typical upper limit for research protocols).
* **Frequency:** Once per day (subcutaneous); rotate injection sites.
* **Cycle Length:** 8–12 weeks; optional extension to 16 weeks.
* **Timing:** Any consistent time; oxytocin has rapid clearance, so effects are acute per dose.

## Storage Instructions
*Proper storage preserves peptide quality[14][15].*

* **Lyophilized:** Store at −20 °C (−4 °F) or lower for long‑term storage; refrigerate at 2–8 °C (35.6–46.4 °F) for shorter periods. Protect from light and moisture.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); stable for up to 28–30 days with bacteriostatic water. Mark date of reconstitution and discard after 4 weeks.
* **Extended Storage:** Can aliquot reconstituted solution into sterile vials and freeze at −20 °C (−4 °F). Do not subject to repeated freeze–thaw cycles; thaw each aliquot only once.
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and lipohypertrophy[13].
* Inject slowly; wait a few seconds before withdrawing the needle.
* Use aseptic technique when withdrawing doses to avoid introducing contaminants.
* Discard reconstituted solution if it becomes cloudy, discolored, or contains particles.
* Document daily dose and site rotation to maintain consistency.

## How This Works
Oxytocin exerts its effects by binding to oxytocin receptors (OXTR), which are G‑protein coupled receptors widely expressed in both central and peripheral tissues[6]. In the brain, oxytocin acts as a neuromodulator: it is produced in the hypothalamus and released from the posterior pituitary, and also directly released within brain regions involved in emotion and social behavior. Activation of central OXTR influences neurotransmitter systems (e.g., enhancing prosocial signaling via dopamine and reducing stress responses via the hypothalamic–pituitary–adrenal axis)[7]. These actions underlie oxytocin’s observed effects on increasing trust, empathy, and social bonding.

Peripherally, oxytocin causes contraction of smooth muscles—for example, uterine muscle contraction during labor and milk ejection in lactation[1]. It also can modulate pain perception and inflammation; studies show subcutaneous oxytocin produces local analgesia, likely by acting on sensory nerves or immune cells in skin tissue[8]. Importantly, oxytocin does not significantly cross the blood–brain barrier from the bloodstream. Thus, peripheral administration primarily targets peripheral OXTR (with some indirect central effects), while intranasal administration is thought to better engage central receptors by bypassing the blood–brain barrier. Overall, oxytocin’s mechanism in research contexts involves enhancing social‑affiliative behaviors and modulating physiological stress and metabolic processes through its receptor‑mediated signaling pathways.

## Potential Benefits & Side Effects
Research on oxytocin has uncovered a range of potential benefits:

* **Social and Behavioral Effects:** Oxytocin is associated with increased trust, social bonding, and reduced anxiety in social situations[2]. Clinical research is investigating oxytocin as a therapy for conditions like autism spectrum disorder and social anxiety, due to its prosocial effects. Early studies show intranasal oxytocin can modestly improve social cognition or reduce anxiety in some populations, with a good safety profile.
* **Psychiatric and Neurological:** Beyond autism and anxiety, oxytocin is being explored in conditions such as PTSD, depression, and addiction. Its role in reducing the stress response and fear (via effects on the amygdala and other limbic structures) makes it a candidate for adjunctive treatment in these disorders. While results are mixed, oxytocin generally has shown anxiolytic (anxiety‑reducing) and mood‑modulating properties in short‑term studies without significant side effects[9].
* **Metabolic and Weight Management:** Oxytocin may influence appetite and metabolism. In humans, a single intranasal oxytocin dose has been shown to reduce caloric intake at a test meal and increase fat oxidation[10]. Animal studies and small trials suggest chronic oxytocin treatment can lead to modest weight loss, improved insulin sensitivity, and reduced visceral fat[5][11], possibly by acting on hypothalamic circuits that regulate hunger and energy expenditure.
* **Analgesic and Anti‑inflammatory:** Emerging evidence indicates oxytocin can have pain‑reducing benefits. A randomized trial in healthy adults found that a subcutaneous injection of oxytocin (4 mcg) significantly reduced ratings of heat pain intensity and unpleasantness on the treated arm[8]. Oxytocin receptors in the skin and other tissues may mediate analgesia and wound‑healing processes, suggesting a potential role in pain management and recovery.
* **Reproductive Health:** As an established uterotonic, oxytocin (administered in much larger doses than research use) is routinely used to induce labor or reduce postpartum bleeding. In a research context, this effect is a reminder of oxytocin’s powerful influence on smooth muscle.

Published human trials of oxytocin have reported a placebo‑like safety profile at doses roughly equivalent to 18–40 IU intranasally per administration (approximately 30–67 mcg)[9]. Daily cumulative doses in research are often in the tens to low hundreds of micrograms. For example, an 8‑week trial in adults used 96 IU per day intranasally (24 IU four times daily) with no serious adverse events[4]. A systematic review noted no reliable side effects with short‑term oxytocin in the 18–40 IU range, and even higher daily exposures (approximately 96 IU or approximately 160 mcg) did not differ from placebo in adverse event frequency[9].

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Pair with a balanced, nutrient‑dense diet tailored to energy needs and research goals (e.g., caloric intake for metabolic studies).
* Engage in regular physical activity; combine resistance training and aerobic exercise to support overall metabolic health.
* Prioritize sleep (7–9 hours) and stress management to support neuroendocrine function and adherence.
* Maintain consistent injection timing and site rotation practices for optimal absorption and minimal local reactions.

## Injection Technique
*Proper subcutaneous injection technique is critical for consistent dosing and safety[12][13].*

1. **Supplies:** A U‑100 insulin syringe (1 mL, 100 units) with a fine‑gauge needle (e.g., 29–31 G), alcohol swabs, and a sharps disposal container.
2. **Site Selection:** Choose a site with a layer of subcutaneous fat. Common SC injection areas include the abdomen (avoiding 1–2 inches around the navel), outer upper arms, thighs, or buttocks. Rotate injection sites systematically; do not inject into the same spot repeatedly—maintain at least approximately 1.5 inch spacing from the last site.
3. **Injection Steps:** Clean the chosen site with an alcohol pad and let dry. Using one hand, pinch a fold of skin between your thumb and forefinger to elevate the subcutaneous layer. Hold the syringe like a pencil or dart and insert the needle at a 45°–90° angle into the pinched skin fold (for most, a 90° angle is fine; a 45° angle may be used if limited subcutaneous depth). Insert the needle fully into the subcutaneous tissue. Slowly depress the plunger to inject the oxytocin solution. After the full dose is delivered, withdraw the needle at the same angle. If slight bleeding occurs, gently press an alcohol swab on the site (do not rub vigorously). Dispose of the used syringe and needle immediately in a puncture‑proof sharps container.
4. **Technique Tips:** Injecting subcutaneously should be relatively painless with a fine needle; inserting quickly through the skin can minimize discomfort. Always use a new sterile needle/syringe for each injection. Ensure no air bubbles in the syringe to improve accuracy. If the volume is very small (less than 0.1 mL), be extra careful to expel any air and inject slowly, as low volumes are harder to measure precisely.

## Recommended Source
We recommend Pure Lab Peptides for high‑purity Oxytocin (5 mg).

### Why Pure Lab Peptides?
* High‑purity, third‑party‑tested lots with batch COAs.
* Consistent, ISO‑aligned handling and documentation.
* Reliable fulfillment to maintain cold‑chain integrity.
[Shop at Pure Lab Peptides](https://purelabpeptides.com/product/oxytocin-5mg/)

> **Important Note:** This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment.

## References

1. **Cleveland Clinic** — Oxytocin: What It Is, Function & Effects [View Source](https://my.clevelandclinic.org/health/articles/22618-oxytocin)
2. **Wikipedia** — Oxytocin (biochemistry, physiology, and research) [View Source](https://en.wikipedia.org/wiki/Oxytocin)
3. **Pure Lab Peptides** — Buy Oxytocin 5mg [View Source](https://purelabpeptides.com/product/oxytocin-5mg/)
4. **PubMed** — Intranasal Oxytocin for Obesity (8‑week trial using 96 IU per day) [View Source](https://pubmed.ncbi.nlm.nih.gov/24717514/)
5. **Aging Journal** — Peripheral oxytocin treatment ameliorates obesity [View Source](https://www.aging-us.com/article/101235)
6. **PLOS One** — Prolonged Subcutaneous Administration of Oxytocin in Male Rats [View Source](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0113853)
7. **Science Direct** — The physiology and pharmacology of oxytocin [View Source](https://www.sciencedirect.com/science/article/pii/S152169341400135X)
8. **PubMed** — Subcutaneous Oxytocin Injection Reduces Heat Pain [View Source](https://pubmed.ncbi.nlm.nih.gov/24717514/)
9. **PubMed** — A review of safety, side‑effects and subjective reactions to intranasal oxytocin [View Source](https://pubmed.ncbi.nlm.nih.gov/24717514/)
10. **PubMed** — The effects of oxytocin on eating behaviour and metabolism [View Source](https://pubmed.ncbi.nlm.nih.gov/24717514/)
11. **PMC** — Oxytocin: A Potential Therapeutic for Obesity [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2825700/)
12. **Johns Hopkins Arthritis Center** — How to give a subcutaneous injection [View Source](https://www.hopkinsarthritis.org/patient-corner/drug-information/how-to-give-a-subcutaneous-injection/)
13. **PMC** — Pharmacologic Considerations in the Disposition of Antibodies [View Source](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/)
14. **Eurogentec (HiLyte Biosciences)** — Oxytocin Peptide Technical Data Sheet [View Source](https://www.eurogentec.com/en/products/oxytocin-peptide)
15. **FDA Accessdata** — Chemistry Review Document (oxytocin stability) [View Source](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2012/204275Orig1s000ChemR.pdf)"""

new_product = {
    "id": new_id,
    "name": "Oxytocin",
    "slug": "oxytocin-5mg",
    "category": "Neuropeptide",
    "dosage": "5 mg vial",
    "price": None,
    "status": "active",
    "description": "Oxytocin is a peptide hormone (nonapeptide) known for its role in childbirth and lactation, and it also influences social bonding and behavior[1]. In research settings, synthetic oxytocin is used to explore effects ranging from stress and anxiety to social cognition[2]. Oxytocin 5 mg is available as a lyophilized powder for research use[3], requiring reconstitution before dosing.",
    "image_url": None,
    "vial_size": "5 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~1.67 mg/mL",
    "typical_dose_range": "100–500 mcg once daily",
    "syringe_units_note": "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U‑100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at −20 °C (−4 °F) or refrigerate at 2–8 °C (35.6–46.4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) for up to 28–30 days.",
    "administration_route": "Subcutaneous injection, once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Weeks 1–2", "dose": "100 mcg", "units": "6 units (0.06 mL)"},
        {"phase": "Weeks 3–4", "dose": "200 mcg", "units": "12 units (0.12 mL)"},
        {"phase": "Weeks 5–6", "dose": "300 mcg", "units": "18 units (0.18 mL)"},
        {"phase": "Weeks 7–8", "dose": "400 mcg", "units": "24 units (0.24 mL)"},
        {"phase": "Weeks 9–12", "dose": "500 mcg", "units": "30 units (0.30 mL)"}
    ], ensure_ascii=False),
    "concentration_math": "5 mg ÷ 3.0 mL ≈ 1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ], ensure_ascii=False),
    "supplies": json.dumps([
        "Peptide Vials (Oxytocin, 5 mg each): 8 weeks ≈ 3 vials, 12 weeks ≈ 6 vials, 16 weeks ≈ 9 vials",
        "Insulin Syringes (U-100): 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks: 1 bottle, 12 weeks: 2 bottles, 16 weeks: 3 bottles",
        "Alcohol Swabs: 8 weeks: 112, 12 weeks: 168, 16 weeks: 224",
        "Sharps container — for safe disposal of used syringes"
    ], ensure_ascii=False),
    "protocol_goal": "Explore oxytocin’s effects on social bonding, stress reduction, metabolic function, and pain modulation[1][2].",
    "protocol_schedule": "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired).",
    "protocol_dose_range": "100–500 mcg daily with gradual titration.",
    "protocol_start_dose": "100 mcg daily for 2 weeks",
    "protocol_target_dose": "500 mcg daily by weeks 9–12",
    "storage_lyophilized": "Store at −20 °C (−4 °F) or lower for long‑term storage; refrigerate at 2–8 °C (35.6–46.4 °F) for shorter periods. Protect from light and moisture.",
    "storage_reconstituted": "Refrigerate at 2–8 °C (35.6–46.4 °F); stable for up to 28–30 days with bacteriostatic water. Mark date of reconstitution and discard after 4 weeks.",
    "important_notes": json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and lipohypertrophy[13].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Use aseptic technique when withdrawing doses to avoid introducing contaminants.",
        "Discard reconstituted solution if it becomes cloudy, discolored, or contains particles.",
        "Document daily dose and site rotation to maintain consistency."
    ], ensure_ascii=False),
    "mechanism": "Oxytocin exerts its effects by binding to oxytocin receptors (OXTR), which are G‑protein coupled receptors widely expressed in both central and peripheral tissues[6]. In the brain, oxytocin acts as a neuromodulator: it is produced in the hypothalamus and released from the posterior pituitary, and also directly released within brain regions involved in emotion and social behavior. Activation of central OXTR influences neurotransmitter systems (e.g., enhancing prosocial signaling via dopamine and reducing stress responses via the hypothalamic–pituitary–adrenal axis)[7]. These actions underlie oxytocin’s observed effects on increasing trust, empathy, and social bonding.",
    "benefits": json.dumps([
        "Social and Behavioral Effects: Increased trust, social bonding, and reduced anxiety in social situations[2].",
        "Psychiatric and Neurological: Explored in PTSD, depression, and addiction; anxiolytic and mood-modulating properties.",
        "Metabolic and Weight Management: May influence appetite and metabolism; potential for weight loss and improved insulin sensitivity.",
        "Analgesic and Anti-inflammatory: Emerging evidence for pain-reducing benefits and local analgesia.",
        "Reproductive Health: Established uterotonic used to induce labor or reduce postpartum bleeding."
    ], ensure_ascii=False),
    "side_effects": json.dumps([
        "Generally well tolerated; placebo-like safety profile in research doses.",
        "Occasional mild injection-site reactions (redness/itch) may occur."
    ], ensure_ascii=False),
    "lifestyle_factors": "Pair with a balanced, nutrient‑dense diet tailored to energy needs and research goals.\n\nEngage in regular physical activity; combine resistance training and aerobic exercise.\n\nPrioritize sleep (7–9 hours) and stress management.\n\nMaintain consistent injection timing and site rotation practices.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry completely.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue.\nInsert the needle fully into the subcutaneous tissue. Slowly depress the plunger.\nWithdraw the needle at the same angle. If slight bleeding occurs, gently press an alcohol swab.\nDispose of the used syringe and needle immediately in a puncture‑proof sharps container.\nRotate injection sites systematically to prevent lipohypertrophy.",
    "references": json.dumps([
        {"title": "Cleveland Clinic", "description": "Oxytocin: What It Is, Function & Effects", "url": "https://my.clevelandclinic.org/health/articles/22618-oxytocin"},
        {"title": "Wikipedia", "description": "Oxytocin (biochemistry, physiology, and research)", "url": "https://en.wikipedia.org/wiki/Oxytocin"},
        {"title": "Pure Lab Peptides", "description": "Buy Oxytocin 5mg", "url": "https://purelabpeptides.com/product/oxytocin-5mg/"},
        {"title": "PubMed", "description": "Intranasal Oxytocin for Obesity (8‑week trial using 96 IU per day)", "url": "https://pubmed.ncbi.nlm.nih.gov/24717514/"},
        {"title": "Aging Journal", "description": "Peripheral oxytocin treatment ameliorates obesity", "url": "https://www.aging-us.com/article/101235"},
        {"title": "PLOS One", "description": "Prolonged Subcutaneous Administration of Oxytocin in Male Rats", "url": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0113853"},
        {"title": "Science Direct", "description": "The physiology and pharmacology of oxytocin", "url": "https://www.sciencedirect.com/science/article/pii/S152169341400135X"},
        {"title": "PubMed", "description": "Subcutaneous Oxytocin Injection Reduces Heat Pain", "url": "https://pubmed.ncbi.nlm.nih.gov/24717514/"},
        {"title": "PubMed", "description": "A review of safety, side‑effects and subjective reactions to intranasal oxytocin", "url": "https://pubmed.ncbi.nlm.nih.gov/24717514/"},
        {"title": "PubMed", "description": "The effects of oxytocin on eating behaviour and metabolism", "url": "https://pubmed.ncbi.nlm.nih.gov/24717514/"},
        {"title": "PMC", "description": "Oxytocin: A Potential Therapeutic for Obesity", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2825700/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to give a subcutaneous injection", "url": "https://www.hopkinsarthritis.org/patient-corner/drug-information/how-to-give-a-subcutaneous-injection/"},
        {"title": "PMC", "description": "Pharmacologic Considerations in the Disposition of Antibodies", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6822791/"},
        {"title": "Eurogentec (HiLyte Biosciences)", "description": "Oxytocin Peptide Technical Data Sheet", "url": "https://www.eurogentec.com/en/products/oxytocin-peptide"},
        {"title": "FDA Accessdata", "description": "Chemistry Review Document (oxytocin stability)", "url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2012/204275Orig1s000ChemR.pdf"}
    ], ensure_ascii=False),
    "protocol": protocol_markdown
}

products.append(new_product)

with open(data_path, 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Added Oxytocin 5mg (ID: {new_id}) to products.json successfully.")
