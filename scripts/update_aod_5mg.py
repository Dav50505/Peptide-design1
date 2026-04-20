import json
import sqlite3
import os

def update_aod_5mg():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    target_slug = 'aod-9604-5mg'

    description = "AOD-9604 dosage protocols leverage this synthetic 16‑amino‑acid fragment (Tyr‑hGH 177–191) to support lipolysis (fat breakdown) and inhibit lipogenesis (fat storage) without elevating IGF‑1 levels or causing insulin resistance[1][2]. Clinical trials have demonstrated that AOD‑9604 exhibits a placebo‑like safety profile in obese adults, making it a well‑tolerated option for metabolic support[3]. This educational protocol outlines a once‑daily subcutaneous approach using a practical dilution for clear insulin‑syringe measurements."
    
    dosing_phases = [
        {"phase": "Weeks 1–4", "dose": "300 mcg", "volume": "18 units (0.18 mL)"},
        {"phase": "Weeks 5–12", "dose": "500 mcg", "volume": "30 units (0.30 mL)"}
    ]
    
    supplies = [
        "Peptide Vials (AOD-9604, 5 mg each): 8 weeks ≈ 5 vials; 12 weeks ≈ 8 vials; 16 weeks ≈ 11 vials",
        "Insulin Syringes (U‑100): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (5 vials): 15 mL → 2 × 10 mL bottles; 12 weeks (8 vials): 24 mL → 3 × 10 mL bottles; 16 weeks (11 vials): 33 mL → 4 × 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs → recommend 2 × 100‑count boxes; 12 weeks: 168 swabs → recommend 2 × 100‑count boxes; 16 weeks: 224 swabs → recommend 3 × 100‑count boxes"
    ]

    reconstitution_steps = [
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming.",
        "Gently swirl/roll until dissolved (do not shake).",
        "Label and refrigerate at 2–8 °C (35.6–46.4 °F), protected from light."
    ]

    references = [
        {"title": "Journal of Endocrinology and Metabolism (2014) — Safety and metabolism of AOD9604 as a nutraceutical ingredient; mechanism of action and metabolic studies", "url": "https://pubmed.ncbi.nlm.nih.gov/24533605/"},
        {"title": "Journal of Endocrinology and Metabolism (2013) — Safety and tolerability of AOD9604 in humans; no IGF‑1 increase; placebo‑like safety profile", "url": "https://pubmed.ncbi.nlm.nih.gov/24171053/"},
        {"title": "FDA Pharmacy Compounding Advisory Committee (2024) — AOD‑9604 bulk drug substance meeting memorandum; regulatory and safety overview", "url": "https://www.fda.gov/"},
        {"title": "Endocrinology (OUP) — Effects of hGH and AOD9604 on lipid metabolism in obese mice; β‑adrenergic pathway mechanisms", "url": "https://pubmed.ncbi.nlm.nih.gov/11713213/"},
        {"title": "Bachem Peptide Guide — Handling and storage guidelines for peptides; lyophilized stability recommendations", "url": "https://www.bachem.com/"},
        {"title": "Creative Peptides — Peptide stability and shelf life; reconstituted solution storage guidelines", "url": "https://www.creative-peptides.com/"},
        {"title": "MedlinePlus Medical Encyclopedia (NIH) — Subcutaneous injection patient instructions; technique and site guidance", "url": "https://medlineplus.gov/ency/patientinstructions/000430.htm"},
        {"title": "Olympia Pharmacy — How to administer a subcutaneous injection; site rotation and hygiene", "url": "https://www.olympiapharmacy.com/"},
        {"title": "Endocrinology (OUP) — Chronic AOD9604 treatment in obese and β3‑AR knockout mice; receptor upregulation", "url": "https://pubmed.ncbi.nlm.nih.gov/11713213/"},
        {"title": "Gastroenterology — Drug treatment of the overweight patient; AOD‑9604 RCT summary and clinical efficacy", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Annals of Clinical and Laboratory Science (PubMed) — Effect of intra‑articular AOD9604 with hyaluronic acid in rabbit osteoarthritis model", "url": "https://pubmed.ncbi.nlm.nih.gov/26275694/"},
        {"title": "DrugBank — AOD9604 drug summary; mechanism of action, bone and metabolic effects", "url": "https://go.drugbank.com/drugs/DB14838"},
        {"title": "CDC — Vaccine administration: subcutaneous route; no aspiration required", "url": "https://www.cdc.gov/vaccines/hcp/admin/techniques.html"},
        {"title": "Pure Lab Peptides — AOD‑9604 (5 mg) product page; quality and batch documentation", "url": "https://purelabpeptides.com/product/aod-9604-5mg/"}
    ]

    benefits = [
        "Supports reductions in fat mass and increases in fat oxidation over time; clinical trials showed modest but statistically significant weight loss (approx 2.6 kg vs. 0.8 kg placebo over 12 weeks at 1 mg/day)[10].",
        "Preferential loss of abdominal fat observed, resembling the pattern seen with low‑dose hGH therapy[10].",
        "Does not meaningfully raise IGF‑1 and shows a placebo‑like safety profile in human studies; no anti‑AOD9604 antibodies detected[2][3].",
        "Emerging regenerative potential: preclinical studies suggest possible cartilage repair and bone health benefits[11][12].",
        "Generally well tolerated; occasional mild injection‑site reactions may occur with subcutaneous administration."
    ]

    side_effects = [
        "Generally well tolerated; occasional mild injection‑site reactions (redness/itch) may occur with subcutaneous administration.",
        "Unlike full‑length human growth hormone, AOD‑9604 does not meaningfully elevate IGF‑1 levels or worsen glucose tolerance, showing a placebo-like safety profile[2][3]."
    ]

    important_notes = [
        "Use new sterile insulin syringes (U‑100, 29–31 gauge); dispose in a sharps container[7].",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation and prevent lipohypertrophy[8].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Each 5 mg vial provides approximately 10 days of dosing at 500 mcg/day or 16–17 days at 300 mcg/day."
    ]

    # Load JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)

    # Find the products
    aod_data = None
    for p in products:
        if p['slug'] == target_slug:
            p['description'] = description
            p['bac_water_amount'] = "3.0 mL"
            p['concentration'] = "~1.667 mg/mL (1667 mcg/mL)"
            p['typical_dose_range'] = "300–500 mcg once daily (gradual titration)"
            p['syringe_units_note'] = "At 1.667 mg/mL, 1 unit = 0.01 mL ≈ 16.67 mcg on a U‑100 insulin syringe."
            p['storage_quick_note'] = "Lyophilized: freeze at −20 °C (−4 °F); after reconstitution, refrigerate at 2–8 °C (35.6–46.4 °F); avoid freeze–thaw cycles."
            p['administration_route'] = "Subcutaneous, once daily (typically morning fasted)."
            p['dosing_phases'] = json.dumps(dosing_phases)
            p['concentration_math'] = "5 mg ÷ 3.0 mL = ~1.667 mg/mL. To find volume: desired dose (mg) ÷ 1.667 mg/mL = mL to draw. Multiply mL × 100 for units on a U-100 syringe."
            p['reconstitution_steps'] = json.dumps(reconstitution_steps)
            p['supplies'] = json.dumps(supplies)
            p['protocol_goal'] = "Support reduction of fat mass and enhance fat oxidation over time[1][4]."
            p['protocol_schedule'] = "Daily subcutaneous injections for 8–12 weeks (extend to 16 weeks if desired)."
            p['protocol_dose_range'] = "300–500 mcg daily with gradual titration."
            p['protocol_start_dose'] = "300 mcg daily for Weeks 1–4; target 500 mcg for Weeks 5–12."
            p['protocol_target_dose'] = "500 mcg daily by Week 5 and maintain through cycle completion."
            p['storage_lyophilized'] = "Store at −20 °C (−4 °F) in dry, dark conditions; stable for 1+ year[5]."
            p['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F); use within 3–4 weeks and avoid freeze–thaw[6]. Allow vials to reach room temperature before opening."
            p['important_notes'] = json.dumps(important_notes)
            p['mechanism'] = "AOD‑9604 is a modified C‑terminal fragment of human growth hormone that retains the lipolytic (fat‑reducing) domain without the growth‑promoting effects[1]. It binds to adipose tissue and triggers breakdown of stored fat while blocking new fat storage (re‑esterification) in adipocytes[4]. At the molecular level, chronic AOD‑9604 administration upregulates β3‑adrenergic receptors in fat tissue, reversing obesity‑related suppression of these fat‑burning receptors[9]. Unlike full‑length hGH, AOD‑9604 does not meaningfully elevate IGF‑1 levels or worsen glucose tolerance, making its tolerability indistinguishable from placebo in human trials[2][3]."
            p['benefits'] = json.dumps(benefits)
            p['side_effects'] = json.dumps(side_effects)
            p['lifestyle_factors'] = "Pair with a hypocaloric, protein‑forward diet tailored to energy needs; AOD‑9604 is best viewed as a supportive aid to fat loss rather than a stand‑alone solution[10].\n\nCombine resistance training and aerobic activity to reinforce metabolic adaptations.\n\nPrioritize sleep and stress management to support adherence and recovery."
            p['injection_technique'] = "Clean the vial stopper and skin with alcohol; allow to dry completely[8].\nPinch a skinfold; insert the needle at 90° (or 45° if very little subcutaneous fat) into subcutaneous tissue[7].\nDo not aspirate for subcutaneous injections; inject slowly and steadily[13].\nRotate sites systematically (abdomen at least 2 inches from navel, thighs, upper arms) to avoid lipohypertrophy[8]."
            p['references'] = json.dumps(references, ensure_ascii=False)
            
            aod_data = p
            break
    else:
        print("AOD-9604 5mg not found in JSON")
        return

    # Save JSON
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print("Updated src/data/products.json")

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
            administration_route = ?,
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
            aod_data['description'],
            aod_data['bac_water_amount'],
            aod_data['concentration'],
            aod_data['typical_dose_range'],
            aod_data['syringe_units_note'],
            aod_data['storage_quick_note'],
            aod_data['administration_route'],
            aod_data['dosing_phases'],
            aod_data['concentration_math'],
            aod_data['reconstitution_steps'],
            aod_data['supplies'],
            aod_data['protocol_goal'],
            aod_data['protocol_schedule'],
            aod_data['protocol_dose_range'],
            aod_data['protocol_start_dose'],
            aod_data['protocol_target_dose'],
            aod_data['storage_lyophilized'],
            aod_data['storage_reconstituted'],
            aod_data['important_notes'],
            aod_data['mechanism'],
            aod_data['benefits'],
            aod_data['side_effects'],
            aod_data['lifestyle_factors'],
            aod_data['injection_technique'],
            aod_data['references'],
            target_slug
        ))
        conn.commit()
        conn.close()
        print("Updated data.db")
    else:
        print("data.db not found, skipped DB update")

if __name__ == "__main__":
    update_aod_5mg()
