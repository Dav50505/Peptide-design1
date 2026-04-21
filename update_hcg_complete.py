import json

with open('src/data/products.json', 'r') as f:
    products = json.load(f)

hcg_references = [
    {"title": "National Center for Biotechnology Information (NCBI) — Human Chorionic Gonadotropin: structure, function, and LH receptor binding mechanisms", "url": "https://www.ncbi.nlm.nih.gov/books/NBK279010/"},
    {"title": "Seminars in Reproductive Medicine — Pharmacokinetics and pharmacodynamics of HCG: extended half‑life and sustained activity", "url": "https://www.thieme-connect.com/products/ejournals/abstract/10.1055/s-2004-831899"},
    {"title": "Translational Andrology and Urology (2018) — Lee JA & Ramasamy R: Review of hCG for hypogonadal male infertility", "url": "https://tau.amegroups.org/article/view/20560/html"},
    {"title": "The Journal of Clinical Endocrinology & Metabolism (2005) — Coviello AD et al: Low‑dose hCG maintains intratesticular testosterone", "url": "https://academic.oup.com/jcem/article/90/5/2595/2836735"},
    {"title": "Male Infertility Guide — Clinical commentary on hCG dosing", "url": "https://www.maleinfertilityguide.com/hcg"},
    {"title": "Drugs.com (2025) — HCG Dosage Guide", "url": "https://www.drugs.com/dosage/human-chorionic-gonadotropin.html"},
    {"title": "Mayo Clinic — Chorionic Gonadotropin drug description", "url": "https://www.mayoclinic.org/drugs-supplements/chorionic-gonadotropin-injection-route/description/drg-20062831"},
    {"title": "University Hospitals Fertility Center — Patient instructions for low‑dose HCG", "url": "https://www.uhhospitals.org/services/fertility-center"},
    {"title": "FDA Prescribing Information — Chorionic Gonadotropin (Pregnyl/Novarel)", "url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=017020"},
    {"title": "University Hospitals Fertility Center — SC injection technique for HCG", "url": "https://www.uhhospitals.org/services/fertility-center/patient-resources"},
    {"title": "Healthline (2019) — How to Inject hCG", "url": "https://www.healthline.com/health/how-to-inject-hcg"},
    {"title": "Centers for Disease Control and Prevention (CDC) — Vaccine administration guidelines: subcutaneous injection technique", "url": "https://www.cdc.gov/vaccines/hcp/admin/admin-protocols.html"},
    {"title": "NCBI Bookshelf — Best practices for medication injection", "url": "https://www.ncbi.nlm.nih.gov/books/NBK2658/"},
    {"title": "British Journal of Clinical Pharmacology (1995) — Lijesen GK et al: Meta‑analysis on HCG for weight loss", "url": "https://onlinelibrary.wiley.com/journal/13652125"},
    {"title": "Pure Lab Peptides — HCG 5000 IU product page", "url": "https://purelabpeptides.com/products/hcg-5000-iu"}
]

