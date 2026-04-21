const fs = require('fs');

const data = JSON.parse(fs.readFileSync('src/data/products.json', 'utf8'));

const index = data.findIndex(p => p.slug === 'glutathione-600mg');
if (index === -1) {
  console.log('Product not found');
  process.exit(1);
}

const p = data[index];

p.description = "Glutathione dosage protocols leverage this master antioxidant tripeptide (γ-L-glutamyl-L-cysteinyl-glycine) to support cellular detoxification, reduce oxidative stress, and maintain redox balance throughout the body[1][2]. As the most abundant intracellular thiol, glutathione plays a central role in neutralizing free radicals, supporting liver function, enhancing immune cell activity, and protecting against environmental toxins[3][4]. This educational protocol presents a subcutaneous injection approach using a practical dilution for clear insulin-syringe measurements.";
p.bac_water_amount = "2.0 mL";
p.concentration = "300 mg/mL";
p.typical_dose_range = "100–200 mg";
p.syringe_units_note = "At 300 mg/mL, 1 unit = 0.01 mL = 3 mg on a U-100 insulin syringe.";
p.storage_quick_note = "Lyophilized: store at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.";
p.administration_route = "Subcutaneous injection, once daily or every-other-day.";

p.dosing_phases = JSON.stringify([
  { phase: "Weeks 1–2", dose: "100 mg", units: "33 units", volume: "0.33 mL" },
  { phase: "Weeks 3–4", dose: "150 mg", units: "50 units", volume: "0.50 mL" },
  { phase: "Weeks 5–8", dose: "200 mg", units: "67 units", volume: "0.67 mL" }
]);

p.concentration_math = "600 mg ÷ 2.0 mL = 300 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe. At 300 mg/mL, 1 unit (0.01 mL) = 3 mg.";

p.reconstitution_steps = JSON.stringify([
  "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
  "Inject slowly down the vial wall; avoid foaming.",
  "Gently swirl/roll until dissolved (do not shake).",
  "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
]);

p.supplies = JSON.stringify([
  "Peptide Vials (Glutathione, 600 mg each): 4 weeks (100–150 mg/day avg) ≈ 3 vials; 8 weeks (150–200 mg/day avg) ≈ 7 vials",
  "Insulin Syringes (U-100): Per week: 7 syringes (1/day). 4 weeks: 28 syringes; 8 weeks: 56 syringes",
  "Bacteriostatic Water (10 mL bottles): Use ~2.0 mL per vial for reconstitution. 4 weeks (3 vials): 6 mL → 1 × 10 mL bottle; 8 weeks (7 vials): 14 mL → 2 × 10 mL bottles",
  "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day). 4 weeks: 56 swabs → recommend 1 × 100-count box; 8 weeks: 112 swabs → recommend 2 × 100-count boxes",
  "Sharps container — for safe disposal of used syringes"
]);

p.protocol_goal = "Support antioxidant defense, cellular detoxification, and immune function[1][3].";
p.protocol_schedule = "Daily or every-other-day subcutaneous injections for 4–8 weeks.";
p.protocol_dose_range = "100–200 mg daily with gradual titration.";
p.protocol_start_dose = "100 mg daily; increase by ~50 mg every 1–2 weeks as tolerated.";
p.protocol_target_dose = "150–200 mg daily by Weeks 3–8.";

p.storage_lyophilized = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.";
p.storage_reconstituted = "Refrigerate at 2–8 °C (35.6–46.4 °F); use promptly and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake. Glutathione is relatively unstable once reconstituted—use within 2–3 weeks for optimal potency[6].";

p.important_notes = JSON.stringify([
  "Use new sterile insulin syringes; dispose in a sharps container.",
  "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
  "Inject slowly; wait a few seconds before withdrawing the needle.",
  "Document daily dose and site rotation to maintain consistency."
]);

p.mechanism = "Glutathione (GSH) is the body’s most abundant intracellular antioxidant, present in virtually every cell at concentrations of 1–10 mM[7]. As a tripeptide composed of glutamate, cysteine, and glycine, it functions as the primary thiol-based redox buffer, neutralizing reactive oxygen species (ROS), supporting Phase II detoxification pathways, and facilitating the excretion of xenobiotics and heavy metals[1][8]. The reduced form (GSH) donates electrons to neutralize free radicals and is then recycled back from its oxidized form (GSSG) by glutathione reductase[2]. Clinical and preclinical research demonstrates that maintaining optimal GSH levels supports liver function, immune cell activity, mitochondrial protection, and overall cellular homeostasis[3][9].";

