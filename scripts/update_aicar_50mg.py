import json
import sqlite3
import os

def update_aicar_50mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'aicar-50mg'

    # New data from user
    description = "AICAR (5-aminoimidazole-4-carboxamide ribonucleoside) is a research compound that activates AMP-activated protein kinase (AMPK)[1], earning the nickname “exercise pill” after studies showed sedentary animals given AICAR experienced dramatic endurance improvements[2]. AICAR is prohibited in sports (WADA classifies it as a metabolic modulator) and is not approved for therapeutic use in humans[1]. This educational protocol presents a once-daily subcutaneous approach for research purposes only."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "1,000 mcg (1 mg)", "volume": "6 units (0.06 mL)"},
        {"phase": "Weeks 3–4", "dose": "2,000 mcg (2 mg)", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 5–8", "dose": "3,000 mcg (3 mg)", "volume": "18 units (0.18 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (AICAR, 50 mg each): 8 weeks (gradual 1–3 mg/day) ≈ 3 vials; 12 weeks (2–5 mg/day advanced) ≈ 8 vials",
        "Insulin Syringes (U-100, or 30/50-unit for precision): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle; 12 weeks (8 vials): 24 mL → 3 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day); 8 weeks: 112 swabs → recommend 2 × 100-count boxes; 12 weeks: 168 swabs → recommend 2 × 100-count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "U.S. Anti-Doping Agency (USADA) — What Athletes Should Know About AICAR", "url": "https://www.usada.org/spirit-of-sport/education/what-athletes-should-know-about-aicar-and-other-prohibited-ampk-activated-protein-kinase-activators/"},
        {"title": "PubMed — Doping control study of AICAR; endurance enhancement in sedentary animals (Drug Testing and Analysis, 2017)", "url": "https://pubmed.ncbi.nlm.nih.gov/20455205/"},
        {"title": "PMC — AICAR treatment for 14 days normalizes obesity-induced dysregulation in skeletal muscle (Am. J. Physiol., 2010)", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2867512/"},
        {"title": "MDPI (Int J Mol Sci) — AICAR prevents and reverses diabetic polyneuropathy by regulating mitophagy (2024)", "url": "https://www.mdpi.com/1422-0067/25/1/123"},
        {"title": "PubMed — Acadesine (AICAR) Phase I/II study; maximum tolerated dose 210 mg/kg IV (Cancer Chemother Pharmacol, 2013)", "url": "https://pubmed.ncbi.nlm.nih.gov/23728639/"},
        {"title": "Cell Signaling Technology — AICAR (Acadesine) Product Data Sheet; AMPK activation mechanism", "url": "https://www.cellsignal.com/products/activators-inhibitors-substrates/aicar-acadesine/9944"},
        {"title": "JAMA Network — Effect of adenosine-regulating agent acadesine in cardiac surgery; IV infusion protocol (JAMA, 1997)", "url": "https://jamanetwork.com/journals/jama/article-abstract/414800"},
        {"title": "Endocrinology (OUP) — AICAR stimulates fatty acid oxidation via β-adrenergic pathway in skeletal muscle", "url": "https://pubmed.ncbi.nlm.nih.gov/11713213/"},
        {"title": "PMC — AICAR enhances glucose transport and mitochondrial function in muscle cells", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3969145/"},
        {"title": "NCBI Bookshelf — Best practices for injection procedures; asepsis, preparation, and administration", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"},
        {"title": "MedlinePlus — Subcutaneous (SQ) injections: patient instructions for proper technique (NIH, 2023)", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "CDC — Vaccine administration: subcutaneous route guidelines (angle, site selection, no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "PMC — Pharmacologic considerations of subcutaneous drug injection; bioavailability review", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "Pure Lab Peptides — AICAR 50mg product specification and storage instructions (2025)", "url": "https://purelabpeptides.com/"},
        {"title": "Biolog Life Science Institute — Technical Information about AICAR-5′-MP (AICA Ribonucleotide); stability", "url": "https://www.biolog.de/technical-information/aicar-ribonucleotide/"}
    ]

    benefits = [
        "Endurance Enhancement: Sedentary mice treated with AICAR showed a remarkable +44% increase in endurance without training[2], demonstrating exercise-mimetic effects.",
        "Metabolic Improvements: Increases mitochondrial enzymes, fatty-acid oxidation capacity, and skeletal muscle glucose uptake[3][6]; improves insulin sensitivity in animal models.",
        "Therapeutic Potential: Research suggests potential for diabetic neuropathy protection and metabolic syndrome treatment in animal models[7]."
    ]

    side_effects = [
        "Generally well tolerated in studies; possible mild injection-site reactions (redness, irritation) with subcutaneous use.",
        "Safety Profile: Human trials (acadesine, IV) showed tolerable safety up to 210 mg/kg single dose with only mild, transient side effects[5]; research subcutaneous doses are a small fraction of this."
    ]

    important_notes = [
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[11].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose, administration time, and site rotation for consistency.",
        "AICAR is prohibited by WADA and not approved for human therapeutic use[1]."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    aicar_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~16.7 mg/mL"
            p['typical_dose_range'] = "1,000–3,000 mcg once daily (conservative gradual approach)"
            p['syringe_units_note'] = "At 16.7 mg/mL, 1 unit = 0.01 mL ≈ 167 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) for up to 4 weeks; avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "50 mg ÷ 3.0 mL = ~16.7 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Activate AMPK pathways to mimic exercise-like metabolic effects[1][6]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (research protocols)."
            p['protocol_dose_range'] = "1,000–3,000 mcg daily (conservative); up to 5,000 mcg in advanced protocols."
            p['protocol_start_dose'] = "1,000 mcg daily; increase by 1,000 mcg every 2 weeks as tolerated."
            p['protocol_target_dose'] = "2,000–3,000 mcg daily by Weeks 3–8 (conservative)."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; stable up to 24 months[14]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use bacteriostatic water; stable ~4 weeks[14]. Allow vials to reach room temperature before opening to minimize condensation."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "AICAR (5-aminoimidazole-4-carboxamide ribonucleoside) functions as an AMPK agonist, essentially mimicking an energy-depleted cellular state[6]. After administration, AICAR enters skeletal muscle and other cells where it is metabolized to ZMP (AICAR monophosphate), an analog of AMP that directly activates AMP-activated protein kinase (AMPK)[6]. AMPK serves as the master regulator of cellular energy homeostasis, and its activation stimulates glucose uptake and fatty-acid oxidation in muscle while promoting mitochondrial biogenesis to boost cellular energy output[1][6]. This metabolic shift “tricks” cells into responding as if exercising or fasting, activating pathways that improve energy metabolism and endurance capacity without actual physical activity."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Maintain a balanced, protein-adequate diet to support metabolic adaptations.\n\nCombine with structured exercise programs to potentially amplify AMPK-mediated benefits.\n\nPrioritize sleep quality (7–9 hours) to optimize cellular recovery and energy metabolism.\n\nMonitor hydration status, especially during endurance activities."
            p['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs; allow to dry completely[11].\nPinch a skinfold at the chosen site; insert the needle at 45–90° angle into subcutaneous tissue[12].\nInject slowly and steadily; do not aspirate for subcutaneous injections[12].\nWait a few seconds after full injection before withdrawing the needle.\nRotate sites systematically (abdomen at least 2 inches from navel, outer thighs, back of upper arms) to prevent lipohypertrophy[11].\nApply gentle pressure with gauze if minor bleeding occurs; do not rub the injection site[11]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            aicar_data = p
            break
    else:
        print("AICAR 50mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated src/data/products.json")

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
            aicar_data['description'],
            aicar_data['bac_water_amount'],
            aicar_data['concentration'],
            aicar_data['typical_dose_range'],
            aicar_data['syringe_units_note'],
            aicar_data['storage_quick_note'],
            aicar_data['dosing_phases'],
            aicar_data['concentration_math'],
            aicar_data['reconstitution_steps'],
            aicar_data['supplies'],
            aicar_data['protocol_goal'],
            aicar_data['protocol_schedule'],
            aicar_data['protocol_dose_range'],
            aicar_data['protocol_start_dose'],
            aicar_data['protocol_target_dose'],
            aicar_data['storage_lyophilized'],
            aicar_data['storage_reconstituted'],
            aicar_data['important_notes'],
            aicar_data['mechanism'],
            aicar_data['benefits'],
            aicar_data['side_effects'],
            aicar_data['lifestyle_factors'],
            aicar_data['injection_technique'],
            aicar_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_aicar_50mg()
