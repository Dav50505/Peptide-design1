import json
import sqlite3
import os

def update_cartalax_20mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'cartalax-20mg'

    # New data from user
    description = "Cartalax is a synthetic tripeptide bioregulator (Ala‑Glu‑Asp; sequence “AED”) developed by Prof. Vladimir Khavinson at the St. Petersburg Institute of Bioregulation and Gerontology[1]. Preclinical studies indicate it may modulate fibroblast proliferation markers (Ki‑67), reduce pro‑apoptotic signaling (p53, caspase‑3), and support extracellular matrix homeostasis[2][3]. Note: Published human posology for subcutaneous Cartalax is limited; this framework extrapolates from available preclinical and observational data for educational purposes only."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "2,000 mcg (2.0 mg)", "volume": "30 units (0.30 mL)"},
        {"phase": "Weeks 3–4", "dose": "3,000 mcg (3.0 mg)", "volume": "45 units (0.45 mL)"},
        {"phase": "Weeks 5–8", "dose": "4,000 mcg (4.0 mg)", "volume": "60 units (0.60 mL)"},
        {"phase": "Weeks 9–12", "dose": "5,000 mcg (5.0 mg)", "volume": "75 units (0.75 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (Cartalax, 20 mg each): 8 weeks ≈ 10 vials; 12 weeks ≈ 15 vials; 16 weeks ≈ 20 vials",
        "Insulin Syringes (U‑100): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (10 vials): 30 mL → 3 × 10 mL bottles; 12 weeks (15 vials): 45 mL → 5 × 10 mL bottles; 16 weeks (20 vials): 60 mL → 6 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day); 8 weeks: 112 swabs → recommend 2 × 100‑count boxes; 12 weeks: 168 swabs → recommend 2 × 100‑count boxes; 16 weeks: 224 swabs → recommend 3 × 100‑count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Insert needle through the stopper; let the diluent run slowly down the vial wall to avoid foaming.",
        "Gently swirl or roll until fully dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Neuroendocrinology Letters (2002) — Khavinson VK. Peptides and Ageing. Overview of bioregulatory peptide development and geroprotective mechanisms.", "url": ""},
        {"title": "Bulletin of Experimental Biology and Medicine (2016) — Lin’kova NS et al. Peptide Regulation of Skin Fibroblast Functions during Their Aging In Vitro. AED peptide effects on Ki‑67, CD98hc, caspase‑3, and MMP‑9.", "url": ""},
        {"title": "Bulletin of Experimental Biology and Medicine (2014) — Khavinson VK et al. Peptides regulate the expression of signaling molecules in kidney cell cultures during in vitro aging (p53, p16, SIRT‑6).", "url": ""},
        {"title": "Molecular Biology Reports (2020) — Ashapkin V, Khavinson V et al. Gene expression in human mesenchymal stem cell aging cultures: modulation by short peptides.", "url": ""},
        {"title": "International Journal of Molecular Sciences (2023) — Linkova N, Khavinson V et al. Peptide Regulation of Chondrogenic Stem Cell Differentiation.", "url": ""},
        {"title": "Advances in Gerontology (2020) — Khavinson VK, Linkova NS et al. Short peptides: regulation of skin function during aging (collagen, SIRT‑1/‑6, MMP regulation).", "url": ""},
        {"title": "PubChem — Compound summary for Cartalax (AED peptide; CID 87815447): molecular formula C₁₂H₁₉N₃O₈, MW 333.29.", "url": ""},
        {"title": "CDC — Vaccine administration: subcutaneous route (angle/site; no aspiration).", "url": ""},
        {"title": "Advances in Therapy (PubMed) — Subcutaneous injection factors and tolerability; practical volume considerations.", "url": ""},
        {"title": "StatPearls (NCBI Bookshelf) — Medication routes of administration; cautions for large single‑site SC volumes.", "url": ""},
        {"title": "Bachem — Handling and Storage Guidelines for Peptides (lyophilized and reconstituted stability).", "url": ""},
        {"title": "NCBI Bookshelf — Best practices for injection (asepsis, preparation, and administration).", "url": ""},
        {"title": "Pure Lab Peptides — Cartalax (20 mg) product page (quality and batch documentation).", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "May support fibroblast proliferation and reduce markers of cellular senescence in aged cell cultures[2][3].",
        "Preclinical data suggest modulation of extracellular matrix homeostasis via MMP‑9 inhibition and collagen‑related gene expression[6].",
        "General tolerability: Khavinson bioregulator peptides have been described as well tolerated in observational settings; occasional mild injection‑site reactions (redness, itch) may occur with subcutaneous administration[1]."
    ]

    side_effects = [
        "General tolerability: Khavinson bioregulator peptides have been described as well tolerated in observational settings.",
        "Injection-site reactions: Occasional mild redness, itch, or irritation may occur with subcutaneous administration[1].",
        "Limitations: No large‑scale human RCTs; most data derive from in vitro or rodent models."
    ]

    important_notes = [
        "Use new sterile insulin syringes; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "Evidence caveat: Published human clinical trial data for subcutaneous Cartalax is limited; this protocol extrapolates from preclinical studies and standard peptide handling practices."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the product
    cartalax_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~6.67 mg/mL"
            p['typical_dose_range'] = "2,000–5,000 mcg once daily"
            p['syringe_units_note'] = "At 6.67 mg/mL, 1 unit = 0.01 mL ≈ 66.7 mcg on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: refrigerate or freeze; reconstituted: refrigerate; avoid repeated freeze–thaw."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "20 mg ÷ 3.0 mL = ~6.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support connective-tissue homeostasis and fibroblast function based on preclinical bioregulator research[2][3]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
            p['protocol_dose_range'] = "2,000–5,000 mcg daily with gradual titration."
            p['protocol_start_dose'] = "2,000 mcg daily; increase by ~1,000 mcg every 2 weeks as tolerated."
            p['protocol_target_dose'] = "4,000–5,000 mcg daily by Weeks 5–12."
            p['storage_lyophilized'] = "Store at 2–8 °C (35.6–46.4 °F) or freeze at −20 °C (−4 °F) for long-term stability; protect from light and moisture[11]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles. Allow vials to reach room temperature before opening."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "Cartalax (Ala‑Glu‑Asp) is classified among the Khavinson bioregulatory peptides—ultrashort peptides that may interact with DNA and modulate gene expression at nanomolar concentrations[1][4]. The peptide sequence corresponds to a motif found in the alpha‑1 chain of type XI collagen, a structural protein important for cartilage integrity[5]. In preclinical fibroblast and chondrocyte culture models, Cartalax has been reported to upregulate Ki‑67 (a proliferation marker), increase SIRT‑1/SIRT‑6 expression, reduce p53 and caspase‑3 activity (pro‑apoptotic signals), and inhibit MMP‑9 synthesis (an enzyme linked to extracellular matrix degradation)[2][3][6]."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Support joint and connective-tissue health with adequate protein, vitamin C, and collagen precursors.\nCombine low-impact exercise and mobility work to reinforce musculoskeletal adaptations.\nPrioritize sleep and stress management to support tissue repair and recovery."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry.\nPinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[8].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[8].\nRotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[12]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            cartalax_data = p
            break
    else:
        print("cartalax-20mg not found in JSON")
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
            cartalax_data['description'],
            cartalax_data['bac_water_amount'],
            cartalax_data['concentration'],
            cartalax_data['typical_dose_range'],
            cartalax_data['syringe_units_note'],
            cartalax_data['storage_quick_note'],
            cartalax_data['dosing_phases'],
            cartalax_data['concentration_math'],
            cartalax_data['reconstitution_steps'],
            cartalax_data['supplies'],
            cartalax_data['protocol_goal'],
            cartalax_data['protocol_schedule'],
            cartalax_data['protocol_dose_range'],
            cartalax_data['protocol_start_dose'],
            cartalax_data['protocol_target_dose'],
            cartalax_data['storage_lyophilized'],
            cartalax_data['storage_reconstituted'],
            cartalax_data['important_notes'],
            cartalax_data['mechanism'],
            cartalax_data['benefits'],
            cartalax_data['side_effects'],
            cartalax_data['lifestyle_factors'],
            cartalax_data['injection_technique'],
            cartalax_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_cartalax_20mg()
