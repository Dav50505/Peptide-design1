import json
import sqlite3
import os

def update_bpc_157_10mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'bpc-157-10mg'

    # New data from user
    new_description = "BPC-157 (Body Protection Compound-157) is a synthetic 15-amino-acid peptide derived from a gastric protein sequence studied for tissue-healing and cytoprotective properties[1][2]. Preclinical models demonstrate accelerated wound repair and anti-inflammatory activity[3], though human clinical data remain limited to early-phase safety trials and small case reports[4][5]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "200 mcg (0.2 mg)", "volume": "6 units (0.06 mL)"},
        {"phase": "Weeks 3–4", "dose": "400 mcg (0.4 mg)", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 5–8+", "dose": "600 mcg (0.6 mg)", "volume": "18 units (0.18 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (BPC-157, 10 mg each): 8 weeks ≈ 3 vials (25.2 mg used), 12 weeks ≈ 5 vials (42 mg used), 16 weeks ≈ 6 vials (58.8 mg used).",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day). 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes.",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle, 12 weeks (5 vials): 15 mL → 2 × 10 mL bottles, 16 weeks (6 vials): 18 mL → 2 × 10 mL bottles.",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day). 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes, 16 weeks: 224 swabs → recommend 3 × 100-count boxes.",
        "Sharps Container: For safe disposal of used syringes per WHO guidelines."
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Journal of Pharmacological Sciences", "description": "Klicek R et al. BPC-157 promotes colocutaneous fistula healing via NO-system modulation (rat model)", "url": "https://www.jstage.jst.go.jp/article/jphs/108/1/108_FP0072161/_article"},
        {"title": "Pharmaceuticals (MDPI)", "description": "Józwiak M et al. Multifunctionality and possible medical application of BPC-157: literature and patent review (2025)", "url": "https://www.mdpi.com/1424-8247/18/2/185"},
        {"title": "Current Pharmaceutical Design (PMC)", "description": "Sikiric P et al. BPC-157 stable gastric pentadecapeptide: novel therapy for wound healing and tissue repair", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5333585/"},
        {"title": "Life Sciences", "description": "Seiwerth S et al. BPC-157 and standard angiogenic growth factors: gastrointestinal tract healing and beyond", "url": "https://pubmed.ncbi.nlm.nih.gov/29990514/"},
        {"title": "HSS Journal (PubMed)", "description": "Vasireddi N et al. Emerging use of BPC-157 in orthopaedic sports medicine: systematic review (2025)", "url": "https://pubmed.ncbi.nlm.nih.gov/40756949/"},
        {"title": "Journal of Orthopaedic Research", "description": "Chang CH et al. BPC-157 promotes tendon-to-bone healing in a rat rotator cuff model", "url": "https://pubmed.ncbi.nlm.nih.gov/32710582/"},
        {"title": "WHO (NCBI Bookshelf)", "description": "Guideline on safety-engineered syringes for IM, ID, and SC injections in health care settings (2016)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK350616/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to give a subcutaneous injection (patient education resource)", "url": "https://hopkinsarthritis.org/patient-corner/disease-management/how-to-give-a-subcutaneous-injection/"},
        {"title": "ClinicalTrials.gov", "description": "NCT02637284: PCO-02 Phase I safety and pharmacokinetics trial of oral BPC-157", "url": "https://clinicaltrials.gov/ct2/show/NCT02637284"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site; no aspiration)", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "Subcutaneous Drug Injection Review (PMC)", "description": "Pharmacologic considerations of the subcutaneous route", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822791/"},
        {"title": "World Journal of Gastroenterology (PMC)", "description": "Sikiric P et al. Pentadecapeptide BPC-157: from GI tract to whole body healing", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6163624/"},
        {"title": "Pure Lab Peptides", "description": "BPC-157 (10 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]

    benefits = [
        "Supports tissue repair in gut, tendon, muscle, and skin injury models (animal data)",
        "Demonstrates anti-inflammatory and cytoprotective properties in preclinical settings",
        "Phase I safety studies report good tolerability with no serious adverse events at tested doses"
    ]

    side_effects = [
        "Occasional mild injection-site reactions (redness, itch) may occur with subcutaneous administration",
        "Long-term human safety and efficacy remain under investigation"
    ]

    important_notes = [
        "Use new sterile insulin syringes for each injection; dispose in a sharps container[7].",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[8].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "BPC-157 human data are preliminary; clinical decisions should involve qualified healthcare providers.",
        "Important: This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = new_description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "3.33 mg/mL"
            p['administration_route'] = "Subcutaneous, once daily."
            p['typical_dose_range'] = "200–600 mcg once daily (gradual titration)"
            p['syringe_units_note'] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "10 mg ÷ 3.0 mL = 3.33 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support tissue-healing and recovery processes based on preclinical evidence[1][3]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
            p['protocol_dose_range'] = "200–600 mcg daily with gradual titration."
            p['protocol_start_dose'] = "200 mcg daily; increase by ~200 mcg every 2 weeks as tolerated."
            p['protocol_target_dose'] = "400–600 mcg daily by Weeks 5–8+."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); prepare aliquots if needed and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "BPC-157 is a synthetic peptide corresponding to a partial sequence of human gastric juice protein[2]. Preclinical studies suggest it modulates nitric oxide pathways and growth-factor expression to promote angiogenesis and collagen deposition in damaged tissues[1][3]. Animal models report accelerated healing of gut, tendon, ligament, and muscle injuries[6]. A Phase I oral safety trial has been completed[9], and a small human case series reported improvements following intra-articular administration[5]; however, large-scale controlled human efficacy data are not yet available."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Support recovery with adequate protein intake and micronutrient-rich foods. Balance activity and rest to allow tissue adaptation without overuse. Prioritize sleep and stress management to enhance natural healing processes. Consult qualified healthcare providers for injury-specific rehabilitation guidance."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[10]. Do not aspirate for subcutaneous injections; inject slowly and steadily[10]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[8]. Discard used syringes immediately in a sharps container per WHO guidelines[7]."
            p['references'] = json.dumps(references)
            
            # Use the updated p for DB update
            bpc_data = p
            break
    else:
        print("BPC-157 10mg not found in JSON")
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
            "references" = ?,
            administration_route = ?
        WHERE slug = ?
        """
        
        cur.execute(update_query, (
            bpc_data['description'],
            bpc_data['bac_water_amount'],
            bpc_data['concentration'],
            bpc_data['typical_dose_range'],
            bpc_data['syringe_units_note'],
            bpc_data['storage_quick_note'],
            bpc_data['dosing_phases'],
            bpc_data['concentration_math'],
            bpc_data['reconstitution_steps'],
            bpc_data['supplies'],
            bpc_data['protocol_goal'],
            bpc_data['protocol_schedule'],
            bpc_data['protocol_dose_range'],
            bpc_data['protocol_start_dose'],
            bpc_data['protocol_target_dose'],
            bpc_data['storage_lyophilized'],
            bpc_data['storage_reconstituted'],
            bpc_data['important_notes'],
            bpc_data['mechanism'],
            bpc_data['benefits'],
            bpc_data['side_effects'],
            bpc_data['lifestyle_factors'],
            bpc_data['injection_technique'],
            bpc_data['references'],
            bpc_data['administration_route'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_bpc_157_10mg()
