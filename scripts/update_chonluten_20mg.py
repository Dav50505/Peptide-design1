import json
import sqlite3
import os

def update_chonluten():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'chonluten-20mg'

    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "250 mcg (0.25 mg)", "units": "3.75 units", "volume": "0.0375 mL"},
        {"phase": "Weeks 3–4", "dose": "500 mcg (0.5 mg)", "units": "7.5 units", "volume": "0.075 mL"},
        {"phase": "Weeks 5–6", "dose": "1,000 mcg (1 mg)", "units": "15 units", "volume": "0.15 mL"},
        {"phase": "Weeks 7–8", "dose": "1,500 mcg (1.5 mg)", "units": "22.5 units", "volume": "0.225 mL"},
        {"phase": "Weeks 9–10", "dose": "2,000 mcg (2 mg)", "units": "30 units", "volume": "0.30 mL"},
        {"phase": "Weeks 11–12", "dose": "3,000 mcg (3 mg)", "units": "45 units", "volume": "0.45 mL"},
        {"phase": "Weeks 13–14", "dose": "4,000 mcg (4 mg)", "units": "60 units", "volume": "0.60 mL"},
        {"phase": "Weeks 15–16", "dose": "4,000 mcg (4 mg)", "units": "60 units", "volume": "0.60 mL"}
    ]
    
    supplies = [
        "Peptide Vials (Chonluten, 20 mg each): 8 weeks ≈ 3 vials (45.5 mg total), 12 weeks ≈ 6 vials (115.5 mg total), 16 weeks ≈ 12 vials (227.5 mg total)",
        "Insulin Syringes (U‑100): Per week: 7 syringes (1/day). 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle, 12 weeks (6 vials): 18 mL → 2 × 10 mL bottles, 16 weeks (12 vials): 36 mL → 4 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100‑count boxes, 12 weeks: 168 swabs → recommend 2 × 100‑count boxes, 16 weeks: 224 swabs → recommend 3 × 100‑count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Important: This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption."
    ]

    references = [
        {"title": "Int J Mol Sci (2022)", "description": "Peptides Regulating Proliferative Activity and Inflammatory Pathways in the Monocyte/Macrophage THP-1 Cell Line", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9000109/"},
        {"title": "Biomedicines (2025)", "description": "Overcoming Oral Cavity Barriers for Peptide Delivery Using Advanced Pharmaceutical Techniques and Nano-Formulation Platforms", "url": "https://doi.org/10.3390/biomedicines13112735"},
        {"title": "Sigma-Aldrich", "description": "Peptide Handling Guide (storage, reconstitution, and stability recommendations)", "url": "https://www.sigmaaldrich.com/technical-documents/articles/biology/peptide-handling-guide.html"},
        {"title": "CDC (Subcut Injection PDF)", "description": "You Call the Shots: Subcutaneous Injection Technique", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "Signal Transduction and Targeted Therapy (2022)", "description": "Therapeutic peptides: current applications and future directions", "url": "https://www.nature.com/articles/s41392-022-01004-w"},
        {"title": "CDC", "description": "Preventing Unsafe Injection Practices (clinical safety guidance)", "url": "https://www.cdc.gov/injection-safety/hcp/clinical-guidance/index.html"},
        {"title": "WHO (2021)", "description": "Guidance on preparation and administration of subcutaneous injections", "url": "https://www.who.int/publications/i/item/9789240036284"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Alzheimer’s Drug Discovery Foundation (2015)", "description": "Epithalamin/Epithalon Evidence Summary (bioregulator peptide context)", "url": "https://www.alzdiscovery.org/cognitive-vitality/ratings/epithalamin"},
        {"title": "Pure Lab Peptides", "description": "Chonluten (20 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "May support bronchopulmonary tissue function and respiratory cell regulation based on bioregulator peptide research[1].",
        "Cell‑culture studies suggest modulation of inflammatory and proliferative pathways in monocyte/macrophage models[1]."
    ]
    
    side_effects = [
        "Short peptides in this class generally show favorable tolerability profiles in preclinical settings[5].",
        "Occasional mild injection‑site reactions (redness/itch) may occur with subcutaneous administration."
    ]

    important_notes = [
        "**CRITICAL DOSING ACCURACY**: At the recommended concentration of 6.67 mg/mL, each 'unit' on a U-100 syringe corresponds to exactly 66.67 mcg. Due to the very small volumes required for initial doses (3.75 units), the use of 30-unit or 50-unit insulin syringes is STRONGLY RECOMMENDED to ensure precise measurement.",
        "Use new sterile insulin syringes; dispose in a sharps container[6].",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Chonluten is a short bioregulatory tripeptide (Glu‑Asp‑Gly) studied for its effects on bronchopulmonary tissue and inflammatory pathways in monocyte/macrophage cell models[1]. As a small peptide with poor oral stability, subcutaneous injection is the indicated parenteral route[2]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "6.67 mg/mL"
            p['typical_dose_range'] = "250–4,000 mcg once daily (gradual titration over 8–16 weeks)."
            p['syringe_units_note'] = "**CRITICAL**: At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.67 mcg. For precision, a 30-unit or 50-unit syringe is recommended for volumes below 10 units."
            p['storage_quick_note'] = "Lyophilized: refrigerate at 4 °C (39.2 °F) short‑term or freeze at −20 °C (−4 °F) long‑term; after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "**DOSING EMPHASIS**: Frequency: Inject once daily subcutaneously. For ≤10‑unit (≤0.10 mL) administrations during Weeks 1–4, use 30‑ or 50‑unit insulin syringes for improved readability and exact dose delivery."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support bronchopulmonary tissue function and modulate inflammatory pathways[1]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–16 weeks with gradual titration."
            p['protocol_dose_range'] = "250–4,000 mcg daily with incremental increases every 1–2 weeks."
            p['protocol_start_dose'] = "250 mcg daily (3.75 units); increase by 250–500 mcg every 1–2 weeks."
            p['protocol_target_dose'] = "4,000 mcg daily (60 units) by Weeks 13–16."
            p['storage_lyophilized'] = "Lyophilized (short‑term): Refrigerate at 4 °C (39.2 °F) in dry, dark conditions. Lyophilized (long‑term): Store at −20 °C (−4 °F) or colder; minimize moisture exposure. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within days to weeks and avoid freeze–thaw."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Chonluten (Glu‑Asp‑Gly) is a short bioregulatory peptide studied within the Khavinson peptide bioregulator framework targeting bronchopulmonary tissues[1]. In vitro research using monocyte/macrophage (THP‑1) cell models indicates Chonluten may modulate proliferative activity and inflammatory pathways at concentrations in the nanomolar range[1]. Short peptides such as Chonluten typically exhibit poor oral bioavailability due to enzymatic degradation and limited mucosal permeability, supporting subcutaneous administration as the preferred route[2][5]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Maintain a balanced diet rich in antioxidants to support respiratory tissue health. Engage in regular aerobic activity appropriate to fitness level. Prioritize sleep and stress management to support immune function and recovery. Avoid smoking and minimize exposure to respiratory irritants."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45° into subcutaneous tissue using a 25–27 gauge, ⅝‑inch needle[4]. Do not aspirate for subcutaneous injections; inject slowly and steadily[4]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[8]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            item_data = p
            break
    else:
        print("Chonluten 20mg not found in JSON")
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
    update_chonluten()
