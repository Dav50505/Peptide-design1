#!/usr/bin/env python3
"""Update mazdutide-10mg product in products.json with full protocol data."""

import json

JSON_PATH = "/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json"

# Load current data
with open(JSON_PATH, "r", encoding="utf-8") as f:
    products = json.load(f)

# Find the mazdutide-10mg product
idx = next(i for i, p in enumerate(products) if p.get("slug") == "mazdutide-10mg")
p = products[idx]

print(f"Found product at index {idx}: {p['name']} ({p['slug']})")

# ── Quickstart fields ──────────────────────────────────────────────────────────
p["vial_size"] = "10 mg"
p["bac_water_amount"] = "3.0 mL bacteriostatic water → ~3.33 mg/mL concentration (standard protocol)"
p["concentration"] = "~3.33 mg/mL (standard) | 5.0 mg/mL (advanced, 2.0 mL)"
p["typical_dose_range"] = "2.5–5 mg once weekly with gradual titration"
p["syringe_units_note"] = "At 3.33 mg/mL, 1 unit = 0.01 mL ≈ 33.3 mcg on a U‑100 insulin syringe"
p["storage_quick_note"] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles.[7]"

# ── Description ───────────────────────────────────────────────────────────────
p["description"] = (
    "Mazdutide (IBI362) is a long‑acting dual GLP‑1/glucagon receptor agonist developed for chronic weight "
    "management and type 2 diabetes.[1][2] Phase 2 and 3 clinical trials have demonstrated substantial weight "
    "loss (6–14% reduction over 24–48 weeks) with mostly mild gastrointestinal side effects.[2][3][5] This "
    "educational protocol presents a once‑weekly subcutaneous approach with practical dilution for clear "
    "insulin‑syringe measurements."
)

# ── Dosing phases (Standard + Advanced with phase prefix for renderer) ─────────
p["dosing_phases"] = [
    # Standard / Gradual Titration (3.0 mL = ~3.33 mg/mL)
    {
        "phase": "Standard: Weeks 1–4",
        "dose": "2.5 mg (2,500 mcg)",
        "units": "75 units (0.75 mL)",
    },
    {
        "phase": "Standard: Weeks 5–8+",
        "dose": "5 mg (5,000 mcg)",
        "units": "150 units (1.50 mL)",
    },
    # Advanced / High-Dose Protocol (2.0 mL = 5.0 mg/mL)
    {
        "phase": "Advanced: Weeks 1–4",
        "dose": "5 mg (5,000 mcg)",
        "units": "100 units (1.00 mL)",
        "notes": "0.5 vials",
    },
    {
        "phase": "Advanced: Weeks 5–8",
        "dose": "7.5 mg (7,500 mcg)",
        "units": "150 units (1.50 mL)",
        "notes": "0.75 vials",
    },
    {
        "phase": "Advanced: Weeks 9–12+",
        "dose": "10 mg (10,000 mcg)",
        "units": "200 units (2.00 mL)",
        "notes": "1 vial",
    },
]

# ── Reconstitution steps ───────────────────────────────────────────────────────
p["reconstitution_steps"] = json.dumps([
    "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
    "Inject slowly down the vial wall; avoid foaming.",
    "Gently swirl until dissolved (do not shake vigorously).",
    "Label with date and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light.",
])

# ── Supplies ───────────────────────────────────────────────────────────────────
p["supplies"] = json.dumps([
    "**Peptide Vials (Mazdutide, 10 mg each):** 8 weeks ≈ 3 vials (Weeks 1–4: 10 mg total = 1 vial; Weeks 5–8: 20 mg total = 2 vials); 12 weeks ≈ 5 vials (Weeks 1–4: 10 mg = 1 vial; Weeks 5–12: 40 mg = 4 vials); 16 weeks ≈ 7 vials (Weeks 1–4: 10 mg = 1 vial; Weeks 5–16: 60 mg = 6 vials)",
    "**Insulin Syringes (U‑100, 1 mL or 3 mL capacity):** Per week: 1 syringe (once‑weekly dosing); 8 weeks: 8 syringes; 12 weeks: 12 syringes; 16 weeks: 16 syringes",
    "**Bacteriostatic Water (10 mL bottles):** Use 3.0 mL per vial for standard reconstitution. 8 weeks (3 vials): 9 mL → 1 × 10 mL bottle; 12 weeks (5 vials): 15 mL → 2 × 10 mL bottles; 16 weeks (7 vials): 21 mL → 3 × 10 mL bottles",
    "**Alcohol Swabs:** One for the vial stopper + one for the injection site each week. 8 weeks: 16 swabs → recommend 1 × 100‑count box; 12 weeks: 24 swabs; 16 weeks: 32 swabs",
])

