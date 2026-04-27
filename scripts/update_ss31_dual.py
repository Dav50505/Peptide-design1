import json
import os

def update_ss31_dual():
    file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
    
    with open(file_path, 'r') as f:
        products = json.load(f)
    
    # Updated protocol markdown (cleaner for the simple parser)
    protocol_md = """# SS-31 (10 mg Vial) Dosage Protocol

SS 31 10mg vial - SS 31 dosage protocol

## Quickstart Highlights
SS‑31 (elamipretide) is a mitochondria‑targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane[1], stabilizing electron transport chain complexes and reducing reactive oxygen species production while enhancing ATP synthesis[2]. This peptide has demonstrated protective effects in preclinical models of heart failure, neurodegenerative disease, and age‑related muscle atrophy, and received FDA accelerated approval in 2025 as the first treatment for Barth syndrome[3]. This educational protocol presents a once‑daily subcutaneous approach using concentrated reconstitution for practical insulin‑syringe measurements.

- **Reconstitute**: Add 1.0 mL bacteriostatic water \u2192 10 mg/mL concentration for single‑syringe convenience.
- **Typical daily range**: 5\u201310 mg once daily (gradual titration); advanced protocols may reach 15\u201320 mg/day under supervision.
- **Easy measuring**: At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U\u2011100 insulin syringe.
- **Storage**: Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4 weeks.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and daily dosing*

The SS-31 protocol can be approached through two distinct titration paths depending on research goals. Both approaches utilize a 10 mg/mL concentration (1.0 mL BAC water per 10 mg vial) to ensure accuracy.

### Standard / Gradual Approach
This protocol emphasizes steady mitochondrial support and assessment of individual tolerance over an 8-week period.

(See table above for Standard schedule)

### Advanced / Aggressive Approach
This protocol escalates to higher doses based on short-term clinical trial data for severe mitochondrial conditions. Doses above 10 mg require split injections.

(See table above for Advanced schedule)

**Safety Note:** Advanced dosing (15\u201320 mg/day) should only be pursued under medical supervision. Doses above 10 mg require splitting into two separate subcutaneous injections at different sites.

## Supplies Needed
- **Peptide Vials (SS\u201131, 10 mg each)**: 50 to 105 vials depending on protocol duration.
- **Insulin Syringes (U\u2011100, 1 mL)**: 7 to 14 per week.
- **Bacteriostatic Water (30 mL)**: Use 1.0 mL per vial for reconstitution.
- **Alcohol Swabs**: 14 per week (2 per day).

## How This Works
SS\u201131 (elamipretide) is a cell\u2011permeable tetrapeptide with a unique mechanism of action targeting mitochondrial dysfunction. The peptide selectively accumulates in the inner mitochondrial membrane where it binds to cardiolipin, a specialized phospholipid essential for organizing electron transport chain supercomplexes and maintaining cristae structure. By stabilizing cardiolipin\u2011protein interactions, SS\u201131 optimizes electron transport efficiency, reduces pathological reactive oxygen species generation, and enhances ATP synthesis.

## Potential Benefits & Side Effects
### Potential Benefits
- Stabilizes mitochondrial membranes and optimizes ETC function.
- Enhances ATP production and reduces oxidative stress.
- Functional improvements in Barth syndrome (increased strength, exercise capacity).

### Common Side Effects
- Injection\u2011site reactions: Mild redness, itching, or transient discomfort in ~80% of patients.
- No dose\u2011limiting toxicities reported in published trials.

## Lifestyle Factors
- **Nutrition**: Support with mitochondrial cofactors (B-vitamins, CoQ10, Magnesium, ALA).
- **Exercise**: Combine resistance training with aerobic activity to stimulate biogenesis.
- **Sleep**: Prioritize 7\u20139 hours for cellular repair.

## References
1. Int. J. Mol. Sci. \u2014 Elamipretide Review (2022)
2. Br. J. Pharmacol. \u2014 Cardiolipin-binding by SS-31 (2014)
3. FDA \u2014 Accelerated approval for Barth syndrome (2025)
4. JACC \u2014 PROGRESS-HF trial safety data
5. Nature \u2014 TAZPOWER trial results
"""

    ss31_10mg_data = {
        "id": 79,
        "name": "SS-31",
        "slug": "ss-31-10mg",
        "category": "Mitochondria-Targeted Peptide",
        "dosage": "10 mg vial",
        "price": None,
        "status": "active",
        "description": "SS-31 (elamipretide) is a mitochondria-targeted tetrapeptide that selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain complexes and reducing ROS production while enhancing ATP synthesis. Received FDA accelerated approval in 2025 for Barth syndrome.",
        "image_url": None,
        "vial_size": "10 mg",
        "bac_water_amount": "1.0 mL",
        "concentration": "10.0 mg/mL",
        "typical_dose_range": "5\u201310 mg once daily (standard); 15\u201320 mg (advanced)",
        "syringe_units_note": "At 10 mg/mL, 1 unit = 0.01 mL = 100 mcg on a U-100 insulin syringe.",
        "storage_quick_note": "Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C; use within 4 weeks.",
        "administration_route": "Subcutaneous injection, once daily.",
        "dosing_phases": json.dumps([
            {"phase": "Standard: Weeks 1\u20132", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
            {"phase": "Standard: Weeks 3\u20138", "dose": "10 mg", "volume": "100 units (1.0 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 1\u20132", "dose": "5 mg", "volume": "50 units (0.50 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 3\u20134", "dose": "10 mg", "volume": "100 units (1.0 mL)", "frequency": "Once daily"},
            {"phase": "Advanced: Weeks 5\u20138", "dose": "15 mg", "volume": "Split: 2 \u00d7 75 units (0.75 mL each)", "frequency": "Twice daily"},
            {"phase": "Advanced: Weeks 9\u201312", "dose": "20 mg", "volume": "Split: 2 \u00d7 100 units (1.0 mL each)", "frequency": "Twice daily"}
        ]),
        "concentration_math": "10 mg vial \u00f7 1.0 mL BAC water = 10.0 mg/mL. 1 unit = 100 mcg. Doses above 10 mg require split injections.",
        "reconstitution_steps": json.dumps([
            "Draw 1.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid vigorous shaking to prevent foaming.",
            "Gently swirl/roll until fully dissolved (clear solution).",
            "Label with reconstitution date and refrigerate at 2\u20138 \u00b0C; use within 4 weeks."
        ]),
        "supplies": json.dumps([
            "SS-31 Vials (10 mg each): ~50 to 105 vials depending on protocol duration",
            "Insulin Syringes (U-100, 1 mL): 7 to 14 per week",
            "Bacteriostatic Water (30 mL bottles): 1.0 mL per vial reconstituted",
            "Alcohol Swabs: 2 per day minimum (stopper + site)"
        ]),
        "protocol_goal": "Support mitochondrial function, enhance ATP production, and reduce oxidative stress.",
        "protocol_schedule": "Daily subcutaneous injections for 8\u201312 weeks.",
        "protocol_dose_range": "5\u201310 mg daily (standard); 15\u201320 mg daily (advanced).",
        "protocol_start_dose": "5 mg daily for Weeks 1\u20132.",
        "protocol_target_dose": "10 mg daily by Week 3.",
        "storage_lyophilized": "Store at \u221220 \u00b0C (\u22124 \u00b0F); keep dry and protected from light.",
        "storage_reconstituted": "Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4 weeks. Do not refreeze.",
        "important_notes": json.dumps([
            "Doses \u226515 mg require splitting into two separate subcutaneous injections.",
            "Mild injection-site reactions (redness, itching) occur in ~80% of patients.",
            "Rotate injection sites systematically to prevent lipohypertrophy.",
            "FDA accelerated approval in 2025 for Barth syndrome."
        ]),
        "mechanism": "SS-31 (elamipretide) selectively binds cardiolipin in the inner mitochondrial membrane, stabilizing electron transport chain supercomplexes and optimizing bioenergetics.",
        "benefits": "Stabilizes mitochondrial membranes, enhances ATP production, reduces ROS, and improves muscle strength.",
        "side_effects": "Common: Mild injection-site reactions (redness, itching, transient discomfort). No serious adverse events reported.",
        "lifestyle_factors": "Support with mitochondrial cofactors (B-vitamins, CoQ10, ALA), resistance exercise, quality sleep, and stress management.",
        "injection_technique": "Clean site/stopper; draw dose; pinch skin; insert at 45\u201390\u00b0; inject slowly over 3\u20135s; rotate sites; dispose in sharps container.",
        "references": json.dumps([
            {"title": "Int. J. Mol. Sci. \u2014 Elamipretide Review", "url": "https://www.mdpi.com/1422-0067/23/15/8500"},
            {"title": "Br. J. Pharmacol. \u2014 Cardiolipin-binding by SS-31", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4241088/"},
            {"title": "FDA \u2014 Accelerated approval for Barth syndrome (2025)", "url": "https://www.fda.gov/"},
            {"title": "TAZPOWER trial \u2014 Efficacy in Barth syndrome", "url": "https://www.nature.com/articles/s41436-021-01185-1"},
            {"title": "Pure Lab Peptides \u2014 SS-31 (10 mg) Product Page", "url": "https://purelabpeptides.com/product/ss-31-10mg/"}
        ]),
        "protocol": protocol_md
    }
    
    updated = False
    for i, product in enumerate(products):
        if product['slug'] == 'ss-31-10mg':
            products[i] = ss31_10mg_data
            updated = True
            break
    
    if updated:
        with open(file_path, 'w') as f:
            json.dump(products, f, indent=2)
        print("Successfully updated SS-31 10mg with dual protocol in products.json")
    else:
        print("SS-31 10mg not found in products.json")

if __name__ == "__main__":
    update_ss31_dual()
