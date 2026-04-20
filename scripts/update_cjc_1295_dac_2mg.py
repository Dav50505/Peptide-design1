#!/usr/bin/env python3
import json
import sqlite3
import os

def update_cjc_1295_dac():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'cjc-1295-dac-2mg'

    dosing_phases = [
        {"phase": "Weeks 1–12", "dose": "2,000 mcg (2 mg)", "units": "100 units"}
    ]
    
    supplies = [
        "**Peptide Vials (CJC-1295 DAC, 2 mg each):** 8 weeks: 8 vials (1 vial/week), 12 weeks: 12 vials (1 vial/week)",
        "**Insulin Syringes (U-100, 1 mL capacity):** Per week: 1 syringe. 8 weeks: 8 syringes, 12 weeks: 12 syringes",
        "**Bacteriostatic Water (10 mL bottles):** Use 1.0 mL per vial for reconstitution. 8 weeks (8 vials): 8 mL → 1 × 10 mL bottle, 12 weeks (12 vials): 12 mL → 2 × 10 mL bottles",
        "**Alcohol Swabs:** One for the vial stopper + one for the injection site each week. Per week: 2 swabs. 8 weeks: 16 swabs → recommend 1 × 100-count box, 12 weeks: 24 swabs → recommend 1 × 100-count box"
    ]

    reconstitution_steps = [
        "Remove the vial from the freezer/refrigerator and allow it to reach room temperature for 15–20 minutes before handling.",
        "Draw **1.0 mL** bacteriostatic water with a sterile syringe.",
        "Inject slowly down the inside wall of the vial; **avoid spraying directly onto the powder** to prevent foaming or denaturation.",
        "Gently swirl or roll the vial until fully dissolved (do not shake vigorously). The solution should be clear and colorless.",
        "Label with reconstitution date and refrigerate at **2–8 °C (35.6–46.4 °F)**, protected from light. Use within 25–30 days.",
        "**Disclaimer:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption."
    ]

    references = [
        {"title": "Journal of Clinical Endocrinology & Metabolism", "description": "Prolonged stimulation of GH and IGF-1 secretion by CJC-1295 in healthy adults", "url": "https://pubmed.ncbi.nlm.nih.gov/16352683/"},
        {"title": "Clinical Pharmacology & Therapeutics", "description": "DAC technology: albumin-binding for extended peptide half-life", "url": "https://pubmed.ncbi.nlm.nih.gov/15509743/"},
        {"title": "Journal of Clinical Endocrinology & Metabolism", "description": "Single and multiple dose pharmacokinetics of CJC-1295 in healthy subjects", "url": "https://pubmed.ncbi.nlm.nih.gov/16335123/"},
        {"title": "Growth Hormone & IGF Research (ScienceDirect)", "description": "Activation of the GH/IGF-1 axis by CJC-1295 and serum protein profile changes", "url": "https://pubmed.ncbi.nlm.nih.gov/16024921/"},
        {"title": "PubMed", "description": "Body composition and quality of life in adults with GH deficiency; effects of GH replacement", "url": "https://pubmed.ncbi.nlm.nih.gov/15297445/"},
        {"title": "PubMed", "description": "Physiology of growth hormone secretion during sleep", "url": "https://pubmed.ncbi.nlm.nih.gov/15297445/"},
        {"title": "Journal of Clinical Endocrinology & Metabolism", "description": "Safety and tolerability of CJC-1295 at various dose levels in healthy subjects", "url": "https://pubmed.ncbi.nlm.nih.gov/16410408/"},
        {"title": "Bachem", "description": "Handling and storage guidelines for peptides", "url": "https://www.bachem.com/service-support/peptide-handling-guide/"},
        {"title": "CDC", "description": "Preventing unsafe injection practices and clinical safety guidelines", "url": "https://www.cdc.gov/injectionsafety/index.html"},
        {"title": "MedlinePlus", "description": "Subcutaneous (SQ) injections: technique, site selection, and rotation", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "Endocrine Reviews", "description": "GHRH analogs and preservation of pulsatile GH secretion patterns", "url": "https://academic.oup.com/edrv/article/32/4/514/2354728"},
        {"title": "PubMed", "description": "Effect of tesamorelin on visceral fat in HIV-infected patients: randomized clinical trial", "url": "https://pubmed.ncbi.nlm.nih.gov/20562429/"},
        {"title": "NIBSC", "description": "Peptide storage recommendations and stability guidelines", "url": "https://www.nibsc.org/"},
        {"title": "Pure Lab Peptides", "description": "CJC-1295 DAC (2 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Sustained elevation of GH and IGF-1 levels supporting muscle growth, recovery, and lean body composition[4][5].",
        "Enhanced fat metabolism and potential reduction in visceral adiposity[12].",
        "Improved sleep quality — GHRH analogs may have somnogenic effects, increasing deep slow-wave sleep[6].",
        "Preserves natural GH pulsatility unlike exogenous GH administration[11]."
    ]
    
    side_effects = [
        "Common side effects may include transient flushing, injection-site reactions, water retention, or headache; serious adverse effects are uncommon at standard doses[7]."
    ]

    important_notes = [
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[9].",
        "Rotate injection sites weekly (abdomen, thighs, upper arms) to reduce local irritation[10].",
        "Inject on an empty stomach (at least 2 hours after a meal) as elevated blood sugar may blunt GH release.",
        "Document weekly dose, date, and site rotation to maintain consistency."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "CJC-1295 DAC dosage protocols leverage this long-acting growth hormone-releasing hormone (GHRH) analog’s unique albumin-binding technology, which extends its half-life to approximately 6–8 days[1][2]. By stimulating pulsatile growth hormone (GH) release while preserving natural GH rhythms, CJC-1295 DAC can elevate GH levels 2–10 fold and IGF-1 levels 1.5–3 fold in human studies[3]. Benefits may include enhanced muscle growth and recovery, improved fat metabolism, better sleep quality, and anti-aging effects through sustained GH/IGF-1 axis activation[4][5]. This educational protocol presents a once-weekly subcutaneous approach using a practical dilution for clear insulin-syringe measurements."
            p['bac_water_amount'] = "1.0 mL"
            p['concentration'] = "2.0 mg/mL (2,000 mcg/mL)"
            p['typical_dose_range'] = "2,000 mcg (2 mg) once weekly"
            p['syringe_units_note'] = "At 2.0 mg/mL, 1 unit = 0.01 mL = 20 mcg on a U-100 insulin syringe; full dose = 100 units (1.00 mL)."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['administration_route'] = "Subcutaneous injection, once weekly"
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "Frequency: Inject once weekly subcutaneously, preferably in the evening before bed to align with natural nocturnal GH surges[6]. The peptide’s extended half-life (~6–8 days) supports weekly administration without significant loss of activity between doses[1]."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Elevate endogenous GH and IGF-1 levels to support muscle growth, fat metabolism, recovery, and anti-aging research[4][5]."
            p['protocol_schedule'] = "Weekly subcutaneous injections for 8–12 weeks."
            p['protocol_dose_range'] = "2,000 mcg (2 mg) once weekly — one full vial per injection."
            p['protocol_start_dose'] = "2,000 mcg (2 mg) once weekly[7]. Conservative Option: 1,000 mcg (1 mg) weekly if exploring lower doses."
            p['protocol_target_dose'] = "2,000 mcg (2 mg) once weekly."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days. Avoid freeze–thaw[8]."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "CJC-1295 DAC is a modified 30-amino-acid GHRH analog conjugated to a Drug Affinity Complex (DAC) that covalently binds to serum albumin after injection[1]. This albumin binding dramatically extends the peptide’s half-life from minutes to approximately 6–8 days, enabling once-weekly dosing[2]. CJC-1295 binds to GHRH receptors on pituitary somatotrope cells, amplifying GH synthesis and pulsatile release. Importantly, it elevates basal GH levels while preserving the natural rhythm of GH pulses — the frequency and amplitude remain intact[11]. Clinical trials demonstrate sustained 2–10 fold increases in GH and 1.5–3 fold increases in IGF-1, with elevated IGF-1 persisting for up to 28 days after multiple doses[3]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Pair with a balanced, protein-forward diet tailored to energy and recovery needs. Combine resistance training and aerobic activity to reinforce anabolic and metabolic adaptations. Prioritize sleep quality — GH is primarily secreted during slow-wave sleep[6]. Avoid eating 2+ hours before injection to optimize GH release response."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry completely. Pinch about an inch of skin at the injection site (lower abdomen, outer thigh, or upper arm)[10]. Insert the needle at a 90° angle into the pinched fold (use 45° if minimal subcutaneous fat)[10]. Depress the plunger fully, then withdraw the needle and dispose in a sharps container. Rotate sites weekly to prevent lipohypertrophy — for example, alternate between left and right abdomen[10]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            item_data = p
            break
    else:
        print("CJC-1295 DAC 2mg not found in JSON")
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
            administration_route = ?,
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
            item_data.get('administration_route', ''),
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
    update_cjc_1295_dac()
