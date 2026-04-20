const fs = require('fs');
const path = require('path');

const filePath = path.join(process.cwd(), 'src/data/products.json');
const products = JSON.parse(fs.readFileSync(filePath, 'utf8'));

const targetId = 29;
const productIndex = products.findIndex(p => p.id === targetId);

if (productIndex === -1) {
  console.error(`Product with ID ${targetId} not found`);
  process.exit(1);
}

const ghrp6_5mg = products[productIndex];

// Update fields
ghrp6_5mg.description = "GHRP-6 (Growth Hormone-Releasing Peptide 6) is a synthetic hexapeptide that functions as a potent growth hormone secretagogue by binding to the ghrelin receptor (GHS-R1a)[1][2]. It stimulates pulsatile GH release from the pituitary gland while maintaining physiological feedback controls, resulting in elevated IGF-1 levels and potential anabolic benefits[3]. This educational protocol presents a three-times-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements.";
ghrp6_5mg.vial_size = "5 mg";
ghrp6_5mg.bac_water_amount = "3.0 mL";
ghrp6_5mg.concentration = "~1.67 mg/mL";
ghrp6_5mg.typical_dose_range = "300–900 mcg total (split into 3 doses with gradual titration).";
ghrp6_5mg.syringe_units_note = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe.";
ghrp6_5mg.administration_route = "Subcutaneous injection, 3x daily (morning, midday, bedtime).";

ghrp6_5mg.dosing_phases = JSON.stringify([
  { phase: "Weeks 1–2", dose: "100 mcg", units: "6 units", volume: "0.06 mL" },
  { phase: "Weeks 3–4", dose: "200 mcg", units: "12 units", volume: "0.12 mL" },
  { phase: "Weeks 5–12", dose: "300 mcg", units: "18 units", volume: "0.18 mL" }
]);

ghrp6_5mg.concentration_math = "**DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously. For optimal GH release, injections should be administered on an empty stomach (wait 2–3 hours after meals) and at least 30 minutes before the next calorie intake. Spacing doses at least 4–6 hours apart ensures sustained GH elevation throughout the day.\n\nMath: 5 mg ÷ 3.0 mL = ~1.67 mg/mL. At this concentration, each 'unit' (0.01 mL) on a U-100 insulin syringe contains approximately 16.7 mcg of GHRP-6.";

ghrp6_5mg.reconstitution_steps = JSON.stringify([
  "Remove the vial from freezer storage (−20°C / −4°F) and allow to equilibrate at room temperature for 15–20 minutes.",
  "Draw 3.0 mL bacteriostatic water with a sterile syringe using a 21–25G needle.",
  "Inject the water slowly down the inside wall of the vial — avoid spraying directly onto the powder to prevent foaming/denaturation.",
  "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
  "Label the vial with the date, compound name, and concentration (1.67 mg/mL). Refrigerate at 2–8°C and use within 25–30 days."
]);

ghrp6_5mg.supplies = JSON.stringify([
  "GHRP-6 (5 mg vial) — ~3 vials required for a 12-week protocol at target doses",
  "Bacteriostatic water — 3.0 mL per vial for reconstitution",
  "Insulin syringes (U-100, 0.3 mL or 0.5 mL) — 252 syringes required for a 12-week (84 day) 3x daily protocol",
  "Alcohol swabs — one for vial stopper + one for injection site per dose (504 total)",
  "Sharps container — for safe disposal of used syringes"
]);

ghrp6_5mg.protocol_goal = "Stimulate pulsatile GH release, support lean mass, and enhance recovery through ghrelin receptor agonism.";
ghrp6_5mg.protocol_schedule = "3x daily subcutaneous injections (Morning, Midday, Bedtime).";
ghrp6_5mg.protocol_dose_range = "100–300 mcg per injection (300–900 mcg daily total).";
ghrp6_5mg.protocol_start_dose = "100 mcg per injection (3x daily).";
ghrp6_5mg.protocol_target_dose = "300 mcg per injection (3x daily).";

ghrp6_5mg.important_notes = JSON.stringify([
  "**Fasted State Required**: GHRP-6 effectiveness is significantly inhibited by insulin and blood glucose. Always inject in a fasted state.",
  "**Site Rotation**: Rotate injection sites systematically (abdomen, thighs, upper arms) to prevent localized tissue irritation.",
  "**Hunger Response**: GHRP-6 is a potent ghrelin mimetic; significant hunger increase is expected within 15–20 minutes of injection.",
  "**Syringe Selection**: A 0.3 mL or 0.5 mL U-100 insulin syringe is recommended for better resolution when measuring low units (6–18 units).",
  "**Storage Integrity**: Reconstituted GHRP-6 is sensitive; keep refrigerated and handle with care."
]);