# ── Protocol overview ──────────────────────────────────────────────────────────
p["protocol_goal"] = "Support chronic weight management and metabolic improvement through dual GLP‑1/glucagon receptor activation.[2][3]"
p["protocol_schedule"] = "Once‑weekly subcutaneous injections for 8–12 weeks minimum (clinical trials ranged from 12–48 weeks)."
p["protocol_dose_range"] = "2.5–5 mg weekly with gradual titration; advanced protocols may reach 10 mg."
p["protocol_start_dose"] = "2.5 mg once weekly for first 4 weeks to establish tolerability."
p["protocol_target_dose"] = "Advance to 5 mg weekly at week 5; maintain for remainder of protocol (weeks 5–12+)."

# ── Storage ────────────────────────────────────────────────────────────────────
p["storage_lyophilized"] = "Store at −20 °C (−4 °F) or below in dry, dark conditions; protect from moisture."
p["storage_reconstituted"] = (
    "Refrigerate at 2–8 °C (35.6–46.4 °F); use bacteriostatic water for multi‑dose stability.[9] "
    "Do not freeze reconstituted solution; avoid freeze–thaw cycles which can denature the peptide.[7] "
    "Discard after 28 days or if cloudiness/particulates appear."
)

# ── Important notes ────────────────────────────────────────────────────────────
p["important_notes"] = json.dumps([
    "Use a new sterile insulin syringe for each weekly injection; dispose in a proper sharps container.[9]",
    "Rotate injection sites weekly (abdomen, thighs, upper arms) to minimize local irritation and lipoatrophy.[8][10]",
    "For doses requiring >3 mL volume, split into two separate injections at different sites for comfort and absorption.",
    "Allow reconstituted vials to reach room temperature before withdrawing dose to reduce viscosity.",
    "Document dose, injection site, and any side effects to track response and optimize protocol.",
])

# ── Mechanism ──────────────────────────────────────────────────────────────────
p["mechanism"] = (
    "Mazdutide functions as a dual agonist at both GLP‑1 and glucagon receptors, combining the appetite‑suppressing "
    "and glucose‑lowering effects of GLP‑1 with the energy‑expenditure benefits of glucagon activation.[2][6] This "
    "dual mechanism distinguishes it from single‑target GLP‑1 agonists and has shown robust weight loss efficacy in "
    "clinical trials. Phase 2 studies demonstrated 6.7–11.3% body weight reduction at 3–6 mg weekly doses over 24 "
    "weeks.[2] A 48‑week phase 3 trial reported sustained weight loss of 11–14% with 4–6 mg weekly maintenance.[3] "
    "In type 2 diabetes populations, mazdutide achieved meaningful HbA1c reductions (~1.7%) alongside ~7% weight "
    "loss.[4] The extended half‑life enables convenient once‑weekly dosing with steady pharmacologic exposure."
)

# ── Benefits ───────────────────────────────────────────────────────────────────
p["benefits"] = json.dumps([
    "Significant body weight reduction (6–14% over 24–48 weeks) in obesity trials.[2][3][5]",
    "Meaningful HbA1c improvement (~1.7% reduction) in type 2 diabetes populations.[4]",
    "Favorable metabolic effects including improved lipid profiles and glucose control.",
    "Convenient once‑weekly dosing improves adherence compared to daily regimens.",
])

# ── Side effects ───────────────────────────────────────────────────────────────
p["side_effects"] = json.dumps([
    "Gastrointestinal effects (nausea, vomiting, diarrhea, constipation) are the most common adverse events, typically mild‑to‑moderate and diminishing with continued use.[5]",
    "Injection‑site reactions (redness, swelling, mild discomfort) may occur; rotate sites to minimize.",
    "Gradual dose titration significantly improves tolerability and reduces discontinuation rates.[1][2]",
])

# ── Lifestyle factors ──────────────────────────────────────────────────────────
p["lifestyle_factors"] = (
    "Maintain a balanced, nutrient‑dense diet with adequate protein to support lean mass during weight loss.\n\n"
    "Combine regular resistance training with aerobic exercise to preserve muscle and enhance metabolic adaptations.\n\n"
    "Prioritize consistent sleep (7–9 hours nightly) and stress management to support adherence and hormonal balance.\n\n"
    "Stay well‑hydrated and monitor electrolyte intake, especially during initial titration when GI effects may be present."
)

