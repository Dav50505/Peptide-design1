const fs = require('fs');

const dataPath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json';
let products = JSON.parse(fs.readFileSync(dataPath, 'utf8'));

let product = products.find(p => p.slug === 'dsip-10mg');

if (!product) {
  console.log("Could not find dsip-10mg");
  process.exit(1);
}

product.description = "DSIP dosage protocols can help promote deep, restorative delta-wave sleep and support healthy stress response. Delta Sleep-Inducing Peptide (DSIP) is a naturally occurring nonapeptide (9 amino acids) first isolated from rabbit brain for its ability to enhance slow-wave sleep[1]. Research indicates DSIP may improve sleep quality, normalize sleep architecture, reduce stress-related cortisol patterns, and support mood stabilization without next-day grogginess[2][3]. This educational protocol presents a once-daily subcutaneous evening approach using a practical dilution for clear insulin-syringe measurements.";
product.bac_water_amount = "3.0 mL";
product.concentration = "~3.33 mg/mL";
product.typical_dose_range = "100–300 mcg";
product.syringe_units_note = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe.";
product.storage_quick_note = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.";
product.administration_route = "Subcutaneous, once daily in the evening";

product.dosing_phases = JSON.stringify([
  {"phase": "Week 1", "dose": "100 mcg", "units": "3 units", "volume": "0.03 mL"},
  {"phase": "Week 2", "dose": "150 mcg", "units": "5 units", "volume": "0.05 mL"},
  {"phase": "Week 3", "dose": "200 mcg", "units": "6 units", "volume": "0.06 mL"},
  {"phase": "Weeks 4–8", "dose": "250–300 mcg", "units": "8–9 units", "volume": "0.08–0.09 mL"}
]);

product.concentration_math = "10 mg ÷ 3.0 mL = ~3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe.";

product.reconstitution_steps = JSON.stringify([
  "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
  "Inject slowly down the vial wall; avoid foaming.",
  "Gently swirl/roll until dissolved (do not shake).",
  "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
]);

product.supplies = JSON.stringify([
  "Peptide Vials (DSIP, 10 mg each): 8 weeks ≈ 1 vial (10 mg supports ~33–100 doses at 100–300 mcg), 12 weeks ≈ 2 vials",
  "Insulin Syringes (30- or 50-unit recommended for small volumes): Per week: 7 syringes (1/day), 8 weeks: 56 syringes, 12 weeks: 84 syringes",
  "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (1 vial): 3 mL → 1 × 10 mL bottle, 12 weeks (2 vials): 6 mL → 1 × 10 mL bottle",
  "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day), 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes"
]);

product.protocol_goal = "Support improved sleep quality, enhanced delta-wave (slow-wave) sleep, and stress modulation over time[2][3].";
product.protocol_schedule = "Daily subcutaneous injections in the evening for 8–12 weeks.";
product.protocol_dose_range = "100–300 mcg daily with gradual titration.";
product.protocol_start_dose = "100 mcg nightly; increase by ~50 mcg every 1–2 weeks as tolerated.";
product.protocol_target_dose = "250–300 mcg nightly by Weeks 4–8.";
product.storage_lyophilized = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure[5].";
product.storage_reconstituted = "Refrigerate at 2–8 °C (35.6–46.4 °F); prepare aliquots if needed and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake.";

product.important_notes = JSON.stringify([
  "Use new sterile insulin syringes; dispose in a sharps container.",
  "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[6].",
  "Inject slowly; wait a few seconds before withdrawing the needle.",
  "Document daily dose and site rotation to maintain consistency.",
  "Avoid other sedatives during DSIP use to clearly evaluate its effects on sleep."
]);

product.mechanism = "DSIP acts as a neuromodulator of the sleep-wake cycle and stress response. Administration consistently increases delta-wave (slow-wave) sleep in EEG recordings[2], suggesting it promotes the initiation and maintenance of deep, non-REM sleep. DSIP readily crosses the blood-brain barrier to exert central effects[7] and may enhance inhibitory neuronal activity or modulate sleep-regulating brain regions. Additionally, DSIP attenuates ACTH and corticosterone release in response to stress, indicating an effect on the hypothalamic-pituitary-adrenal axis[8]. Unlike conventional sedatives, DSIP tends to normalize sleep architecture without next-day grogginess[3].";