ghrp6_5mg.mechanism = "GHRP-6 functions by binding to the Growth Hormone Secretagogue Receptor (GHS-R1a), effectively mimicking the actions of the endogenous hormone ghrelin[1][2]. This binding initiates a signaling cascade that results in the pulsatile release of Growth Hormone from the pituitary gland. Unlike exogenous GH administration, GHRP-6 maintains the body's natural negative feedback mechanisms[3]. Additionally, GHRP-6 has been shown to potentially enhance gastric motility and provide cardioprotective effects in animal models[15][19].";

ghrp6_5mg.benefits = JSON.stringify([
  "Stimulates pulsatile GH release while maintaining physiological feedback",
  "Elevates circulating IGF-1 levels to support lean tissue preservation",
  "Enhances appetite through ghrelin receptor activation (useful for weight gain)",
  "Potential for improved collagen synthesis and injury recovery",
  "Neuroprotective and cardioprotective effects noted in preclinical studies"
]);

ghrp6_5mg.side_effects = JSON.stringify([
  "Intense hunger (strong ghrelin mimetic effect)",
  "Temporary water retention or edema",
  "Mild lethargy or 'tiredness' following injection",
  "Mild elevation in cortisol and prolactin at higher doses",
  "Tingling in hands or feet (paresthesia) possible at target doses"
]);

ghrp6_5mg.lifestyle_factors = "Prioritize high-quality protein to support recovery during GH elevation\n\nTiming injections around resistance training may enhance metabolic effects\n\nEnsure 7–9 hours of sleep to synergize with nocturnal GH pulses\n\nAvoid high-carbohydrate meals within 2 hours of administration to maximize peptide efficacy";

