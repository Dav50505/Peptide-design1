import json
import os

def fix_retatrutide_json():
    file_path = 'src/data/products.json'
    
    with open(file_path, 'r') as f:
        products = json.load(f)
    
    found = False
    for p in products:
        if p['slug'] == 'retatrutide-5mg':
            found = True
            
            # 1. Fix dosing_phases to include 'vials' key for DoseTable component
            p['dosing_phases'] = [
                {"phase": "Standard: Weeks 1-4", "dose": "2 mg (2000 mcg)", "units": "40 units (0.40 mL)", "vials": "1 vial"},
                {"phase": "Standard: Weeks 5-8", "dose": "4 mg (4000 mcg)", "units": "80 units (0.80 mL)", "vials": "1 vial"},
                {"phase": "Standard: Weeks 9-12", "dose": "6 mg (6000 mcg)", "units": "120 units (1.20 mL)", "vials": "2 vials"},
                {"phase": "Standard: Weeks 13+", "dose": "8 mg (8000 mcg)", "units": "160 units (1.60 mL)", "vials": "2 vials"},
                {"phase": "Aggressive: Weeks 1-4", "dose": "2 mg (2000 mcg)", "units": "40 units (0.40 mL)", "vials": "1 vial"},
                {"phase": "Aggressive: Weeks 5-8", "dose": "4 mg (4000 mcg)", "units": "80 units (0.80 mL)", "vials": "1 vial"},
                {"phase": "Aggressive: Weeks 9-12", "dose": "8 mg (8000 mcg)", "units": "160 units (1.60 mL)", "vials": "2 vials"},
                {"phase": "Aggressive: Weeks 13+", "dose": "12 mg (12000 mcg)", "units": "240 units (2.40 mL)", "vials": "3 vials"}
            ]
            
            # 2. Update protocol field to NOT use tables (since they don't render) 
            # and instead use lists for the data, or just point to the tables above.
            p['protocol'] = """# Retatrutide (5 mg Vial) Dosage Protocol

Retatrutide 5mg vial - Retatrutide dosage protocol

## Quickstart Highlights
Retatrutide is an investigational triple-receptor agonist peptide (targets GLP-1, GIP, and glucagon receptors) under development for obesity and type 2 diabetes. Phase 2 trials demonstrated remarkable weight-loss efficacy, with patients losing up to 24% of body weight at 48 weeks on higher doses. This educational protocol presents a once-weekly subcutaneous approach with gradual titration to minimize gastrointestinal side effects.

* **Reconstitute**: Add 1.0 mL bacteriostatic water -> ~5.0 mg/mL concentration.
* **Typical weekly range**: 2-8 mg once weekly (gradual escalation over 8-12 weeks).
* **Easy measuring**: At 5.0 mg/mL, 1 unit = 0.01 mL = 50 mcg on a U-100 insulin syringe.
* **Storage**: Lyophilized: freeze at -20 C (-4 F); after reconstitution, refrigerate at 2-8 C (35.6-46.4 F) for up to 4 weeks.

## Dosing & Reconstitution Guide
*Educational guide for reconstitution and weekly dosing. Please refer to the tables in the "Dosing & Reconstitution" section for specific titration steps.*

### Reconstitution Steps
1. Draw 1.0 mL bacteriostatic water with a sterile syringe.
2. Inject slowly down the vial wall; avoid foaming.
3. Gently swirl/roll until dissolved (do not shake).
4. Label with date and refrigerate at 2-8 C (35.6-46.4 F), protected from light.
5. Use within 4 weeks of reconstitution.

### Advanced / Aggressive Note
The 12 mg dose represents the highest dose tested in Phase 2 trials, producing maximum weight-loss efficacy (~24% body weight at 48 weeks). Doses of 6-8 mg require reconstituting 2 vials (each with 1.0 mL); draw the total required volume. 12 mg requires 3 vials (15 mg total in 3.0 mL); draw 2.40 mL total. Split volumes >1.0 mL into 2-3 injections at separate sites. Gradual titration is critical to minimize gastrointestinal side effects.

> **Important:** This guide is for educational purposes only and is not medical advice. Retatrutide is not FDA-approved and is available only for research use. All dosing must follow trial protocols.

## Supplies Needed
*Plan based on a 12-24 week weekly protocol with gradual titration.*

* Peptide Vials (Retatrutide, 5 mg each)
* Insulin Syringes (U-100, 1 mL capacity)
* Bacteriostatic Water (10 mL bottles)
* Alcohol Swabs
* Sharps container

## Protocol Overview
*Goal*: Support significant weight reduction and metabolic improvements through triple-receptor activation.
*Schedule*: Weekly subcutaneous injections for 12-48 weeks.
*Dose Range*: 2-12 mg weekly with gradual 4-week titration steps.
*Reconstitution*: 1.0 mL per 5 mg vial (~5.0 mg/mL).
*Storage*: Lyophilized frozen at -20 C; reconstituted refrigerated at 2-8 C.

## Dosing Protocol
* **Start**: 2 mg weekly for 4 weeks to assess tolerance.
* **Escalate**: Increase by 2-4 mg every 4 weeks as tolerated.
* **Target**: 6-8 mg weekly (standard); 12 mg weekly (advanced/aggressive).
* **Frequency**: Once per week (subcutaneous).

## Storage Instructions
* **Lyophilized**: Store at -20 C (-4 F) or colder; stable for up to 24 months.
* **Reconstituted**: Refrigerate at 2-8 C (35.6-46.4 F); use within 4 weeks.

## Important Notes
* Use new sterile insulin syringes for each injection.
* Rotate injection sites (abdomen, thighs, upper arms).
* For doses >5 mg, prepare multiple vials.
* For volumes >1.0 mL, split into 2-3 injections.
* Gradual titration is essential to minimize side effects.

## How This Works
Retatrutide is a triple-agonist targeting GLP-1, GIP, and glucagon receptors. It enhances insulin secretion, suppresses appetite, and raises metabolic rate through glucagon activation. This combined action leads to significant weight loss and glycemic control.

## Clinical Benefits & Side Effects
* **Benefits**: Up to 24% weight loss at 48 weeks; significant HbA1c reductions; improved liver fat and cardiometabolic markers.
* **Side Effects**: Common GI symptoms (nausea, diarrhea) primarily during titration; generally manageable with gradual escalation.

## Lifestyle Factors
* Maintain a protein-forward diet.
* Combine with resistance training and aerobic activity.
* Prioritize sleep and hydration.

## Injection Technique
1. Clean the vial stopper and injection site with alcohol.
2. Pinch a skinfold; insert needle at 45-90 degrees.
3. Inject slowly; do not aspirate.
4. Rotate sites systematically.

**Important Note**
This content is for educational purposes only and does not constitute medical advice. Retatrutide is not FDA-approved and is for research use only.
"""
            break
            
    if found:
        with open(file_path, 'w') as f:
            json.dump(products, f, indent=2)
        print("Successfully updated Retatrutide 5mg with 'vials' data and cleaned protocol.")
    else:
        print("Retatrutide 5mg not found.")

if __name__ == "__main__":
    fix_retatrutide_json()