# ── Injection technique ────────────────────────────────────────────────────────
p["injection_technique"] = (
    "Clean the vial stopper and injection site with alcohol swabs; allow to air‑dry completely.\n\n"
    "Use aseptic technique: wipe stoppers, use sterile needles, and avoid touching needle tip.\n\n"
    "Pinch a skinfold and insert the needle at 45–90° into subcutaneous fatty tissue (not muscle).\n\n"
    "Do not aspirate for subcutaneous injections; inject slowly and steadily over 5–10 seconds.\n\n"
    "Withdraw needle and apply gentle pressure with a clean swab; do not rub vigorously.\n\n"
    "Rotate injection sites systematically: abdomen (at least 2 inches from navel), front/outer thighs, or outer upper arms.\n\n"
    "For volumes >3 mL, divide dose into two injections at separate sites for comfort and absorption."
)

# ── References ─────────────────────────────────────────────────────────────────
p["references"] = json.dumps([
    {
        "title": "EClinicalMedicine (PubMed)",
        "description": "Phase 1b trial: Safety and efficacy of mazdutide 9–10 mg in Chinese adults with overweight/obesity",
        "url": "https://pubmed.ncbi.nlm.nih.gov/34557672/",
    },
    {
        "title": "Nature Communications",
        "description": "Phase 2 randomized controlled trial of mazdutide in Chinese overweight/obese adults",
        "url": "https://www.nature.com/articles/s41467-022-31121-6",
    },
    {
        "title": "New England Journal of Medicine",
        "description": "Phase 3 trial: Once‑weekly mazdutide in Chinese adults with obesity or overweight (48‑week results)",
        "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2306145",
    },
    {
        "title": "Diabetes Care (PubMed)",
        "description": "Phase 2 trial: Efficacy and safety of mazdutide in Chinese patients with type 2 diabetes (20‑week results)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/35671391/",
    },
    {
        "title": "Frontiers in Endocrinology",
        "description": "Systematic review and meta‑analysis: Efficacy and safety of mazdutide on weight loss (diabetic and non‑diabetic patients)",
        "url": "https://www.frontiersin.org/articles/10.3389/fendo.2023.1252063/full",
    },
    {
        "title": "International Journal of Obesity (Nature)",
        "description": "Review: Pipeline for future obesity medications (including mazdutide dual agonist mechanism)",
        "url": "https://www.nature.com/articles/s41366-023-01308-4",
    },
    {
        "title": "Bachem Peptide Technical Guide",
        "description": "Handling and storage guidelines for peptides (lyophilized and in solution)",
        "url": "https://www.bachem.com/wp-content/uploads/2021/01/Bachem_UserGuide_HandlingAndStorageOfPeptides.pdf",
    },
    {
        "title": "CDC",
        "description": "Vaccine administration: Subcutaneous injection technique (angle, site selection, no aspiration)",
        "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/subcut-injection.pdf",
    },
    {
        "title": "CDC",
        "description": "Injection safety for healthcare personnel (multi‑dose vial handling, aseptic technique)",
        "url": "https://www.cdc.gov/injectionsafety/providers/provider_faqs_multivials.html",
    },
    {
        "title": "NCBI Bookshelf",
        "description": "Clinical procedures: Subcutaneous injections (best practices and site rotation)",
        "url": "https://www.ncbi.nlm.nih.gov/books/NBK138495/",
    },
    {
        "title": "Pure Lab Peptides",
        "description": "Mazdutide (10 mg) product page (quality documentation and batch COAs)",
        "url": "https://purelabpeptides.com/product/mazdutide-10mg/?wpam_id=14",
    },
])

# ── Write back ─────────────────────────────────────────────────────────────────
products[idx] = p
with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print("✅ mazdutide-10mg updated successfully!")

# Verify
with open(JSON_PATH, "r", encoding="utf-8") as f:
    verify = json.load(f)
vp = next(x for x in verify if x.get("slug") == "mazdutide-10mg")
phases = vp.get("dosing_phases", [])
print(f"   dosing_phases count: {len(phases)}")
for ph in phases:
    print(f"   - {ph.get('phase')}: {ph.get('dose')} @ {ph.get('units')}")
print(f"   vial_size: {vp.get('vial_size')}")
print(f"   concentration: {vp.get('concentration')}")
print(f"   references count: {len(json.loads(vp.get('references', '[]')))}")