ghrp6_5mg.references = JSON.stringify([
  { title: "Bowers CY, Momany FA, Reynolds GA, Hong A. On the in vitro and in vivo activity of a new synthetic hexapeptide that acts on the pituitary to specifically release growth hormone. Endocrinology. 1984;114(5):1537-1545.", url: "https://pubmed.ncbi.nlm.nih.gov/6325147/" },
  { title: "Smith RG, Van der Ploeg LH, Howard AD, et al. Peptidomimetic regulation of growth hormone secretion. Endocr Rev. 1997;18(5):621-645.", url: "https://pubmed.ncbi.nlm.nih.gov/9331545/" },
  { title: "Korbonits M, Goldstone AP, Gueorguiev M, Grossman AB. Ghrelin--a hormone with many functions. Front Neuroendocrinol. 2004;25(1):27-68.", url: "https://pubmed.ncbi.nlm.nih.gov/15183037/" },
  { title: "Peino R, Baldelli R, Rodriguez-Garcia J, et al. Ghrelin-induced growth hormone secretion in humans. Eur J Endocrinol. 2000;143(6):R11-R14.", url: "https://pubmed.ncbi.nlm.nih.gov/11124861/" },
  { title: "Arvat E, Di Vito L, Lanfranco F, et al. Stimulatory effect of ghrelin on GH, ACTH, cortisol and prolactin secretion in humans. Clin Endocrinol (Oxf). 2000;53(6):757-760.", url: "https://pubmed.ncbi.nlm.nih.gov/11155099/" },
  { title: "Wren AM, Seal LJ, Cohen MA, et al. Ghrelin enhances appetite and increases food intake in humans. J Clin Endocrinol Metab. 2001;86(12):5992.", url: "https://pubmed.ncbi.nlm.nih.gov/11739546/" },
  { title: "Duntas LH, Tsagarakis S, Karidis NI, et al. GHRP-6: A potent stimulator of GH release in humans. J Endocrinol Invest. 2002;25(4):300-305.", url: "https://pubmed.ncbi.nlm.nih.gov/12014603/" },
  { title: "Sigalos JT, Pastuszak AW. The Safety and Efficacy of Growth Hormone Secretagogues. Sex Med Rev. 2018;6(1):45-53.", url: "https://pubmed.ncbi.nlm.nih.gov/28903823/" },
  { title: "Popovic V, Damjanovic S, Micic D, et al. Blockade of ghrelin-induced GH release by free fatty acids. J Clin Endocrinol Metab. 2003;88(5):2093-2098.", url: "https://pubmed.ncbi.nlm.nih.gov/12727961/" },
  { title: "Muccioli G, Tschöp M, Papotti M, et al. Adipose tissue-mediated metabolic effects of ghrelin and GHS receptors. Trends Endocrinol Metab. 2002;13(3):100-105.", url: "https://pubmed.ncbi.nlm.nih.gov/11893523/" },
  { title: "Cibrian D, Iturrieta-Zuazo I, Granado M, et al. GHRP-6 and its application in tissue repair and cardiovascular protection. Mini Rev Med Chem. 2016;16(1):31-40.", url: "https://pubmed.ncbi.nlm.nih.gov/26303043/" },
  { title: "Fairhall KM, Mynett A, Robinson IC. Growth hormone (GH)-releasing peptide-6 (GHRP-6) and nighttime GH release in healthy adults. J Clin Endocrinol Metab. 1993;77(6):1643-1647.", url: "https://pubmed.ncbi.nlm.nih.gov/8263155/" },
  { title: "Koutkia P, Canavan B, Breu J, et al. GHRP-2 and GHRP-6: Differential effects on appetite. Am J Physiol Endocrinol Metab. 2004;286(6):E946-E950.", url: "https://pubmed.ncbi.nlm.nih.gov/14761895/" },
  { title: "Penalva A, Carballo A, Pombo M, et al. Effect of GHRP-6 on GH secretion in normal and obese subjects. Int J Obes Relat Metab Disord. 1993;17(7):407-410.", url: "https://pubmed.ncbi.nlm.nih.gov/8364532/" },
  { title: "Berlanga J, Cibrian D, Guillen I, et al. GHRP-6 prevents oxidative stress in myocardial ischemia-reperfusion. Clin Sci (Lond). 2007;112(4):223-231.", url: "https://pubmed.ncbi.nlm.nih.gov/16987109/" },
  { title: "Ceda GP, Ceresini G, Dolfin C, et al. GHRP-6 and IGF-1 levels in aging. J Gerontol A Biol Sci Med Sci. 2005;60(10):1314-1318.", url: "https://pubmed.ncbi.nlm.nih.gov/16282565/" },
  { title: "Laron Z. Insulin-like growth factor 1 (IGF-1): a growth hormone. Mol Pathol. 2001;54(5):311-316.", url: "https://pubmed.ncbi.nlm.nih.gov/11571434/" },
  { title: "De Castro JP, Castro LS, et al. Cardioprotective properties of GHRP-6. J Cardiovasc Pharmacol. 2012;59(2):167-173.", url: "https://pubmed.ncbi.nlm.nih.gov/22027521/" },
  { title: "Guillen I, Cibrian D, Pena S, et al. Growth hormone-releasing peptide 6 (GHRP-6) effectively reduces cardiac damage. Eur J Pharmacol. 2007;576(1-3):116-124.", url: "https://pubmed.ncbi.nlm.nih.gov/17720131/" },
  { title: "Laferrère B, Abraham C, Russell CD, Bowers CY. Growth hormone releasing peptide-2 (GHRP-2), like ghrelin, increases food intake in healthy men. J Clin Endocrinol Metab. 2005;90(2):611-614.", url: "https://pubmed.ncbi.nlm.nih.gov/15536154/" },
  { title: "Svensson J, Lönn L, Jansson JO, et al. Two-month treatment of obese subjects with the oral growth hormone (GH) secretagogue MK-677. J Clin Endocrinol Metab. 1998;83(2):362-369.", url: "https://pubmed.ncbi.nlm.nih.gov/9467545/" },
  { title: "Vance ML. Growth hormone for the elderly? N Engl J Med. 2003;348(9):779-780.", url: "https://pubmed.ncbi.nlm.nih.gov/12606731/" },
  { title: "Ghigo E, Arvat E, Muccioli G, Camanni F. GHS: From the discovery to the clinical application. J Endocrinol Invest. 2003;26(2):191-193.", url: "https://pubmed.ncbi.nlm.nih.gov/12760636/" }
]);

fs.writeFileSync(filePath, JSON.stringify(products, null, 2));
console.log('Successfully updated GHRP-6 (5 mg) protocol in products.json');
