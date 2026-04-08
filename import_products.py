#!/usr/bin/env python3
"""
Import all 110 peptide products from the PeptideGuide site into the admin panel's SQLite DB.
Parses the generate_protocols.py data and dosages.html card list.
"""

import sys, os, re, json, sqlite3, math

# Add the peptide-site directory so we can reference its data
SITE_DIR = os.path.join(os.path.dirname(__file__), '..', 'peptide-site')

# ── Execute generate_protocols.py in a namespace to extract data ──
gen_path = os.path.join(SITE_DIR, 'generate_protocols.py')
gen_globals = {}
# Read just the data portion (up to the function definitions)
with open(gen_path, 'r') as f:
    content = f.read()

# Extract PEPTIDE_DATA, DEFAULT_PEPTIDE_CLASSES, BLEND_DATA, STACK_DATA
# Find each dict
def extract_dict(content, varname):
    pattern = rf'^{varname}\s*=\s*\{{'
    match = re.search(pattern, content, re.MULTILINE)
    if not match:
        return {}
    start = match.start()
    # Find matching closing brace
    depth = 0
    i = content.index('{', start)
    for j in range(i, len(content)):
        if content[j] == '{': depth += 1
        elif content[j] == '}': depth -= 1
        if depth == 0:
            code = content[start:j+1]
            ns = {}
            exec(code, ns)
            return ns[varname]
    return {}

PEPTIDE_DATA = extract_dict(content, 'PEPTIDE_DATA')
DEFAULT_PEPTIDE_CLASSES = extract_dict(content, 'DEFAULT_PEPTIDE_CLASSES')
BLEND_DATA = extract_dict(content, 'BLEND_DATA')
STACK_DATA = extract_dict(content, 'STACK_DATA')

print(f"Loaded: {len(PEPTIDE_DATA)} peptides, {len(DEFAULT_PEPTIDE_CLASSES)} defaults, {len(BLEND_DATA)} blends, {len(STACK_DATA)} stacks")

# ── Parse dosages.html for the full card list ──
dosages_path = os.path.join(SITE_DIR, 'pages', 'dosages.html')
with open(dosages_path, 'r') as f:
    dosages_html = f.read()

pattern = r'<a href="([^"]+)" class="protocol-card" data-category="([^"]+)" data-name="([^"]+)">\s*<div class="protocol-card__icon">.*?</div>\s*<div class="protocol-card__meta">\s*<span class="protocol-card__name">([^<]+)</span>\s*<span class="protocol-card__vial">([^<]+)</span>'
cards = re.findall(pattern, dosages_html, re.DOTALL)
print(f"Found {len(cards)} product cards in dosages.html")

# ── Helper functions ──
def slugify(name):
    s = name.lower().strip()
    s = re.sub(r'[^a-z0-9]+', '-', s)
    return s.strip('-')

def get_vial_info(data_name):
    parts = data_name.split()
    is_blend = "blend" in parts
    is_stack = "stack" in parts
    if is_blend or is_stack:
        return data_name, None, "blend" if is_blend else "stack"
    vial_part = ""
    name_parts = []
    for i, p in enumerate(parts):
        if re.match(r'^\d', p) and i > 0:
            vial_part = " ".join(parts[i:])
            break
        name_parts.append(p)
    peptide_key = " ".join(name_parts) if name_parts else parts[0]
    return peptide_key, vial_part, "single"

# Category mapping from data-category to nicer names
CATEGORY_MAP = {
    "weight-loss": "Weight Loss",
    "growth-hormone": "Growth Hormone",
    "recovery": "Recovery & Healing",
    "anti-aging": "Anti-Aging",
    "cognitive": "Cognitive",
    "immune": "Immune Support",
    "sexual-health": "Sexual Health",
    "skin": "Skin & Hair",
    "muscle": "Muscle Growth",
    "sleep": "Sleep",
    "energy": "Energy & Metabolism",
    "inflammation": "Inflammation",
    "wellness": "General Wellness",
    "blend": "Blend",
    "other": "Other",
}

# ── Connect to admin DB ──
db_path = os.path.join(os.path.dirname(__file__), 'data.db')
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Clear existing products
cur.execute("DELETE FROM products")
conn.commit()

