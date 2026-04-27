import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

mots_c_5mg_data = {
    "name": "MOTS-C",
    "slug": "mots-c-5mg",
    "category": "Mitochondrial Peptide",
    "dosage": "5 mg vial",
    "vial_size": "5 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "~1.67 mg/mL",
    "typical_dose_range": "500\u20131500 mcg once daily",
    "syringe_units_note": "At 1.67 mg/mL, 1 unit = 0.01 mL \u2248 16.7 mcg on a U-100 insulin syringe.",
    "storage_quick_note": "Lyophilized: freeze at \u221220 \u00b0C; after reconstitution: refrigerate at 2\u20138 \u00b0C, use within 2\u20134 weeks.",
    "administration_route": "Subcutaneous injection once daily.",
    "dosing_phases": "[{\"phase\": \"Weeks 1\\u20132\", \"dose\": \"500 mcg\", \"units\": \"30 units\", \"volume\": \"0.30 mL\"}, {\"phase\": \"Weeks 3\\u20134\", \"dose\": \"1,000 mcg\", \"units\": \"60 units\", \"volume\": \"0.60 mL\"}, {\"phase\": \"Weeks 5\\u20138+\", \"dose\": \"1,500\\u20132,000 mcg\", \"units\": \"90\\u2013120 units\", \"volume\": \"0.90\\u20131.20 mL\"}]",
    "concentration_math": "5 mg vial + 3.0 mL bacteriostatic water \\u2192 ~1.67 mg/mL (1,667 mcg/mL) concentration.\n\nTo find injection volume: desired dose (mcg) \\u00f7 1,667 mcg/mL = mL to draw.\nMultiply mL \\u00d7 100 for units on a U-100 syringe.\nExample: 500 mcg \\u00f7 1,667 \\u2248 0.30 mL (30 units).",
    "reconstitution_steps": "[\"Allow the MOTS-C vial to reach room temperature before reconstitution.\", \"Clean the rubber stopper with an alcohol swab.\", \"Slowly inject 3.0 mL of bacteriostatic water into the vial, aiming at the side wall to avoid foaming.\", \"Gently swirl the vial until the powder is fully dissolved. Do not shake.\", \"Once clear, store the reconstituted MOTS-C in the refrigerator (2\u20138 \\u00b0C/35.6\u201346.4 \\u00b0F).\"]",
    "supplies": "[\"Peptide Vials (MOTS-C, 5 mg each): 8 weeks \\u2248 11 vials, 12 weeks \\u2248 18 vials, 16 weeks \\u2248 25 vials\", \"Insulin Syringes (U-100): 1 syringe per daily dose (7 per week). 8 weeks: 56 syringes\", \"Bacteriostatic Water (10 mL): 1 bottle per 3 vials (approx. 4 bottles for 8 weeks)\", \"Alcohol Swabs: 2 swabs per injection (vial stopper + site)\", \"Sharps container \\u2014 for safe disposal of used syringes\"]",
    "protocol_goal": "Optimize metabolic homeostasis, enhance mitochondrial function, and support exercise-mimetic benefits through AMPK activation.",
    "protocol_schedule": "Daily subcutaneous injections over 8 to 16-week cycles.",
    "protocol_dose_range": "500 mcg to 2,000 mcg per day.",
    "protocol_start_dose": "500 mcg daily (Weeks 1\u20132) to assess metabolic tolerance.",
    "protocol_target_dose": "1,000\u20132,000 mcg daily (Weeks 3\u20138+).",
    "storage_lyophilized": "Store at \u221220 \\u00b0C (\\u22124 \\u00b0F) for maximum stability (up to 24 months).",
    "storage_reconstituted": "Store at 2\u20138 \\u00b0C (35.6\u201346.4 \\u00b0F). Use within 2\u20134 weeks for optimal potency.",
    "important_notes": "[\"Administer MOTS-C daily to maintain steady mitochondrial signaling, as it has a relatively short half-life.\", \"The larger reconstitution volume (3.0 mL) is intentional to improve dosing accuracy on standard syringes.\", \"For doses >100 units (1.0 mL), consider splitting into two separate injection sites for comfort.\", \"Rotate injection sites systematically (abdomen, thighs, upper arms) to prevent localized irritation.\", \"Avoid mixing MOTS-C with other peptides in the same syringe unless directed by an expert.\"]",
    "mechanism": "MOTS-C (Mitochondrial Open Reading Frame of the 12S rRNA Type-c) is a 16-amino-acid peptide encoded within the mitochondrial genome. It functions as a mitochondrial-derived hormone that translocates to the nucleus in response to metabolic stress. Its primary mechanism involves activating the AMPK (AMP-activated protein kinase) pathway, which enhances glucose uptake, increases fatty acid oxidation, and improves insulin sensitivity. By mimicking the metabolic signals of exercise, it promotes mitochondrial biogenesis and cellular homeostasis, potentially counteracting age-related metabolic decline.",
    "benefits": "[\"Enhanced metabolic flexibility and glucose regulation.\", \"Improved insulin sensitivity and lipid metabolism.\", \"Activation of exercise-mimetic pathways (AMPK signaling).\", \"Preservation of muscle mass and physical performance during aging.\", \"Increased mitochondrial biogenesis and cellular energy efficiency.\"]",
    "side_effects": "[\"Injection site reactions (redness, itching, or mild swelling) are common but transient.\", \"Potential for metabolic shifts; monitor for symptoms of hypoglycemia if combined with other agents.\", \"Brief 'flushing' or warm sensation following injection has been infrequently reported.\"]",
    "lifestyle_factors": "Timing: Many users prefer morning administration to align with natural metabolic cycles.\r\nExercise: MOTS-C synergizes with physical activity; consider injecting 30\u201360 minutes before resistance or endurance training.\r\nDiet: A balanced diet rich in micronutrients supports mitochondrial health and the peptide's metabolic effects.\r\nHydration: Maintain adequate fluid intake to support cellular metabolism and detoxification processes.",
    "injection_technique": "Clean the vial stopper and injection site with alcohol swabs; allow to air-dry completely.\r\nUsing a sterile U-100 insulin syringe, draw the calculated volume based on your current titration phase.\r\nInject into subcutaneous fatty tissue (e.g., abdomen, outer thigh) at a 45\u201390\\u00b0 angle.\r\nDepress the plunger slowly and steadily; do not rub the injection site after withdrawing the needle.\r\nRotate injection sites daily to maintain skin health and absorption consistency.",
    "references": "[{\"title\": \"Cell Metabolism (2015)\", \"description\": \"The mitochondrial-derived peptide MOTS-c promotes metabolic homeostasis and reduces obesity and insulin resistance.\", \"url\": \"https://pubmed.ncbi.nlm.nih.gov/25738459/\"}, {\"title\": \"Nature Communications (2021)\", \"description\": \"MOTS-c is an exercise-induced peptide that improves physical capacity and metabolic health.\", \"url\": \"https://www.nature.com/articles/s41467-020-20790-0\"}, {\"title\": \"Aging (2018)\", \"description\": \"Mitochondrial-derived peptides in aging and age-related diseases.\", \"url\": \"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6075457/\"}, {\"title\": \"Journal of Clinical Medicine (2023)\", \"description\": \"Emerging roles of MOTS-c in metabolic and age-related disorders: potential therapeutic implications.\", \"url\": \"https://www.mdpi.com/2077-0383/12/15/4875\"}, {\"title\": \"Bachem Technical Guide\", \"description\": \"Handling and storage guidelines for mitochondrial and therapeutic peptides.\", \"url\": \"https://www.bachem.com/service-support/peptide-handling-guide/\"}]",
    "protocol": "# MOTS-C (5 mg vial) Dosage Protocol\r\n## Quickstart Highlights\r\nMOTS-C is a 16\\u2011amino-acid mitochondrial\\u2011derived peptide encoded in the mtDNA 12S rRNA region[1][2]. Discovered in 2015, it enhances metabolic homeostasis through AMPK activation[1][3], increases sharply with exercise (~12\\u2011fold in muscle)[3], and declines with age. This educational protocol presents a once\\u2011daily subcutaneous approach aligned with preclinical findings and emerging clinical use.\r\n\r\n* **Reconstitute**: Add 3.0 mL bacteriostatic water \\u2192 ~1.67 mg/mL concentration.\r\n* **Typical daily range**: 500\\u20131500 mcg once daily (gradual titration from 500 mcg).\r\n* **Easy measuring**: At 1.67 mg/mL, 1 unit = 0.01 mL \\u2248 16.7 mcg on a U\\u2011100 insulin syringe.\r\n* **Storage**: Lyophilized: freeze at \\u221220 \\u00b0C (\\u22124 \\u00b0F); after reconstitution, refrigerate at 2\\u20138 \\u00b0C (35.6\\u201346.4 \\u00b0F) and use within 2\\u20134 weeks.\r\n\r\n## Dosing & Reconstitution Guide\r\n*Educational guide for titration and reconstitution*\r\n\r\n### Standard Daily Titration (3 mL = 1.67 mg/mL)\r\n| Phase | Daily Dose (mcg) | Units (U-100) | Volume (mL) |\r\n| :--- | :--- | :--- | :--- |\r\n| Weeks 1\\u20132 | 500 mcg | 30 units | 0.30 mL |\r\n| Weeks 3\\u20134 | 1,000 mcg | 60 units | 0.60 mL |\r\n| Weeks 5\\u20138+ | 1,500\\u20132,000 mcg | 90\\u2013120 units | 0.90\\u20131.20 mL |\r\n\r\n**Frequency:** Administer once daily subcutaneously. For doses over 100 units, consider splitting into two injection sites."
}

updated = False
for p in products:
    if p.get('slug') == "mots-c-5mg":
        p.update(mots_c_5mg_data)
        updated = True
        break

if not updated:
    # If not found by slug, find by ID 48
    for p in products:
        if p.get('id') == 48:
            p.update(mots_c_5mg_data)
            updated = True
            break

if updated:
    with open(filepath, 'w') as f:
        json.dump(products, f, indent=2)
    print("Successfully updated MOTS-C (5 mg) data in products.json")
else:
    print("MOTS-C (5 mg) entry not found in products.json")
