import json
import sqlite3
import os

def update_bpc_157_5mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'bpc-157-5mg'

    # New data from user
    new_description = "BPC-157 (Body Protection Compound-157) is a synthetic 15-amino-acid peptide derived from a gastric protein sequence studied for tissue-healing and cytoprotective properties[1][2]. Preclinical models demonstrate accelerated wound repair and anti-inflammatory activity[3], though human clinical data remain limited to early-phase safety trials and small case reports[4][5]. This educational protocol presents a once-daily subcutaneous approach using a practical dilution for clear insulin-syringe measurements."
    
    dosing_phases = [
        {"phase": "Weeks 1–2", "dose": "200 mcg (0.2 mg)", "volume": "12 units (0.12 mL)"},
        {"phase": "Weeks 3–4", "dose": "400 mcg (0.4 mg)", "volume": "24 units (0.24 mL)"},
        {"phase": "Weeks 5–8+", "dose": "600 mcg (0.6 mg)", "volume": "36 units (0.36 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (BPC-157, 5 mg each): 8 weeks ≈ 6 vials (25.2 mg used), 12 weeks ≈ 9 vials (42 mg used), 16 weeks ≈ 12 vials (58.8 mg used).",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day). 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes.",
        "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (6 vials): 18 mL → 2 × 10 mL bottles, 12 weeks (9 vials): 27 mL → 3 × 10 mL bottles, 16 weeks (12 vials): 36 mL → 4 × 10 mL bottles.",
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
        {"title": "Pure Lab Peptides", "description": "BPC-157 (5 mg) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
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
        "Rotate injection sites (abdomen, thighs, upper arms) to minimize local tissue irritation[8].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency.",
        "BPC-157 human data are preliminary; clinical decisions should involve qualified healthcare providers."
    ]

    protocol_markdown = """# BPC-157 (5 mg Vial) Dosage Protocol

BPC-157 5mg vial - Body Protection Compound-157 dosage protocol

## Quickstart Highlights
BPC-157 is a synthetic 15-amino-acid peptide derived from human gastric juice, studied for its potent tissue-repair and anti-inflammatory properties. It is widely researched for its ability to accelerate the healing of tendons, ligaments, muscles, and the gastrointestinal tract.

* **Reconstitute**: Add 3.0 mL bacteriostatic water → ~1.67 mg/mL concentration.
* **Standard dose**: 200–600 mcg once daily.
* **Easy measuring**: At ~1.67 mg/mL, 12 units (0.12 mL) = 200 mcg. 24 units (0.24 mL) = 400 mcg. 36 units (0.36 mL) = 600 mcg.
* **Focus**: Tissue repair, wound healing, and anti-inflammatory support.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily titration (research use only)*

### Gradual Titration Approach (3.0 mL = ~1.67 mg/mL)
| Phase | Daily Dose | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Weeks 1–2 | 200 mcg (0.2 mg) | 12 units (0.12 mL) |
| Weeks 3–4 | 400 mcg (0.4 mg) | 24 units (0.24 mL) |
| Weeks 5–8+ | 600 mcg (0.6 mg) | 36 units (0.36 mL) |

**Frequency:** Administered via subcutaneous injection once daily. The gradual titration allows for monitoring individual response and tolerance.

### Reconstitution Steps
1. Remove the vial from freezer storage (−20 °C / −4 °F) and allow to equilibrate at room temperature for 15–20 minutes.
2. Draw **3.0 mL** bacteriostatic water with a sterile syringe.
3. Inject slowly down the inside wall of the vial; avoid spraying directly onto the powder to prevent foaming.
4. Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.
5. Label the vial with the date, compound name, and concentration (~1.67 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F).

> **Important:** This guide is for educational and research purposes only and is not medical advice. Not for human consumption.

## Supplies Needed
*Based on an 8–16 week research protocol.*

* **Peptide Vials (BPC-157, 5 mg each)**: 8 weeks ≈ 6 vials, 12 weeks ≈ 9 vials, 16 weeks ≈ 12 vials.
* **Insulin Syringes (U-100, 1 mL)**: 1 syringe per day (e.g., 56–112 syringes).
* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.
* **Alcohol Swabs**: Two per day (vial stopper + injection site).
* **Sharps container** for safe disposal of used syringes per WHO guidelines[7].

## Protocol Overview
*Concise summary of the once-daily research regimen.*

* **Research Goal**: Support tissue-healing and recovery processes based on preclinical evidence[1][3].
* **Schedule**: Daily subcutaneous injection.
* **Dose Range**: 200–600 mcg once daily.
* **Reconstitution**: 3.0 mL per 5 mg vial (~1.67 mg/mL).
* **Storage**: Lyophilized frozen at −20 °C (−4 °F); reconstituted refrigerated 2–8 °C (35.6–46.4 °F).

## Storage Instructions
*Proper storage preserves peptide stability and potency.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; stable up to 24 months.
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F). Avoid repeated freeze–thaw cycles.
* Allow vials to reach room temperature before opening to reduce condensation uptake.

## Important Notes
*Practical considerations for research protocols.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container[7].
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[8].
* Inject slowly and steadily; wait a few seconds before withdrawing the needle.
* Document daily dose and site rotation to maintain consistency.

## How This Works
BPC-157 is a synthetic peptide corresponding to a partial sequence of human gastric juice protein[2]. Preclinical studies suggest it modulates nitric oxide pathways and growth-factor expression (VEGF, EGF) to promote angiogenesis and collagen deposition in damaged tissues[1][3]. Animal models report accelerated healing of gut, tendon, ligament, and muscle injuries[6]. While human clinical data are limited, it is extensively studied for its cytoprotective and regenerative properties.

## Potential Benefits & Side Effects
*Observations from preclinical research and safety trials.*

* **Tissue Repair**: Supports healing in gut, tendon, muscle, and skin injury models[1][6].
* **Anti-inflammatory**: Demonstrates cytoprotective properties in various preclinical settings[3].
* **Safety Profile**: Phase I safety studies report good tolerability with no serious adverse events at tested doses[9].
* **Side Effects**: Occasional mild injection-site redness or itchiness.

## Lifestyle Factors
*Complementary strategies to support recovery.*

* Support recovery with adequate protein intake and micronutrient-rich foods.
* Balance activity and rest to allow tissue adaptation without overuse.
* Prioritize sleep and stress management to enhance natural healing processes.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources.*

1. Clean the vial stopper and skin with alcohol swabs; allow to dry completely.
2. Pinch a skinfold at the chosen site (abdomen, thigh, or upper arm); insert the needle at 45–90° angle into subcutaneous tissue[10].
3. Inject slowly and steadily; do not aspirate for subcutaneous injections[10].
4. Withdraw the needle and discard immediately in a sharps container per WHO guidelines[7].
5. Rotate sites systematically to prevent localized tissue irritation[8].

**Important Note**
This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. BPC-157 is for research use only and is not approved for human consumption.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    bpc_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = new_description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "1.67 mg/mL"
            p['typical_dose_range'] = "200–600 mcg once daily"
            p['syringe_units_note'] = "At 1.67 mg/mL, 1 unit = 0.01 mL ≈ 16.7 mcg on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "5 mg ÷ 3.0 mL = 1.67 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support tissue-healing and recovery processes based on preclinical evidence[1][3]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
            p['protocol_dose_range'] = "200–600 mcg daily with gradual titration."
            p['protocol_start_dose'] = "200 mcg daily"
            p['protocol_target_dose'] = "400–600 mcg daily by Weeks 5–8+."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; minimize moisture exposure."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); prepare aliquots if needed and avoid freeze–thaw. Allow vials to reach room temperature before opening to reduce condensation uptake."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "BPC-157 is a synthetic peptide corresponding to a partial sequence of human gastric juice protein[2]. Preclinical studies suggest it modulates nitric oxide pathways and growth-factor expression to promote angiogenesis and collagen deposition in damaged tissues[1][3]. Animal models report accelerated healing of gut, tendon, ligament, and muscle injuries[6]. A Phase I oral safety trial has been completed[9], and a small human case series reported improvements following intra-articular administration[5]; however, large-scale controlled human efficacy data are not yet available."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Support recovery with adequate protein intake and micronutrient-rich foods. Balance activity and rest to allow tissue adaptation without overuse. Prioritize sleep and stress management to enhance natural healing processes. Consult qualified healthcare providers for injury-specific rehabilitation guidance."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry. Pinch a skinfold; insert the needle at 45–90° into subcutaneous tissue[10]. Do not aspirate for subcutaneous injections; inject slowly and steadily[10]. Rotate sites systematically (abdomen, thighs, upper arms) to avoid lipohypertrophy[8]. Discard used syringes immediately in a sharps container per WHO guidelines[7]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_markdown
            
            # Use the updated p for DB update
            bpc_data = p
            break
    else:
        print("BPC-157 5mg not found in JSON")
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
            protocol = ?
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
            bpc_data['protocol'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_bpc_157_5mg()