inserted = 0

for old_href, category_slug, data_name, display_name, vial_display in cards:
    slug = slugify(data_name)
    peptide_key, vial_part, ptype = get_vial_info(data_name)
    
    # Resolve peptide info
    peptide_info = {}
    if peptide_key in PEPTIDE_DATA:
        peptide_info = PEPTIDE_DATA[peptide_key]
    elif peptide_key in DEFAULT_PEPTIDE_CLASSES:
        info = DEFAULT_PEPTIDE_CLASSES[peptide_key]
        peptide_info = {
            "class": info[0],
            "mechanism": info[1],
            "benefits": info[2],
            "sides": info[3],
            "lifestyle": "Maintain a balanced diet, regular exercise, adequate sleep, and stress management to support overall health outcomes.",
            "refs": [],
            "vials": {}
        }
    elif data_name in BLEND_DATA:
        bd = BLEND_DATA[data_name]
        peptide_info = {
            "class": bd["class"],
            "mechanism": bd["mechanism"],
            "benefits": [f"Synergistic combination of {bd['components']}", "Convenience of pre-mixed formulation", "Designed for complementary pathway activation"],
            "sides": ["Injection-site reactions possible", "Side effects may reflect individual component profiles", "Limited specific data on the blended formulation"],
            "lifestyle": "Maintain a balanced diet, regular exercise, adequate sleep, and stress management to support overall health outcomes.",
            "refs": [],
            "vials": {}
        }
    elif data_name in STACK_DATA:
        sd = STACK_DATA[data_name]
        peptide_info = {
            "class": sd["class"],
            "mechanism": sd["mechanism"],
            "benefits": [f"Synergistic stack of {sd['components']}", "Separate vials allow individualized dosing", "Combined pathway activation"],
            "sides": ["Side effects may reflect individual component profiles", "Monitor for additive effects", "Injection-site reactions possible"],
            "lifestyle": "Maintain a balanced diet, regular exercise, adequate sleep, and stress management to support overall health outcomes.",
            "refs": [],
            "vials": {}
        }
    else:
        peptide_info = {
            "class": "Investigational Peptide",
            "mechanism": f"{display_name} is a research peptide currently under investigation.",
            "benefits": ["Under active research", "Educational dosing reference provided"],
            "sides": ["Injection-site reactions possible", "Limited published safety data", "Investigational compound"],
            "lifestyle": "Maintain a balanced diet, regular exercise, adequate sleep, and stress management.",
            "refs": [],
            "vials": {}
        }
    
    # Get vial-specific data
    vial_spec = None
    vials = peptide_info.get("vials", {})
    if vial_part and vial_part.replace(" ", "") in vials:
        vial_spec = vials[vial_part.replace(" ", "")]
    elif vial_part:
        # Try normalized
        vp_norm = vial_part.lower().replace(" ", "")
        for k, v in vials.items():
            if k.lower().replace(" ", "") == vp_norm:
                vial_spec = v
                break
    
    # Extract vial size from display
    vial_size_match = re.search(r'(\d+[\d.,]*\s*(?:mg|mcg|iu|IU))', vial_display)
    vial_size = vial_size_match.group(1) if vial_size_match else vial_display
    
    # Parse numeric vial mg for calculations
    vial_mg = None
    mg_match = re.search(r'([\d.]+)\s*mg', vial_display, re.IGNORECASE)
    iu_match = re.search(r'([\d.]+)\s*iu', vial_display, re.IGNORECASE)
    if mg_match:
        vial_mg = float(mg_match.group(1))
    
    # Compute reconstitution values
    bac_water = ""
    concentration = ""
    conc_val = 0
    if vial_spec:
        bac_water = f"{vial_spec['bac_water']} mL"
        conc_val = vial_spec.get('concentration_mg_ml', 0)
        if conc_val == 0 and vial_mg and vial_spec['bac_water'] > 0:
            conc_val = vial_mg / vial_spec['bac_water']
        concentration = f"{conc_val} mg/mL" if conc_val else ""
    elif vial_mg:
        # Default: 2 mL bac water
        bw = 2.0
        if vial_mg <= 2: bw = 1.0
        elif vial_mg <= 5: bw = 2.0
        elif vial_mg <= 10: bw = 2.0
        elif vial_mg <= 20: bw = 2.0
        elif vial_mg <= 50: bw = 2.5
        elif vial_mg <= 100: bw = 3.0
        else: bw = 5.0
        bac_water = f"{bw} mL"
        conc_val = round(vial_mg / bw, 2)
        concentration = f"{conc_val} mg/mL"
    
    typical_dose_range = vial_spec["dose_range"] if vial_spec else ""
    frequency = vial_spec["frequency"] if vial_spec else "once daily"
    start_dose = vial_spec["start_dose"] if vial_spec else ""
    target_dose = vial_spec["target_dose"] if vial_spec else ""
    
    # Syringe units note
    syringe_note = ""
    if conc_val > 0:
        mcg_per_unit = conc_val * 10  # 1 unit = 0.01 mL, so mcg = conc * 1000 * 0.01 = conc * 10
        syringe_note = f"On a U-100 syringe: 1 unit = 0.01 mL = {mcg_per_unit:.0f} mcg at this concentration."
    
    # Storage quick note
    storage_quick = "Lyophilized: freeze at −20°C. After reconstitution: refrigerate at 2–8°C, use within 25–30 days."
    
    # Administration route
    admin_route = f"Subcutaneous injection, {frequency}." if frequency else "Subcutaneous injection."
    
    # Dosing phases
    dosing_phases = []
    if vial_spec and start_dose and target_dose:
        # Initial phase
        if conc_val > 0:
            start_val = float(re.search(r'[\d.]+', start_dose).group())
            # Convert mcg to mg if dose is in mcg
            if 'mcg' in start_dose.lower():
                start_val_mg = start_val / 1000.0
            else:
                start_val_mg = start_val
            start_ml = round(start_val_mg / conc_val, 4)
            start_units = round(start_ml * 100)
            dosing_phases.append({
                "phase": "Initial (Tolerance)",
                "dose": start_dose,
                "volume": f"{start_ml:.2f} mL ({start_units} units)"
            })
        else:
            dosing_phases.append({
                "phase": "Initial (Tolerance)",
                "dose": start_dose,
                "volume": "Calculate based on concentration"
            })
        # Standard phase
        dosing_phases.append({
            "phase": "Standard",
            "dose": target_dose,
            "volume": f"Calculate: dose ÷ {conc_val} mg/mL" if conc_val else "Calculate based on concentration"
        })
    
    # Concentration math
    conc_math = ""
    if vial_mg and bac_water and conc_val:
        bw_val = float(re.search(r'[\d.]+', bac_water).group())
        conc_math = f"{vial_mg:.0f} mg ÷ {bw_val} mL = {conc_val} mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
    
    # Reconstitution steps
    bw_display = bac_water if bac_water else "2.0 mL"
    conc_display = concentration if concentration else "calculated concentration"
    recon_steps = [
        f"Remove the vial from freezer storage (−20°C / −4°F) and allow to equilibrate at room temperature for 15–20 minutes.",
        f"Draw {bw_display} bacteriostatic water with a sterile syringe.",
        "Inject slowly down the inside wall of the vial — avoid spraying directly onto the powder to prevent foaming.",
        "Gently swirl or roll the vial until fully dissolved. The solution should be clear and colorless. Do not shake.",
        f"Label the vial with the date, compound name, and concentration ({conc_display}). Refrigerate at 2–8°C and use within 25–30 days."
    ]
    
    # Supplies
    supplies = [
        f"{display_name} vial(s) ({vial_display} lyophilized) — plan based on protocol duration",
        f"Bacteriostatic water — {bw_display} per vial for reconstitution",
        "Insulin syringes (U-100, 0.5 mL or 1 mL) — one per administration",
        "Alcohol swabs — one for vial stopper + one for injection site per dose",
        "Sharps container — for safe disposal of used syringes"
    ]
    
    # Protocol overview
    pept_class_label = peptide_info.get("class", "Investigational Peptide")
    protocol_goal = f"{pept_class_label} — educational dosing reference for the {vial_display} format."
    protocol_schedule = f"{frequency} subcutaneous injection(s)." if frequency else "As directed."
    protocol_dose_range = typical_dose_range
    protocol_start = start_dose if start_dose else ""
    protocol_target = target_dose if target_dose else ""
    
    # Storage instructions
    storage_lyoph = "−20°C (−4°F) — Store in freezer, protected from light and moisture. Stable for up to 24 months when properly sealed."
    storage_recon = "2–8°C (36–46°F) — Refrigerate immediately after mixing. Use within 25–30 days. Do not freeze reconstituted solution."
    
    # Important notes
    important_notes = [
        "Use a new sterile insulin syringe for each administration. Dispose of used syringes in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to minimize local tissue irritation.",
        "Inject slowly and steadily. A mild stinging or burning sensation may occur briefly.",
        "Document each dose including the amount, injection site, time, and any observations.",
        "Allow refrigerated vials to warm slightly (1–2 minutes) before drawing to reduce injection discomfort."
    ]
    
    # Benefits & side effects
    benefits = "\n".join(peptide_info.get("benefits", []))
    side_effects = "\n".join(peptide_info.get("sides", []))
    
    # Lifestyle
    lifestyle = peptide_info.get("lifestyle", "")
    
    # Injection technique
    injection = """General subcutaneous injection guidance:
Clean the vial stopper and injection site with alcohol swabs. Allow to air dry.
Draw the calculated dose into the syringe. Remove air bubbles by tapping and pressing the plunger gently.
Pinch a skinfold at the chosen site. Insert the needle at a 45–90° angle into subcutaneous tissue.
Inject slowly and steadily. Do not aspirate for subcutaneous injections.
Withdraw the needle and apply light pressure with a clean swab if needed. Do not rub.
Rotate injection sites systematically to prevent lipohypertrophy or localized irritation."""
    
    # References
    refs = []
    for r in peptide_info.get("refs", []):
        refs.append({
            "title": r.get("title", ""),
            "description": r.get("desc", ""),
            "url": r.get("url", "")
        })
    
    # Category — use peptide class for real categories, fall back to type
    pept_class = peptide_info.get("class", "")
    if ptype == "blend":
        category = "Blend"
    elif ptype == "stack":
        category = "Stack"
    elif pept_class:
        category = pept_class
    else:
        category = CATEGORY_MAP.get(category_slug, category_slug.replace("-", " ").title())
    
    # Mechanism
    mechanism = peptide_info.get("mechanism", "")
    
    # Description
    description = f"Complete reconstitution guide and dosing protocol for {display_name} in a {vial_display}. Includes concentration math, injection technique, and storage requirements."
    
    # Insert into DB
    cur.execute("""
        INSERT INTO products (
            name, slug, category, dosage, price, status, description, image_url,
            vial_size, bac_water_amount, concentration, typical_dose_range,
            syringe_units_note, storage_quick_note,
            administration_route, dosing_phases, concentration_math,
            reconstitution_steps, supplies,
            protocol_goal, protocol_schedule, protocol_dose_range,
            protocol_start_dose, protocol_target_dose,
            storage_lyophilized, storage_reconstituted,
            important_notes, mechanism, benefits, side_effects,
            lifestyle_factors, injection_technique, "references"
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        display_name,
        slug,
        category,
        vial_display,
        None,  # price
        "active",
        description,
        None,  # image_url
        vial_size,
        bac_water,
        concentration,
        typical_dose_range,
        syringe_note,
        storage_quick,
        admin_route,
        json.dumps(dosing_phases),
        conc_math,
        json.dumps(recon_steps),
        json.dumps(supplies),
        protocol_goal,
        protocol_schedule,
        protocol_dose_range,
        protocol_start if protocol_start else f"{start_dose} to assess individual tolerance" if start_dose else "",
        protocol_target,
        storage_lyoph,
        storage_recon,
        json.dumps(important_notes),
        mechanism,
        benefits,
        side_effects,
        lifestyle,
        injection,
        json.dumps(refs),
    ))
    inserted += 1

conn.commit()
conn.close()

print(f"\nSuccessfully imported {inserted} products into admin database!")