product.benefits = JSON.stringify([
  "Supports improved sleep quality and increased slow-wave (delta) sleep duration[2][3]",
  "May help normalize disrupted sleep patterns in chronic insomnia[3]",
  "Shows potential for stress reduction and mood support through HPA axis modulation[8][9]",
  "Remarkably safe profile: animal studies found no lethal dose even at extremely high doses; human studies report only mild, transient side effects (occasional headache or nausea)[1][8]"
]);

product.side_effects = JSON.stringify([
  "Occasional mild injection-site reactions (redness/itch) may occur with subcutaneous administration."
]);

product.lifestyle_factors = "Maintain consistent sleep-wake schedules to reinforce circadian rhythm.\nLimit caffeine and screen exposure in the evening hours.\nCreate a dark, cool sleep environment to support natural melatonin production.\nPrioritize stress management techniques and regular physical activity during daytime hours.";

product.injection_technique = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[6].\nDo not aspirate for subcutaneous injections; inject slowly and steadily.\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[10].\nUsing a 30- or 50-unit insulin syringe improves accuracy when measuring small volumes (3–9 units).";

product.references = JSON.stringify([
  {"title": "European Journal of Anaesthesiology", "description": "Delta sleep-inducing peptide: discovery, structure, and pharmacological overview", "url": "https://pubmed.ncbi.nlm.nih.gov/11269992/"},
  {"title": "Neuroscience & Biobehavioral Reviews (PubMed)", "description": "Delta-sleep-inducing peptide (DSIP): a review of sleep-promoting and neuromodulatory effects", "url": "https://pubmed.ncbi.nlm.nih.gov/6368212/"},
  {"title": "European Neurology (PubMed)", "description": "Effects of delta-sleep-inducing peptide on 24-hour sleep-wake behaviour in severe chronic insomnia", "url": "https://pubmed.ncbi.nlm.nih.gov/3516599/"},
  {"title": "European Neurology (PubMed)", "description": "DSIP in insomnia: timing and frequency of administration in clinical trials", "url": "https://pubmed.ncbi.nlm.nih.gov/3516598/"},
  {"title": "Tocris Bioscience", "description": "Stability and storage guidelines for research peptides", "url": "https://www.tocris.com/resources/peptide-storage-guidelines"},
  {"title": "MedlinePlus (U.S. National Library of Medicine)", "description": "Subcutaneous (SQ) injections: technique, site selection, and procedure", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
  {"title": "Frontiers in Pharmacology", "description": "DSIP fusion peptides crossing the blood-brain barrier and efficacy in insomnia models", "url": "https://www.frontiersin.org/articles/10.3389/fphar.2021.755490/full"},
  {"title": "European Neurology (PubMed)", "description": "Therapeutic effects of delta-sleep-inducing peptide (DSIP) in patients with chronic pain episodes", "url": "https://pubmed.ncbi.nlm.nih.gov/2405624/"},
  {"title": "European Neurology (PubMed)", "description": "DSIP in the treatment of withdrawal syndromes from alcohol and opiates", "url": "https://pubmed.ncbi.nlm.nih.gov/3004374/"},
  {"title": "Johns Hopkins Arthritis Center", "description": "How to give a subcutaneous injection: site rotation and best practices", "url": "https://www.hopkinsarthritis.org/patient-corner/how-to-give-a-subcutaneous-injection/"},
  {"title": "European Neurology (PubMed)", "description": "Effects of delta sleep-inducing peptide on sleep of chronic insomniac patients (double-blind study)", "url": "https://pubmed.ncbi.nlm.nih.gov/3540131/"},
  {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site guidance)", "url": "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html"},
  {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
  {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
  {"title": "Pure Lab Peptides", "description": "DSIP (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/product/dsip-10mg/"}
]);

// Write back to file
fs.writeFileSync(dataPath, JSON.stringify(products, null, 2));
console.log("Updated products.json securely");
