import json

dosing_phases = [
    {"phase": "Weeks 1–4", "dose": "250 mcg", "volume": "7.5 units (0.075 mL)"},
    {"phase": "Weeks 5–8", "dose": "375 mcg", "volume": "11 units (0.11 mL)"},
    {"phase": "Weeks 9–12", "dose": "500 mcg", "volume": "15 units (0.15 mL)"},
    {"phase": "Weeks 13–16", "dose": "500 mcg", "volume": "15 units (0.15 mL)"}
]

# ... other data remains the same as before

reconstitution_steps = [
    "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
    "Inject slowly down the vial wall; avoid foaming.",
    "Gently swirl/roll until dissolved (do not shake)[8].",
    "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
]

supplies = [
    "Peptide Vials (FOXO4-DRI, 10 mg each): 8 weeks ≈ 3 vials, 12 weeks ≈ 4 vials, 16 weeks ≈ 5 vials",
    "Insulin Syringes (U-100): Per week: 7 syringes (1/day). 8 weeks: 56 syringes, 12 weeks: 84 syringes, 16 weeks: 112 syringes",
    "Bacteriostatic Water (10 mL bottles): Use ~3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle, 12 weeks (4 vials): 12 mL → 2 × 10 mL bottles, 16 weeks (5 vials): 15 mL → 2 × 10 mL bottles",
    "Alcohol Swabs: One for the vial stopper + one for the injection site each day. Per week: 14 swabs (2/day). 8 weeks: 112 swabs → recommend 2 × 100-count boxes, 12 weeks: 168 swabs → recommend 2 × 100-count boxes, 16 weeks: 224 swabs → recommend 3 × 100-count boxes",
    "Sharps container — for safe disposal of used syringes"
]

print(json.dumps(dosing_phases))
print("---")
print(json.dumps(reconstitution_steps))
print("---")
print(json.dumps(supplies))
