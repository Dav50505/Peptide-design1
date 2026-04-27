import json
import sqlite3
import os

def update_ara290_16mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'ara-290-16mg'

    # Data to update
    description = "Ara-290 (cibinetide) is a non-erythropoietic peptide derived from the erythropoietin molecule. It selectively activates the innate repair receptor (IRR) to promote tissue protection and repair without stimulating red blood cell production. This educational protocol outlines a daily subcutaneous approach for research into its neuroprotective and anti-inflammatory properties."
    
    dosing_phases = [
        {"phase": "Initial (Tolerance)", "dose": "2 mg", "units": "25 units (0.25 mL)"},
        {"phase": "Standard Research", "dose": "4 mg", "units": "50 units (0.50 mL)"}
    ]
    
    supplies = [
        "Ara-290 vial(s) (16 mg vial lyophilized) — plan based on protocol duration",
        "Bacteriostatic water — 2.0 mL per vial for reconstitution",
        "Insulin syringes (U-100, 0.5 mL or 1 mL) — one per administration",
        "Alcohol swabs — one for vial stopper + one for injection site per dose",
        "Sharps container — for safe disposal of used syringes"
    ]

    reconstitution_steps = [
        "Remove the vial from freezer storage (−20°C / −4°F) and allow to equilibrate at room temperature for 15–20 minutes.",
        "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the inside wall of the vial — avoid spraying directly onto the powder to prevent foaming.",
        "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
        "Label the vial with the date, compound name, and concentration (8.0 mg/mL). Refrigerate at 2–8°C and use within 25–30 days."
    ]

    references = [
        {"title": "Molecular Medicine (2014)", "description": "Cibinetide for small-fiber neuropathy in sarcoidosis", "url": "https://pubmed.ncbi.nlm.nih.gov/25222914/"},
        {"title": "Journal of Neuroinflammation", "description": "ARA-290, a peptide derived from erythropoietin, as a potential therapy for neuropathic pain", "url": "https://pubmed.ncbi.nlm.nih.gov/24552427/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for subcutaneous injection (asepsis, preparation, administration)", "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/"}
    ]

    benefits = [
        "Neuroprotective and tissue-repair properties observed in clinical studies.",
        "Does not stimulate erythropoiesis (red blood cell production).",
        "Anti-inflammatory effects observed through innate repair receptor activation.",
        "Studied for small-fiber neuropathy, sarcoidosis, and neuropathic pain."
    ]

    side_effects = [
        "Generally well tolerated in clinical trials.",
        "Mild injection-site reactions (redness, itching).",
        "Headache reported occasionally.",
        "Currently under clinical investigation."
    ]

    important_notes = [
        "Use a new sterile insulin syringe for each administration. Dispose of used syringes in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to minimize local tissue irritation.",
        "Inject slowly and steadily. A mild stinging or burning sensation may occur briefly.",
        "Document each dose including the amount, injection site, time, and any observations.",
        "Allow refrigerated vials to warm slightly (1–2 minutes) before drawing to reduce injection discomfort."
    ]

    # Construct the protocol field
    protocol_markdown = """# ARA-290 (16 mg Vial) Dosage Protocol

ARA-290 16mg vial - ARA-290 dosage protocol

## Quickstart Highlights
ARA-290 (cibinetide) is a non-erythropoietic peptide derived from the erythropoietin molecule. It selectively activates the innate repair receptor (IRR) to promote tissue protection and repair without stimulating red blood cell production. It has been studied for neuroprotective effects, particularly in small-fiber neuropathy and sarcoidosis.

* **Reconstitute**: Add 2.0 mL bacteriostatic water → 8.0 mg/mL concentration.
* **Research dosing range**: 2–4 mg once daily.
* **Easy measuring**: At 8.0 mg/mL, 25 units (0.25 mL) = 2 mg. 50 units (0.50 mL) = 4 mg.
* **Focus**: Neuroprotection, anti-inflammatory effects, and tissue repair.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing (research use only)*

### Standard Approach (2.0 mL = 8.0 mg/mL)
| Phase | Daily Dose | UNITS (PER INJECTION) (ML) |
| :--- | :--- | :--- |
| Initial (Tolerance) | 2 mg | 25 units (0.25 mL) |
| Standard Research | 4 mg | 50 units (0.50 mL) |

**Frequency:** Administered via subcutaneous injection once daily. The 16 mg vial provides a convenient format for research protocols requiring higher dosages.

### Reconstitution Steps
1. Remove the vial from freezer storage (−20 °C / −4 °F) and allow to equilibrate at room temperature for 15–20 minutes.
2. Draw **2.0 mL** bacteriostatic water with a sterile syringe.
3. Inject slowly down the inside wall of the vial; avoid spraying directly onto the powder to prevent foaming.
4. Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.
5. Label the vial with the date, compound name, and concentration (8.0 mg/mL). Refrigerate at 2–8 °C (35.6–46.4 °F) and use within 25–30 days.

> **Important:** This guide is for educational and research purposes only and is not medical advice. Not for human consumption.

## Supplies Needed
*Plan based on research duration.*

* **Peptide Vials (ARA-290, 16 mg each)**: Plan based on research protocol duration.
* **Insulin Syringes (U-100, 1 mL)**: 1 syringe per administration.
* **Bacteriostatic Water (10 mL bottles)**: Use 2.0 mL per vial for reconstitution.
* **Alcohol Swabs**: One for the vial stopper + one for the injection site each administration.
* **Sharps container** for safe disposal of used syringes.

## Protocol Overview
*Concise summary of the once-daily research regimen.*

* **Research Goal**: Activate innate repair receptors for neuroprotection and anti-inflammatory effects.
* **Schedule**: Once daily subcutaneous injection.
* **Dose Range**: 2–4 mg daily.
* **Reconstitution**: 2.0 mL per 16 mg vial (8.0 mg/mL) for manageable injection volumes.
* **Storage**: Lyophilized frozen at −20 °C (−4 °F); reconstituted refrigerated 2–8 °C (35.6–46.4 °F).

## Storage Instructions
*Proper storage preserves peptide stability and potency.*

* **Lyophilized**: Store at −20 °C (−4 °F) in dry, dark conditions; stable up to 24 months.
* **Reconstituted**: Refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days.
* **Freeze–Thaw**: Avoid repeated cycles; do not freeze reconstituted solution.
* Allow vials to reach room temperature before reconstitution to minimize pressure issues.

## Important Notes
*Practical considerations for research protocols.*

* Use new sterile insulin syringes for each injection; dispose in a sharps container.
* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation.
* Inject slowly and steadily; a mild stinging or burning sensation may occur briefly.
* Document each dose including the amount, injection site, time, and any observations.

## How This Works
ARA-290 (cibinetide) is a non-erythropoietic peptide derived from the erythropoietin molecule. It selectively activates the innate repair receptor (IRR), a heterocomplex of EPO-R and beta common receptor (CD131), to promote tissue protection and repair without stimulating red blood cell production. By targeting the IRR, ARA-290 may mitigate inflammatory damage and support the survival of damaged neurons and other tissues.

## Potential Benefits & Side Effects
*Observations from clinical trials and preclinical research.*

* **Neuroprotection**: Studied for its potential to reduce neuropathic pain and improve small-fiber density in conditions like sarcoidosis.
* **Anti-inflammatory**: Observed to modulate pro-inflammatory cytokine production.
* **Safety Profile**: Generally reported to be well-tolerated in clinical trials, with side effects similar to placebo.
* **Side Effects**: Occasional mild headache or injection-site reactions; no stimulation of red blood cell production (unlike EPO).

## Lifestyle Factors
*Complementary strategies for research protocols.*

* Follow standard anti-inflammatory dietary practices to support tissue health.
* Maintain regular activity as tolerated; do not push through severe pain.
* Prioritize sleep and stress management to support systemic recovery and adaptation.

## Injection Technique
*General subcutaneous guidance from clinical best-practice resources.*

1. Clean the vial stopper and injection site with alcohol swabs; allow to dry completely.
2. Pinch a skinfold at the chosen site; insert the needle at 45–90° angle into subcutaneous tissue.
3. Inject slowly and steadily; do not aspirate for subcutaneous injections.
4. Rotate sites systematically (abdomen, outer thighs, back of upper arms) to prevent lipohypertrophy.
5. Apply gentle pressure with gauze if minor bleeding occurs; do not rub the site.

**Important Note**
This content is intended for therapeutic educational purposes only and does not constitute medical advice, diagnosis, or treatment. ARA-290 is for research use only and is not approved for human consumption.
"""

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    ara_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['bac_water_amount'] = "2.0 mL"
            p['concentration'] = "8.0 mg/mL"
            p['typical_dose_range'] = "2–4 mg once daily"
            p['syringe_units_note'] = "At 8.0 mg/mL, 1 unit = 0.01 mL = 80 mcg (0.08 mg) on a U-100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F) and use within 25–30 days."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "16 mg ÷ 2.0 mL = 8.0 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Activate innate repair receptors for neuroprotection and anti-inflammatory support."
            p['protocol_schedule'] = "Daily subcutaneous injections."
            p['protocol_dose_range'] = "2–4 mg daily titration."
            p['protocol_start_dose'] = "2 mg daily."
            p['protocol_target_dose'] = "4 mg daily."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; stable up to 24 months."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 25–30 days. Do not freeze reconstituted solution."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "ARA-290 (cibinetide) is a non-erythropoietic peptide derived from the erythropoietin molecule. It selectively activates the innate repair receptor (IRR), a heterocomplex of EPO-R and beta common receptor (CD131), to promote tissue protection and repair without stimulating red blood cell production."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Follow standard anti-inflammatory dietary practices. Maintain regular activity as tolerated. Prioritize sleep and stress management."
            p['injection_technique'] = "Clean the vial stopper and injection site with alcohol swabs; allow to dry completely.\nPinch a skinfold at the chosen site; insert the needle at 45–90° angle into subcutaneous tissue.\nInject slowly and steadily; do not aspirate for subcutaneous injections.\nRotate sites systematically (abdomen, outer thighs, back of upper arms) to prevent lipohypertrophy."
            p['references'] = json.dumps(references, ensure_ascii=False)
            p['protocol'] = protocol_markdown
            
            ara_data = p
            break
    else:
        print(f"{target_slug} not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print(f"Updated {json_path}")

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
            ara_data['description'],
            ara_data['bac_water_amount'],
            ara_data['concentration'],
            ara_data['typical_dose_range'],
            ara_data['syringe_units_note'],
            ara_data['storage_quick_note'],
            ara_data['dosing_phases'],
            ara_data['concentration_math'],
            ara_data['reconstitution_steps'],
            ara_data['supplies'],
            ara_data['protocol_goal'],
            ara_data['protocol_schedule'],
            ara_data['protocol_dose_range'],
            ara_data['protocol_start_dose'],
            ara_data['protocol_target_dose'],
            ara_data['storage_lyophilized'],
            ara_data['storage_reconstituted'],
            ara_data['important_notes'],
            ara_data['mechanism'],
            ara_data['benefits'],
            ara_data['side_effects'],
            ara_data['lifestyle_factors'],
            ara_data['injection_technique'],
            ara_data['references'],
            ara_data['protocol'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_ara290_16mg()
