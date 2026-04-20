import json
import sqlite3
import os

def update_cagrilintide_10mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'cagrilintide-10mg'

    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "0.6 mg", "units": "18 units", "volume": "0.18 mL"},
        {"phase": "Weeks 3–4", "dose": "1.2 mg", "units": "36 units", "volume": "0.36 mL"},
        {"phase": "Weeks 5–6", "dose": "2.4 mg", "units": "72 units", "volume": "0.72 mL"},
        {"phase": "Weeks 7–16 (Maintenance)", "dose": "4.5 mg", "units": "135 units", "volume": "1.35 mL"}
    ]
    
    supplies = [
        "Peptide Vials (Cagrilintide, 10 mg each): 8 weeks ≈ 2 vials (17.4 mg total needed), 12 weeks ≈ 4 vials (35.4 mg total needed), 16 weeks ≈ 6 vials (53.4 mg total needed)",
        "Syringes: Weeks 1–6 (doses ≤72 units): U‑100 insulin syringes work well. Weeks 7+ (doses >100 units): 3 mL syringes with 25–27G subcutaneous needles. Per week: 1 syringe. 8 weeks: 8 syringes, 12 weeks: 12 syringes, 16 weeks: 16 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (2 vials): 6 mL → 1 × 10 mL bottle, 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles, 16 weeks (6 vials): 18 mL → 2 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each week. Per week: 2 swabs. 8 weeks: 16 swabs, 12 weeks: 24 swabs, 16 weeks: 32 swabs → recommend 1 × 100‑count box"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming or vigorous agitation.",
        "Gently swirl or roll until fully dissolved (do not shake).",
        "Label with date and concentration; refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
        "Use within 30 days of reconstitution; discard if cloudy or particulate matter appears.",
        "Important: This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment."
    ]

    references = [
        {"title": "The Lancet (2021)", "description": "Once‑weekly cagrilintide for weight management: phase 2 dose‑finding trial (Lau et al.)", "url": "https://pubmed.ncbi.nlm.nih.gov/34798060/"},
        {"title": "Int J Mol Sci (2024)", "description": "Amylin, another important neuroendocrine hormone for treatment of diabesity", "url": "https://pubmed.ncbi.nlm.nih.gov/38338796/"},
        {"title": "PMC (2022)", "description": "Mediators of amylin action in metabolic control", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9025724/"},
        {"title": "The Lancet (2021)", "description": "Cagrilintide phase 2 trial: 10.8% weight loss at 4.5 mg dose over 26 weeks", "url": "https://www.sciencedirect.com/science/article/abs/pii/S0140673621017517/"},
        {"title": "N Engl J Med (2025)", "description": "REDEFINE 1: Coadministered cagrilintide and semaglutide in adults with overweight or obesity", "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2502081"},
        {"title": "The Lancet (2021)", "description": "Cagrilintide + semaglutide phase 1b trial: safety, tolerability, pharmacokinetics (Enebo et al.)", "url": "https://pubmed.ncbi.nlm.nih.gov/33894838/"},
        {"title": "J Med Chem (2021)", "description": "Development of cagrilintide: a long‑acting amylin analogue", "url": "https://pubs.acs.org/doi/10.1021/acs.jmedchem.1c00565"},
        {"title": "Brain Res Rev (2005)", "description": "Pancreatic amylin as a centrally acting satiating hormone", "url": "https://pubmed.ncbi.nlm.nih.gov/15777188/"},
        {"title": "PMC (2006)", "description": "Pancreatic signals controlling food intake: insulin, glucagon, and amylin", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC1642707/"},
        {"title": "PMC (2016)", "description": "Amylin‑mediated control of glycemia, energy balance, and cognition", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4960334/"},
        {"title": "PMC (2024)", "description": "Clinical pharmacokinetics of semaglutide: systematic review (includes cagrilintide PK data)", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11579207/"},
        {"title": "N Engl J Med (2025)", "description": "REDEFINE 2: Cagrilintide–semaglutide in adults with overweight/obesity and type 2 diabetes", "url": "https://pubmed.ncbi.nlm.nih.gov/40544432/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous injection technique and site guidance", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "CDC (PDF)", "description": "You Call the Shots: subcutaneous injection diagram and best practices", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf"},
        {"title": "PMC (2019)", "description": "Subcutaneous drug delivery: pharmacologic considerations and techniques", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "American College of Cardiology (2025)", "description": "REDEFINE 1 and REDEFINE 2 journal scan summary", "url": "https://www.acc.org/Latest-in-Cardiology/Journal-Scans/2025/03/REDEFINE-1-and-REDEFINE-2"},
        {"title": "The Lancet (2023)", "description": "Efficacy and safety of CagriSema in type 2 diabetes: phase 2 trial (Frias et al.)", "url": "https://pubmed.ncbi.nlm.nih.gov/37392742/"},
        {"title": "PMC (2024)", "description": "Efficacy and safety of cagrilintide and CagriSema: systematic review and meta‑analysis", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11642503/"},
        {"title": "Pure Lab Peptides", "description": "Cagrilintide (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Weight reduction: In the phase 2 trial, cagrilintide 4.5 mg weekly produced approximately 10.8% body weight loss over 26 weeks versus 3.0% with placebo[4].",
        "Combination therapy: When combined with semaglutide 2.4 mg (CagriSema), phase 3 REDEFINE trials showed approximately 20% weight loss at 68 weeks, exceeding results with either agent alone[5][12].",
        "Dose‑dependent efficacy: Higher doses (2.4–4.5 mg) demonstrate greater weight loss than lower doses (0.3–1.2 mg)[4]."
    ]

    side_effects = [
        "Side effects: Primarily gastrointestinal—nausea, vomiting, diarrhea, and constipation—which are generally mild‑to‑moderate and transient[4][5]. Gradual titration helps minimize these effects.",
        "Injection‑site reactions: Occasional mild redness or irritation at subcutaneous injection sites."
    ]

    important_notes = [
        "Use new sterile syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) weekly to reduce local irritation.",
        "Gradual dose escalation minimizes gastrointestinal side effects such as nausea[4][6].",
        "Document weekly dose, injection site, and any adverse effects to maintain consistency.",
        "For maintenance doses requiring >1.0 mL, ensure you have appropriately sized syringes (3 mL)."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    cagri_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Cagrilintide is a long‑acting acylated analogue of the pancreatic hormone amylin, designed for once‑weekly subcutaneous administration[1]. It activates central amylin receptors to promote satiety, slow gastric emptying, and reduce food intake[2][3]. In phase 2 and phase 3 trials, cagrilintide produced dose‑dependent weight loss with a predominantly gastrointestinal side‑effect profile[4][5]."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~3.33 mg/mL"
            p['typical_dose_range'] = "0.6–4.5 mg once weekly"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 0.0333 mg (33.3 mcg) on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: store frozen at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 30 days."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "Note: The maintenance dose of 4.5 mg requires 135 units (1.35 mL), which exceeds a standard U‑100 insulin syringe capacity. Use a 3 mL syringe with an appropriate subcutaneous needle (e.g., 25–27G, ½–⅝ inch) for doses above 1.0 mL. For titration doses (≤72 units), a U‑100 insulin syringe provides excellent accuracy."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support satiety, reduce food intake, and promote weight management over time[2][4]."
            p['protocol_schedule'] = "Weekly subcutaneous injections for 12–16 weeks (or longer as appropriate)."
            p['protocol_dose_range'] = "0.6–4.5 mg weekly with gradual titration every 2 weeks."
            p['protocol_start_dose'] = "0.6 mg weekly for the first 2 weeks to assess tolerability."
            p['protocol_target_dose'] = "4.5 mg weekly by Weeks 7–8; maintain at this dose."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 30 days and avoid freeze–thaw cycles."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Cagrilintide is an acylated, long‑acting analogue of amylin—a hormone co‑secreted with insulin from pancreatic beta cells[2][7]. Native amylin promotes satiation, slows gastric emptying, and inhibits postprandial glucagon secretion[8][9]. By acting on central amylin receptors (particularly in the area postrema and hindbrain), cagrilintide reduces appetite and energy intake[3][10]. Lipid modifications extend its half‑life to approximately 160–195 hours, enabling once‑weekly dosing[6][11]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps(side_effects, ensure_ascii=False)
            p['lifestyle_factors'] = "Pair with a balanced, protein‑forward diet tailored to individual energy needs. Combine resistance training and aerobic activity to support metabolic health and preserve lean mass. Prioritize adequate sleep (7–9 hours) and stress management for adherence and recovery. Monitor hydration and electrolytes, especially if experiencing gastrointestinal side effects."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to air dry completely. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[13]. Do not aspirate for subcutaneous injections; inject slowly and steadily. Hold for 5–10 seconds before withdrawing the needle to ensure complete delivery. Rotate sites systematically (abdomen, thighs, upper arms) each week to avoid lipohypertrophy[14]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            cagri_data = p
            break
    else:
        print("Cagrilintide 10mg not found in JSON")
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
            cagri_data['description'],
            cagri_data['bac_water_amount'],
            cagri_data['concentration'],
            cagri_data['typical_dose_range'],
            cagri_data['syringe_units_note'],
            cagri_data['storage_quick_note'],
            cagri_data['dosing_phases'],
            cagri_data['concentration_math'],
            cagri_data['reconstitution_steps'],
            cagri_data['supplies'],
            cagri_data['protocol_goal'],
            cagri_data['protocol_schedule'],
            cagri_data['protocol_dose_range'],
            cagri_data['protocol_start_dose'],
            cagri_data['protocol_target_dose'],
            cagri_data['storage_lyophilized'],
            cagri_data['storage_reconstituted'],
            cagri_data['important_notes'],
            cagri_data['mechanism'],
            cagri_data['benefits'],
            cagri_data['side_effects'],
            cagri_data['lifestyle_factors'],
            cagri_data['injection_technique'],
            cagri_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_cagrilintide_10mg()
