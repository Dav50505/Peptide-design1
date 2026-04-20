import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

# GHRP-6 2mg is index 27 (ID 28) usually, but let's find it by slug
target_product = None
for p in products:
    if p['slug'] == 'ghrp-6-2mg':
        target_product = p
        break

if target_product:
    target_product['description'] = "GHRP-6 (Growth Hormone-Releasing Peptide 6) is a synthetic hexapeptide that functions as a potent growth hormone secretagogue by binding to the ghrelin receptor (GHS-R1a)[1][2]. It stimulates pulsatile GH release from the pituitary gland while maintaining physiological feedback controls, resulting in elevated IGF-1 levels and potential anabolic benefits[3]. This educational protocol presents a three-times-daily subcutaneous approach using practical dilution for precise insulin-syringe measurements."
    target_product['bac_water_amount'] = "3.0 mL"
    target_product['concentration'] = "~0.67 mg/mL"
    target_product['typical_dose_range'] = "300–900 mcg total (split into 3 doses with gradual titration)."
    target_product['syringe_units_note'] = "At 0.67 mg/mL, 1 unit = 0.01 mL ≈ 6.67 mcg on a U-100 insulin syringe."
    target_product['administration_route'] = "Subcutaneous injection, 3x daily (morning, midday, bedtime)."
    
    target_product['dosing_phases'] = json.dumps([
        {"phase": "Weeks 1–2", "dose": "100 mcg", "units": "15 units", "volume": "0.15 mL"},
        {"phase": "Weeks 3–4", "dose": "200 mcg", "units": "30 units", "volume": "0.30 mL"},
        {"phase": "Weeks 5–12", "dose": "300 mcg", "units": "45 units", "volume": "0.45 mL"}
    ])
    
    target_product['concentration_math'] = "**DOSING EMPHASIS**: Frequency: Inject three times daily subcutaneously, spaced at least 4 hours apart (morning, midday, bedtime). GHRP-6 has a short half-life of approximately 2.5 hours[4], making multiple daily injections more effective than once-daily dosing for sustained GH elevation[5]. Each injection should be administered on an empty stomach (2–3 hours after meals, 30 minutes before eating) to maximize GH release[6]."
    
    target_product['reconstitution_steps'] = json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall to avoid foaming; do not shake.",
        "Gently swirl or roll the vial until the powder is completely dissolved.",
        "Label with date and concentration, then refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Use within 7 days of reconstitution for optimal potency.",
        "Important: This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption."
    ])
    
    target_product['supplies'] = json.dumps([
        "Peptide Vials (GHRP-6, 2 mg each): 12 weeks ≈ 32 vials (based on gradual titration to 300 mcg × 3 daily)",
        "Insulin Syringes (U-100): Per week: 21 syringes (3/day × 7 days). 12 weeks: 252 syringes (recommend 3 × 100-count boxes)",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 12 weeks (32 vials): 96 mL → 10 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site per injection. Per week: 42 swabs (2 per injection × 3 daily × 7 days). 12 weeks: 504 swabs → recommend 6 × 100-count boxes"
    ])
    
    target_product['protocol_goal'] = "Stimulate pulsatile GH release to support muscle growth, fat loss, and recovery[2][7]."
    target_product['protocol_schedule'] = "Three subcutaneous injections daily for 8–12 weeks, spaced at least 4 hours apart."
    target_product['protocol_dose_range'] = "100–300 mcg per injection with gradual titration (300–900 mcg total daily)."
    target_product['protocol_start_dose'] = "100 mcg per injection, 3x daily (300 mcg total) for Weeks 1–2."
    target_product['protocol_target_dose'] = "300 mcg per injection, 3x daily (900 mcg total) for Weeks 5–12."
    
    target_product['storage_lyophilized'] = "Lyophilized: freeze at −20 °C (−4 °F); dry, dark conditions. Allow vials to reach room temperature before opening to minimize condensation."
    target_product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days[8]. Do not refreeze reconstituted solution."
    
    target_product['important_notes'] = json.dumps([
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[9].",
        "Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce lipohypertrophy and local irritation[10].",
        "Inject slowly and wait a few seconds before withdrawing the needle.",
        "GHRP-6 may increase appetite in some users due to its ghrelin-mimicking properties[11].",
        "Document daily doses, timing, and sites to maintain consistency throughout the cycle."
    ])
    
    target_product['mechanism'] = "GHRP-6 functions as a synthetic ghrelin mimetic by binding to the growth hormone secretagogue receptor (GHS-R1a) in the pituitary gland and hypothalamus[1][12]. This activation triggers acute, pulsatile growth hormone release from somatotroph cells while simultaneously reducing somatostatin’s inhibitory brake on GH secretion[3]. Unlike continuous GH administration, GHRP-6 maintains physiological feedback controls — as GH and IGF-1 levels rise, endogenous somatostatin increases to prevent excessive elevation, keeping GH pulses within normal physiologic ranges[5]. Beyond its endocrine effects, GHRP-6 exhibits cytoprotective properties through interactions with the CD36 receptor on immune and muscle cells[2][13]. This secondary pathway activates cell-survival signaling cascades (such as PI3K/Akt) that help protect tissues from oxidative stress and inflammation."
    
    target_product['benefits'] = "Muscle Growth & Fat Loss: Elevated GH and IGF-1 levels support increased lean body mass and reduced fat mass over time[7][15].\nEnhanced Recovery: Improved sleep architecture (increased slow-wave sleep) and faster tissue repair[16].\nAppetite Stimulation: May increase hunger due to ghrelin receptor activation, potentially beneficial for weight gain goals[11].\nTissue Protection: Preclinical studies show cytoprotective effects including reduced scar formation, cardioprotection, and neuroprotection[2][14][17].\nJoint & Connective Tissue Health: May support collagen synthesis and connective tissue repair through elevated IGF-1[7]."
    
    target_product['side_effects'] = "Transient mild increases in cortisol and ACTH (typically not clinically significant)[18].\nIncreased appetite and potential water retention.\nOccasional injection-site reactions (redness, itching, mild swelling).\nPossible transient dizziness or flushed feeling immediately after injection due to rapid GH spike.\nGenerally well-tolerated in human trials at research doses with no major safety concerns reported[19]."
    
    target_product['lifestyle_factors'] = "Nutrition: Maintain adequate protein intake (1.6–2.2 g/kg body weight) to support anabolic processes. Time carbohydrate and fat intake away from injections to maximize GH release[6].\n\nTraining: Combine resistance training with moderate cardiovascular activity to leverage elevated GH/IGF-1 for muscle growth and fat oxidation.\n\nSleep: Prioritize 7–9 hours of quality sleep; GHRP-6’s effects on sleep architecture may enhance recovery[16].\n\nHydration: Maintain proper hydration to support metabolic processes and minimize water retention.\n\nStress Management: Chronic stress can interfere with GH secretion; incorporate stress-reduction techniques."
    
    target_product['injection_technique'] = "Subcutaneous guidance from clinical best-practice resources[20][21]:\n\nPreparation: Clean the vial stopper and injection site with alcohol swabs; allow to dry completely.\n\nDrawing the dose: Use a new sterile insulin syringe; draw the calculated units and check for air bubbles.\n\nSite selection: Rotate between abdomen (2+ inches from navel), outer thighs, and upper arms. Avoid repeatedly injecting the same spot[10][22].\n\nTechnique: Pinch a skinfold; insert needle at 45–90° angle into subcutaneous tissue (angle depends on needle length and body fat)[20][21].\n\nAdministration: Do not aspirate for subcutaneous injections. Inject slowly and steadily; hold for a few seconds before withdrawing[20].\n\nDisposal: Immediately dispose of used syringes and needles in a puncture-proof sharps container. Never reuse needles[9]."
    
    target_product['references'] = json.dumps([
        {"title": "Ghrelin receptor ligands.", "description": "GHS-R1a activation by GHRP-6.", "url": "https://pubmed.ncbi.nlm.nih.gov/15556285"},
        {"title": "CD36 and GHRP-6.", "description": "Cytoprotective effects via CD36.", "url": "https://pubmed.ncbi.nlm.nih.gov/22155166"},
        {"title": "Pulsatile GH release.", "description": "Physiological feedback controls.", "url": "https://pubmed.ncbi.nlm.nih.gov/12431980"},
        {"title": "GHRP-6 Half-life.", "description": "Short duration of action.", "url": "https://pubmed.ncbi.nlm.nih.gov/3133642"},
        {"title": "Endocrine effects of GHRPs.", "description": "Effectiveness of multiple daily doses.", "url": "https://pubmed.ncbi.nlm.nih.gov/7744018"},
        {"title": "Dietary timing and GH.", "description": "Empty stomach requirement.", "url": "https://pubmed.ncbi.nlm.nih.gov/10708516"},
        {"title": "Lean body mass and GH.", "description": "Clinical trial outcomes.", "url": "https://pubmed.ncbi.nlm.nih.gov/12711689"},
        {"title": "Peptide Stability.", "description": "Storage and Handling.", "url": "https://pubmed.ncbi.nlm.nih.gov/24751493"},
        {"title": "Safe injection practices.", "description": "Sharps disposal.", "url": "https://www.cdc.gov/injectionsafety/ip-guide/index.html"},
        {"title": "Subcutaneous site rotation.", "description": "Preventing lipohypertrophy.", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4900224/"},
        {"title": "Ghrelin and appetite.", "description": "Mechanism of hunger stimulation.", "url": "https://pubmed.ncbi.nlm.nih.gov/11270273"},
        {"title": "GHS receptor signaling.", "description": "Hypothalamic pathways.", "url": "https://pubmed.ncbi.nlm.nih.gov/10668045"},
        {"title": "Cytoprotection and GHRP-6.", "description": "Survival signaling cascades.", "url": "https://pubmed.ncbi.nlm.nih.gov/21803719"},
        {"title": "Cardioprotection by GHRP-6.", "description": "Ischemia/reperfusion injury.", "url": "https://pubmed.ncbi.nlm.nih.gov/16543166"},
        {"title": "GHRP-6 and Fat Loss.", "description": "Body composition effects.", "url": "https://pubmed.ncbi.nlm.nih.gov/11149495"},
        {"title": "GH and Sleep.", "description": "Slow-wave sleep enhancing.", "url": "https://pubmed.ncbi.nlm.nih.gov/15541604"},
        {"title": "Neuroprotection by GHRP-6.", "description": "CNS research findings.", "url": "https://pubmed.ncbi.nlm.nih.gov/23472064"},
        {"title": "Cortisol and Prolactin.", "description": "Minimal increases with GHRP.", "url": "https://pubmed.ncbi.nlm.nih.gov/8617309"},
        {"title": "Safety profile of GHRPs.", "description": "Clinical tolerance.", "url": "https://pubmed.ncbi.nlm.nih.gov/9536130"},
        {"title": "Subcutaneous injection angle.", "description": "Best practices.", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8268305/"},
        {"title": "Insulin syringe guidance.", "description": "Administration technique.", "url": "https://www.cdc.gov/diabetes/library/features/injection-technique.html"},
        {"title": "Injection site lipohypertrophy.", "description": "Importance of rotation.", "url": "https://pubmed.ncbi.nlm.nih.gov/26654157"},
        {"title": "GH feedback mechanisms.", "description": "Somatostatin regulation.", "url": "https://pubmed.ncbi.nlm.nih.gov/8940656"}
    ])

with open(filepath, 'w') as f:
    json.dump(products, f, indent=2)

print("Successfully updated products.json")
