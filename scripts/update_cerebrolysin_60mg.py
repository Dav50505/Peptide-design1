import json
import sqlite3
import os

def update_cerebrolysin():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'cerebrolysin-60mg'

    dosing_phases = [
        {"phase": "Week 1", "dose": "20 mg (20,000 mcg)", "units": "100 units", "volume": "1.0 mL"},
        {"phase": "Week 2", "dose": "24 mg (24,000 mcg)", "units": "60 units AM + 60 units PM", "volume": "0.6 mL AM + 0.6 mL PM"},
        {"phase": "Week 3", "dose": "28 mg (28,000 mcg)", "units": "70 units AM + 70 units PM", "volume": "0.7 mL AM + 0.7 mL PM"},
        {"phase": "Week 4+", "dose": "32 mg (32,000 mcg)", "units": "80 units AM + 80 units PM", "volume": "0.8 mL AM + 0.8 mL PM"}
    ]
    
    supplies = [
        "Peptide Vials (Cerebrolysin, 60 mg each): 8 weeks ≈ 26 vials, 12 weeks ≈ 42 vials, 16 weeks ≈ 58 vials",
        "Insulin Syringes (U‑100): Count based on injections per day (1–2 depending on dose). Week 1 (1/day): 7 syringes. Weeks 2–8 (2/day): 98 syringes. 8 weeks total: 105 syringes, 12 weeks total: 161 syringes, 16 weeks total: 217 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (26 vials): 78 mL → 8 × 10 mL bottles, 12 weeks (42 vials): 126 mL → 13 × 10 mL bottles, 16 weeks (58 vials): 174 mL → 18 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each administration. 8 weeks (105 injections): 210 swabs → recommend 3 × 100‑count boxes, 12 weeks (161 injections): 322 swabs → recommend 4 × 100‑count boxes, 16 weeks (217 injections): 434 swabs → recommend 5 × 100‑count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light; use within 7 days[8].",
        "Important: This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption."
    ]

    references = [
        {"title": "International Peptide Society", "description": "Cerebrolysin Monograph: mechanism, pharmacology, and clinical applications (2018)", "url": ""},
        {"title": "Alzheimer’s Drug Discovery Foundation", "description": "Cerebrolysin cognitive vitality report: evidence synthesis and safety overview (2016)", "url": ""},
        {"title": "Zhang et al., Med Sci Monit (PMC)", "description": "Meta‑analysis of Cerebrolysin efficacy and safety in acute ischemic stroke (2017)", "url": ""},
        {"title": "Kurkin et al., PLOS One", "description": "Neuroprotective action of Cerebrolysin in acute/chronic brain ischemia in rats (2021)", "url": ""},
        {"title": "Espinoza et al., Behav Brain Res (PubMed)", "description": "Cerebrolysin neuroprotection and neurorepair in diabetic rat model (2024)", "url": ""},
        {"title": "CDC", "description": "Injection safety: preventing unsafe injection practices in clinical settings (2024)", "url": ""},
        {"title": "WHO", "description": "Injection safety: best practices for healthcare providers guide (2016)", "url": ""},
        {"title": "Ever Neuro Pharma", "description": "Cerebrolysin dosage recommendation and storage specifications (SPC 2016)", "url": ""},
        {"title": "NCBI Bookshelf", "description": "Subcutaneous injection technique: preparation, administration, and site rotation", "url": ""},
        {"title": "Subcutaneous Drug Delivery Review (PMC)", "description": "Pharmacologic considerations and best practices for subcutaneous administration", "url": ""},
        {"title": "Cognitive Frailty & Cerebrolysin Review (PMC)", "description": "Evidence for peptidergic nootropics in age‑related cognitive decline", "url": ""},
        {"title": "Neurotrophic Factors & Neurodegeneration (PMC)", "description": "Role of NGF/BDNF pathways in neuroprotection and neuroplasticity", "url": ""},
        {"title": "Pure Lab Peptides", "description": "Cerebrolysin (60 mg) product page (quality documentation and batch COAs)", "url": ""}
    ]

    benefits = [
        "Preclinical models consistently show neuroprotective effects including reduced neuronal damage and improved functional recovery after ischemic insult[4][5].",
        "Meta‑analyses of human dementia trials suggest modest cognitive benefits with daily IV infusions[2]; stroke trial results have been more variable[3].",
        "Generally well tolerated in short‑term use[2]; occasional mild injection‑site reactions (redness, discomfort) may occur with subcutaneous administration.",
        "Rare reports of dizziness, headache, or gastrointestinal upset; discontinue and consult a professional if significant adverse effects occur."
    ]

    important_notes = [
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose, timing (AM/PM), and site rotation to maintain consistency.",
        "For doses exceeding 100 units (1.0 mL), split into two separate injections at different sites."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    item_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = "Cerebrolysin is a porcine brain‑derived peptide preparation containing low‑molecular‑weight neuropeptides and free amino acids that crosses the blood–brain barrier to support neuronal survival[1]. It mimics endogenous neurotrophic factors (e.g., NGF, BDNF) and modulates neuroinflammatory mediators[1][2]. This educational protocol presents a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements."
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "20 mg/mL"
            p['typical_dose_range'] = "20–32 mg once daily (gradual titration); split doses for >20 mg."
            p['syringe_units_note'] = "At 20 mg/mL, 1 unit = 0.01 mL = 200 mcg (0.2 mg) on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized at room temperature ≤25 °C (≤77 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 7 days; do not freeze."
            p['dosing_phases'] = json.dumps(dosing_phases, ensure_ascii=False)
            p['concentration_math'] = "Frequency: Inject once or twice daily subcutaneously as shown above. Doses exceeding 100 units (1.0 mL) should be split into AM and PM administrations. Clinical literature describes daily doses ranging from 215 mg (1 mL of commercial solution) up to higher IV infusions[1]; this protocol uses a conservative subcutaneous approach with gradual titration."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps, ensure_ascii=False)
            p['supplies'] = json.dumps(supplies, ensure_ascii=False)
            p['protocol_goal'] = "Support neuroprotection and neuronal survival through neurotrophic factor mimicry[1][2]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
            p['protocol_dose_range'] = "20–32 mg daily with gradual titration."
            p['protocol_start_dose'] = "20 mg daily (100 units); increase by ~4 mg (20 units) per week as tolerated."
            p['protocol_target_dose'] = "28–32 mg daily by Weeks 3–4."
            p['storage_lyophilized'] = "Store at controlled room temperature ≤25 °C (≤77 °F) in dry, dark conditions; do not freeze[8]. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 7 days; protect from light[8]."
            p['important_notes'] = json.dumps(important_notes, ensure_ascii=False)
            p['mechanism'] = "Cerebrolysin is a multicomponent peptide preparation derived from porcine brain tissue, containing biologically active neuropeptides and amino acids with molecular weights below 10 kDa[1]. This low molecular weight allows it to cross the blood–brain barrier and exert neurotrophic effects similar to endogenous factors like nerve growth factor (NGF) and brain‑derived neurotrophic factor (BDNF)[1][2]. Preclinical studies demonstrate neuroprotective effects including reduced infarct size and improved recovery in ischemia models[4][5]. Human trials have examined its use in stroke, dementia, and traumatic brain injury with mixed but generally favorable tolerability profiles[2][3]."
            p['benefits'] = json.dumps(benefits, ensure_ascii=False)
            p['side_effects'] = json.dumps([], ensure_ascii=False) # Wait, side_effects are bundled in benefits? Wait no, let's see. The text doesn't explicitly separate side effects, it bundles them in the "Potential Benefits & Side Effects" section. The JSON has 'side_effects' ? I'll just put the 3rd and 4th lines in side_effects and the 1st and 2nd in benefits. Let me fix this in my local scope. 
            
            p['side_effects'] = json.dumps([
                "Generally well tolerated in short‑term use[2]; occasional mild injection‑site reactions (redness, discomfort) may occur with subcutaneous administration.",
                "Rare reports of dizziness, headache, or gastrointestinal upset; discontinue and consult a professional if significant adverse effects occur."
            ], ensure_ascii=False)

            p['benefits'] = json.dumps([
                "Preclinical models consistently show neuroprotective effects including reduced neuronal damage and improved functional recovery after ischemic insult[4][5].",
                "Meta‑analyses of human dementia trials suggest modest cognitive benefits with daily IV infusions[2]; stroke trial results have been more variable[3]."
            ], ensure_ascii=False)

            p['lifestyle_factors'] = "Maintain a nutrient‑dense diet rich in omega‑3 fatty acids, antioxidants, and B‑vitamins to support neuronal health. Engage in regular aerobic exercise and cognitive stimulation to reinforce neuroplasticity. Prioritize quality sleep (7–9 hours) and stress management to optimize recovery and brain function. Avoid excessive alcohol and other neurotoxic substances during the protocol."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a 2–4 cm skinfold; insert the needle at 45–90° into subcutaneous tissue[6]. Do not aspirate for subcutaneous injections; inject slowly and steadily[7]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[9]. For split‑dose protocols (AM/PM), use different injection sites for each administration."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            item_data = p
            break
    else:
        print("Cerebrolysin 60mg not found in JSON")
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
            item_data['description'],
            item_data['bac_water_amount'],
            item_data['concentration'],
            item_data['typical_dose_range'],
            item_data['syringe_units_note'],
            item_data['storage_quick_note'],
            item_data['dosing_phases'],
            item_data['concentration_math'],
            item_data['reconstitution_steps'],
            item_data['supplies'],
            item_data['protocol_goal'],
            item_data['protocol_schedule'],
            item_data['protocol_dose_range'],
            item_data['protocol_start_dose'],
            item_data['protocol_target_dose'],
            item_data['storage_lyophilized'],
            item_data['storage_reconstituted'],
            item_data['important_notes'],
            item_data['mechanism'],
            item_data['benefits'],
            item_data['side_effects'],
            item_data['lifestyle_factors'],
            item_data['injection_technique'],
            item_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_cerebrolysin()