for product in products:
    if product['slug'] == 'hcg-5000-iu':
        product['description'] = "Human Chorionic Gonadotropin (HCG) mimics luteinizing hormone (LH) to stimulate testosterone production. This protocol covers the 5,000 IU vial format with emphasis on 3x weekly subcutaneous dosing for testicular maintenance."
        
        product['bac_water_amount'] = "2.0 mL"
        product['concentration'] = "2,500 IU/mL"
        product['typical_dose_range'] = "500–2,000 IU per injection"
        product['syringe_units_note'] = "At 2,500 IU/mL, 1 unit = 25 IU; 20 units = 500 IU."
        product['storage_quick_note'] = "Refrigerate lyophilized (2–8 °C); refrigerate reconstituted (2–8 °C) for up to 60 days."
        product['administration_route'] = "Subcutaneous injection, 3× weekly (e.g., Mon/Wed/Fri)."
        
        product['dosing_phases'] = json.dumps([
            {
                "phase": "Standard Protocol",
                "week": "Weeks 1–12",
                "dose": "500 IU",
                "units": "20 units (0.20 mL)",
                "notes": "Intratesticular testosterone maintenance"
            },
            {
                "phase": "High-Dose Protocol",
                "week": "Weeks 1–4",
                "dose": "1,500 IU",
                "units": "60 units (0.60 mL)",
                "notes": "Post-cycle recovery phase 1"
            },
            {
                "phase": "High-Dose Protocol",
                "week": "Weeks 5–8",
                "dose": "2,000 IU",
                "units": "80 units (0.80 mL)",
                "notes": "Post-cycle recovery phase 2"
            },
            {
                "phase": "High-Dose Protocol",
                "week": "Weeks 9–12",
                "dose": "1,000 IU",
                "units": "40 units (0.40 mL)",
                "notes": "Tapering to maintenance"
            }
        ])
        
        product['concentration_math'] = "Reconstitute: Add 2.0 mL bacteriostatic water → 2,500 IU/mL concentration.\n\nQuick calculations (2,500 IU/mL):\n• 250 IU = 10 units (0.10 mL)\n• 500 IU = 20 units (0.20 mL)\n• 1,000 IU = 40 units (0.40 mL)\n• 1,500 IU = 60 units (0.60 mL)\n• 2,000 IU = 80 units (0.80 mL)"
        
        product['reconstitution_steps'] = json.dumps([
            "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid foaming or vigorous shaking.",
            "Gently swirl or roll until the powder fully dissolves (clear solution).",
            "Label vial with reconstitution date and concentration (2,500 IU/mL); refrigerate immediately at 2–8 °C (35.6–46.4 °F)."
        ])
        
        product['supplies'] = json.dumps([
            "Peptide Vials (HCG, 5000 IU each): 3-5 vials for 8-16 week protocols",
            "Insulin Syringes (U-100): 24-48 syringes (3 per week)",
            "Bacteriostatic Water (10 mL bottles): 1 10mL bottle",
            "Alcohol Swabs: 1 100-count box recommended (2 per injection)"
        ])
        
        product['protocol_goal'] = "Maintain testicular function/fertility during TRT or restore endogenous testosterone post-cycle."
        product['protocol_schedule'] = "Subcutaneous injections 3 times weekly for 8–16 weeks."
        product['protocol_dose_range'] = "Standard: 500 IU 3x/week; High-Dose Recovery: 1,500–2,500 IU 3x/week."
        
        storage = "Lyophilized: refrigerate at 2–8 °C (35.6–46.4 °F). Reconstituted: Must be refrigerated at 2–8 °C (35.6–46.4 °F). Stable for up to 60 days. Do NOT freeze."
        product['storage_lyophilized'] = "Refrigerate at 2–8 °C. Stable for up to 24 months."
        product['storage_reconstituted'] = "Refrigerate at 2–8 °C. Use within 60 days. Do NOT freeze reconstituted solution."
        
        product['important_notes'] = json.dumps([
            "Use sterile technique: new syringes, alcohol-wiped stoppers, no needle reuse.",
            "Rotate injection sites systematically (abdomen, thighs, upper arms).",
            "Inject slowly and wait 5–10 seconds before needle withdrawal.",
            "Monitor estradiol: HCG stimulates aromatase and may increase estrogen levels.",
            "Track dates, doses, and sites for protocol consistency."
        ])
        
        product['mechanism'] = "HCG is a glycoprotein hormone mimicking LH. It binds LH receptors in Leydig cells, stimulating natural testosterone production with a 36-hour half-life (vs 30 min for LH)."
        
        product['benefits'] = "Fertility Preservation during TRT\nPrevents Testicular Atrophy\nRestores Endogenous Testosterone Production\nSustained Gonadal Stimulation via Long Half-Life"
        
        product['side_effects'] = "Estradiol Elevation / Estrogen conversion\nInjection Site Reactions\nAcne or Oily Skin\nTemporary Testicular Discomfort\nRisk of Gynecomastia if unmanaged"
        
        product['lifestyle_factors'] = "Optimize sleep (7–9 hours) and manage stress to support hormonal health. Maintain adequate micronutrient intake (zinc, vitamin D, magnesium) and avoid localized testicular heat (hot tubs, tight clothing)."
        
        product['injection_technique'] = "Clean vial stopper with alcohol. Draw prescribed dose into U-100 syringe. Clean injection site (abdomen/thigh). Pinch skin, insert needle at 90° angle. Inject slowly, wait 5–10 seconds, then withdraw. Do not rub the site. Return vial to refrigerator immediately."
        
        product['references'] = json.dumps(hcg_references)

with open('src/data/products.json', 'w') as f:
    json.dump(products, f, indent=2)

print("Updated products.json with complete HCG data")