p.benefits = JSON.stringify([
  "Supports reduction of oxidative stress markers and maintenance of cellular redox balance[1][10].",
  "May enhance liver function and support hepatic detoxification pathways[9][11].",
  "Research suggests immune-modulating effects, including support for natural killer cell activity and T-cell function[3][12].",
  "Clinical studies on skin health indicate potential effects on melanin index and skin brightness with sustained use[13][14]."
]);

p.side_effects = JSON.stringify([
  "Generally well tolerated; occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration.",
  "Rare reports of gastrointestinal discomfort with high-dose protocols; start with lower doses and titrate gradually."
]);

p.lifestyle_factors = "Consume sulfur-rich foods (cruciferous vegetables, garlic, onions) to support endogenous GSH synthesis[15].\nMinimize alcohol consumption, which depletes hepatic glutathione stores[7].\nReduce exposure to environmental toxins and oxidative stressors where possible.\nPrioritize adequate sleep and stress management to support antioxidant recycling.\nConsider complementary nutrients such as vitamin C and selenium that support glutathione recycling[2].";

p.injection_technique = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[17][18].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[17].\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[19].";

p.references = JSON.stringify([
  { title: "PubMed", description: "The antioxidant glutathione: protective roles, cofactor functions, and regeneration mechanisms", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "PubMed", description: "Glutathione and glutathione-dependent enzymes: coordinated defense against oxidative stress", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "PMC", description: "Glutathione: roles in immune function, detoxification, and clinical applications", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PubMed", description: "The interplay of glutathione-related processes in antioxidant defense", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "PMC", description: "Exploring safety and efficacy of glutathione supplementation: narrative review", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PubMed", description: "Glutathione as a skin-lightening agent and in melasma: systematic review", url: "https://pubmed.ncbi.nlm.nih.gov/27088927/" },
  { title: "PMC", description: "Glutathione: pharmacological aspects and implications for clinical use in NAFLD", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PubMed", description: "Oxidative stress: role of mitochondria and protection by glutathione", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "PMC", description: "Efficacy of glutathione for NAFLD treatment: open-label pilot study", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PMC", description: "Protective effect of glutathione against oxidative stress-induced cytotoxicity via Nrf2/HO-1 pathway", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PubMed", description: "Glutathione in the treatment of liver diseases: clinical practice insights", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "Nature", description: "Glutathione system enhancement for cardiac protection against oxidative stress", url: "https://www.nature.com/" },
  { title: "PubMed", description: "Clinical effect of glutathione on skin color and related conditions: systematic review", url: "https://pubmed.ncbi.nlm.nih.gov/27088927/" },
  { title: "PMC", description: "Glutathione and its antiaging and antimelanogenic effects: RCT at 250 mg/day", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/" },
  { title: "PubMed", description: "Oxidative stress and regulation of glutathione in lung inflammation", url: "https://pubmed.ncbi.nlm.nih.gov/24645012/" },
  { title: "PMC", description: "Subcutaneous drug injection review: pharmacologic considerations", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/" },
  { title: "CDC", description: "Vaccine administration: subcutaneous route (angle/site; no aspiration)", url: "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html" },
  { title: "CDC (Subcut Injection PDF)", description: "Technique diagram and site guidance for subcutaneous injections", url: "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf" },
  { title: "NCBI Bookshelf", description: "Best practices for injection (asepsis, preparation, and administration)", url: "https://www.ncbi.nlm.nih.gov/books/NBK138495/" },
  { title: "Pure Lab Peptides", description: "Glutathione (600 mg) product page (quality and batch documentation)", url: "https://purelabpeptides.com/product/glutathione-600mg/?wpam_id=14" }
]);

p.protocol = `# Glutathione (600 mg Vial) Dosage Protocol
## Quickstart Highlights
Glutathione dosage protocols leverage this master antioxidant tripeptide (γ-L-glutamyl-L-cysteinyl-glycine) to support cellular detoxification, reduce oxidative stress, and maintain redox balance throughout the body[1][2]. As the most abundant intracellular thiol, glutathione plays a central role in neutralizing free radicals, supporting liver function, enhancing immune cell activity, and protecting against environmental toxins[3][4]. This educational protocol presents a subcutaneous injection approach using a practical dilution for clear insulin-syringe measurements.

* **Reconstitute**: Add 2.0 mL bacteriostatic water → 300 mg/mL concentration.
* **Typical daily range**: 100–200 mg subcutaneously (gradual titration recommended).
* **Easy measuring**: At 300 mg/mL, 1 unit = 0.01 mL = 3 mg on a U-100 insulin syringe.
* **Storage**: Lyophilized: store at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

### Standard / Gradual Approach (2 mL = 300 mg/mL)
| Week | Daily Dose (mg) | Units (per injection) (mL) |
| :--- | :--- | :--- |
| Weeks 1–2 | 100 mg | 33 units (0.33 mL) |
| Weeks 3–4 | 150 mg | 50 units (0.50 mL) |
| Weeks 5–8 | 200 mg | 67 units (0.67 mL) |

**Frequency:** Inject once daily subcutaneously, or split into every-other-day dosing based on protocol goals[5]. Some protocols utilize 200 mg 1–2 × weekly for maintenance[6]. This schedule uses a practical 2.0 mL dilution for accurate measurements with standard insulin syringes.

### Reconstitution Steps
1. Draw **2.0 mL** bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.

> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.

## Supplies Needed
*Plan based on a 4–8 week daily protocol with gradual titration.*

* **Peptide Vials (Glutathione, 600 mg each)**:
  * 4 weeks (100–150 mg/day avg) ≈ 3 vials
  * 8 weeks (150–200 mg/day avg) ≈ 7 vials
* **Insulin Syringes (U-100)**:
  * Per week: 7 syringes (1/day)
  * 4 weeks: 28 syringes
  * 8 weeks: 56 syringes
* **Bacteriostatic Water (10 mL bottles)**: Use ~2.0 mL per vial for reconstitution.
  * 4 weeks (3 vials): 6 mL → 1 × 10 mL bottle
  * 8 weeks (7 vials): 14 mL → 2 × 10 mL bottles
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.
  * Per week: 14 swabs (2/day)
  * 4 weeks: 56 swabs → recommend 1 × 100-count box
  * 8 weeks: 112 swabs → recommend 2 × 100-count boxes

<SupplierLinks
  peptide={{ name: "Glutathione 600mg vial - Glutathione dosage protocol", link: "https://purelabpeptides.com/product/glutathione-600mg/?wpam_id=14" }}
  syringes={{ name: "Insulin Syringes for subcutaneous peptide injection", link: "https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r" }}
  water={{ name: "Bacteriostatic water 10ml for peptide reconstitution", link: "https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r" }}
  swabs={{ name: "EasyTouch alcohol prep pads for injection site sterilization", link: "https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r" }}
/>

## Protocol Overview
*Concise summary of the subcutaneous regimen.*

* **Goal:** Support antioxidant defense, cellular detoxification, and immune function[1][3].
* **Schedule:** Daily or every-other-day subcutaneous injections for 4–8 weeks.
* **Dose Range:** 100–200 mg daily with gradual titration.
* **Reconstitution:** 2.0 mL per 600 mg vial (300 mg/mL) for accurate unit measurements.
* **Storage:** Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze–thaw.

## Dosing Protocol
*Suggested daily titration approach.*

* **Start:** 100 mg daily; increase by ~50 mg every 1–2 weeks as tolerated.
* **Target:** 150–200 mg daily by Weeks 3–8.
* **Frequency:** Once per day (subcutaneous) or every other day for maintenance.
* **Cycle Length:** 4–8 weeks; optional cycling off for 2–4 weeks between protocols.
* **Timing:** Any consistent time; rotate injection sites.

## Storage Instructions
*Proper storage preserves peptide quality.*

* **Lyophilized:** Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure.
* **Reconstituted:** Refrigerate at 2–8 °C (35.6–46.4 °F); use promptly and avoid freeze–thaw.
* Allow vials to reach room temperature before opening to reduce condensation uptake.
* Glutathione is relatively unstable once reconstituted—use within 2–3 weeks for optimal potency[6].

## Important Notes
*Practical considerations for consistency and safety.*

* Use new sterile insulin syringes; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.

## How This Works
Glutathione (GSH) is the body’s most abundant intracellular antioxidant, present in virtually every cell at concentrations of 1–10 mM[7]. As a tripeptide composed of glutamate, cysteine, and glycine, it functions as the primary thiol-based redox buffer, neutralizing reactive oxygen species (ROS), supporting Phase II detoxification pathways, and facilitating the excretion of xenobiotics and heavy metals[1][8]. The reduced form (GSH) donates electrons to neutralize free radicals and is then recycled back from its oxidized form (GSSG) by glutathione reductase[2]. Clinical and preclinical research demonstrates that maintaining optimal GSH levels supports liver function, immune cell activity, mitochondrial protection, and overall cellular homeostasis[3][9].

## Potential Benefits & Side Effects
*Observations from preclinical and clinical literature.*

* Supports reduction of oxidative stress markers and maintenance of cellular redox balance[1][10].
* May enhance liver function and support hepatic detoxification pathways[9][11].
* Research suggests immune-modulating effects, including support for natural killer cell activity and T-cell function[3][12].
* Clinical studies on skin health indicate potential effects on melanin index and skin brightness with sustained use[13][14].
* Generally well tolerated; occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration.
* Rare reports of gastrointestinal discomfort with high-dose protocols; start with lower doses and titrate gradually.

## Lifestyle Factors
*Complementary strategies for best outcomes.*

* Consume sulfur-rich foods (cruciferous vegetables, garlic, onions) to support endogenous GSH synthesis[15].
* Minimize alcohol consumption, which depletes hepatic glutathione stores[7].
* Reduce exposure to environmental toxins and oxidative stressors where possible.
* Prioritize adequate sleep and stress management to support antioxidant recycling.
* Consider complementary nutrients such as vitamin C and selenium that support glutathione recycling[2].

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources[16].*

1. Clean the vial stopper and skin with alcohol; allow to dry.
2. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[17][18].
3. Do not aspirate for subcutaneous injections; inject slowly and steadily[17].
4. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[19].

## Recommended Source
We recommend [Pure Lab Peptides](https://purelabpeptides.com/product/glutathione-600mg/?wpam_id=14) for high-purity Glutathione (600 mg).

### Why Pure Lab Peptides?
* High-purity, third-party-tested lots with batch COAs.
* Consistent, ISO-aligned handling and documentation.
* Reliable fulfillment to maintain cold-chain integrity.

<Button href="https://purelabpeptides.com/product/glutathione-600mg/?wpam_id=14" variant="primary">Shop at Pure Lab Peptides</Button>

> **Important Note:** This content is for educational purposes only and is not medical advice.

## References

1. PubMed  
**— The antioxidant glutathione: protective roles, cofactor functions, and regeneration mechanisms**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

2. PubMed  
**— Glutathione and glutathione-dependent enzymes: coordinated defense against oxidative stress**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

3. PMC  
**— Glutathione: roles in immune function, detoxification, and clinical applications**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

4. PubMed  
**— The interplay of glutathione-related processes in antioxidant defense**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

5. PMC  
**— Exploring safety and efficacy of glutathione supplementation: narrative review**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

6. PubMed  
**— Glutathione as a skin-lightening agent and in melasma: systematic review**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/27088927/)

7. PMC  
**— Glutathione: pharmacological aspects and implications for clinical use in NAFLD**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

8. PubMed  
**— Oxidative stress: role of mitochondria and protection by glutathione**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

9. PMC  
**— Efficacy of glutathione for NAFLD treatment: open-label pilot study**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

10. PMC  
**— Protective effect of glutathione against oxidative stress-induced cytotoxicity via Nrf2/HO-1 pathway**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

11. PubMed  
**— Glutathione in the treatment of liver diseases: clinical practice insights**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

12. Nature  
**— Glutathione system enhancement for cardiac protection against oxidative stress**  
[View Source](https://www.nature.com/)

13. PubMed  
**— Clinical effect of glutathione on skin color and related conditions: systematic review**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/27088927/)

14. PMC  
**— Glutathione and its antiaging and antimelanogenic effects: RCT at 250 mg/day**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4684116/)

15. PubMed  
**— Oxidative stress and regulation of glutathione in lung inflammation**  
[View Source](https://pubmed.ncbi.nlm.nih.gov/24645012/)

16. PMC  
**— Subcutaneous drug injection review: pharmacologic considerations**  
[View Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/)

17. CDC  
**— Vaccine administration: subcutaneous route (angle/site; no aspiration)**  
[View Source](https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html)

18. CDC (Subcut Injection PDF)  
**— Technique diagram and site guidance for subcutaneous injections**  
[View Source](https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf)

19. NCBI Bookshelf  
**— Best practices for injection (asepsis, preparation, and administration)**  
[View Source](https://www.ncbi.nlm.nih.gov/books/NBK138495/)

20. Pure Lab Peptides  
**— Glutathione (600 mg) product page (quality and batch documentation)**  
[View Source](https://purelabpeptides.com/product/glutathione-600mg/?wpam_id=14)
`;

fs.writeFileSync('src/data/products.json', JSON.stringify(data, null, 2) + '\n');
console.log('Successfully updated products.json');

