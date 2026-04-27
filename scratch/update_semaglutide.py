
import json

def update_product():
    path = "/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json"
    
    with open(path, "r", encoding="utf-8") as f:
        products = json.load(f)
    
    # Target ID 70
    product_id = 70
    
    product_data = {
        "id": 70,
        "name": "Semaglutide",
        "slug": "semaglutide-5mg",
        "category": "GLP-1 Receptor Agonist",
        "dosage": "5 mg vial",
        "price": None,
        "status": "active",
        "description": "Semaglutide is a glucagon-like peptide-1 (GLP-1) receptor agonist with a prolonged half-life of approximately 7 days[1], approved for chronic weight management and glycemic control. The extended half-life enables once-weekly subcutaneous dosing, which is the standard clinical approach[1]. This educational protocol presents a gradual weekly titration from 0.25 mg up to a maintenance dose of 2.4 mg over 16+ weeks, using a practical dilution for precise insulin-syringe measurements.",
        "vial_size": "5 mg",
        "bac_water_amount": "2.0 mL",
        "concentration": "2.5 mg/mL",
        "typical_dose_range": "250\u20132400 mcg (0.25\u20132.4 mg)",
        "syringe_units_note": "At 2.5 mg/mL, 1 unit = 0.01 mL \u2248 25 mcg on a U-100 insulin syringe.",
        "storage_quick_note": "Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F) and use within 28 days.",
        "administration_route": "Subcutaneous, once weekly",
        "dosing_phases": json.dumps([
            {"phase": "Weeks 1\u20134", "dose": "250 mcg (0.25 mg)", "volume": "10 units (0.10 mL)"},
            {"phase": "Weeks 5\u20138", "dose": "500 mcg (0.5 mg)", "volume": "20 units (0.20 mL)"},
            {"phase": "Weeks 9\u201312", "dose": "1000 mcg (1.0 mg)", "volume": "40 units (0.40 mL)"},
            {"phase": "Weeks 13\u201316", "dose": "1700 mcg (1.7 mg)", "volume": "68 units (0.68 mL)"},
            {"phase": "Weeks 17+ (Maintenance)", "dose": "2400 mcg (2.4 mg)", "volume": "96 units (0.96 mL)"}
        ]),
        "concentration_math": "5 mg \u00f7 2.0 mL = 2.5 mg/mL. To find injection volume: desired dose \u00f7 concentration = mL to draw. Multiply mL \u00d7 100 for units on a U-100 syringe. Note: We use 2.0 mL reconstitution to keep the highest maintenance dose under 1.0 mL per injection.",
        "reconstitution_steps": json.dumps([
            "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall to minimize foaming; avoid shaking.",
            "Gently swirl or roll the vial until the powder is fully dissolved.",
            "Label the vial with the reconstitution date and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light.",
            "Use reconstituted solution within 28 days for maximum potency and safety[8]."
        ]),
        "supplies": json.dumps([
            "**Peptide Vials (Semaglutide, 5 mg each)**: 8 weeks \u2248 1 vial (3 mg total used), 12 weeks \u2248 2 vials (7 mg total used), 16 weeks \u2248 3 vials (13.8 mg total used), 20 weeks \u2248 5 vials (23.4 mg total used)",
            "**Insulin Syringes (U-100)**: Per week: 1 syringe. 8 weeks: 8 syringes, 12 weeks: 12 syringes, 16 weeks: 16 syringes, 20 weeks: 20 syringes",
            "**Bacteriostatic Water (10 mL bottles)**: Use ~2.0 mL per vial for reconstitution. 8 weeks (1 vial): 2 mL \u2192 1 \u00d7 10 mL bottle, 12 weeks (2 vials): 4 mL \u2192 1 \u00d7 10 mL bottle, 16 weeks (3 vials): 6 mL \u2192 1 \u00d7 10 mL bottle, 20 weeks (5 vials): 10 mL \u2192 1 \u00d7 10 mL bottle",
            "**Alcohol Swabs**: One for the vial stopper + one for the injection site each week. 8 weeks: 16 swabs, 12 weeks: 24 swabs, 16 weeks: 32 swabs, 20 weeks: 40 swabs \u2192 recommend 1 \u00d7 100-count box"
        ]),
        "protocol_goal": "Support chronic weight management through GLP-1 receptor activation, leading to reduced appetite and improved metabolic parameters[1].",
        "protocol_schedule": "Weekly subcutaneous injections for 16\u201320+ weeks with gradual dose escalation.",
        "protocol_dose_range": "250 mcg (0.25 mg) to 2400 mcg (2.4 mg) weekly.",
        "protocol_start_dose": "250 mcg (0.25 mg) once weekly for Weeks 1\u20134.",
        "protocol_target_dose": "2400 mcg (2.4 mg) once weekly as target maintenance dose.",
        "storage_lyophilized": "Store at \u221220 \u00b0C (\u22124 \u00b0F) in a cool, dry place protected from light. Short-term (under a few months) 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F) refrigeration is acceptable[7]. Avoid humidity.",
        "storage_reconstituted": "Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F) and do not freeze[8]. Use within 28 days. Discard solution after approximately 4 weeks[9].",
        "important_notes": json.dumps([
            "Use new sterile insulin syringes for each injection; dispose in a proper sharps container[11].",
            "Rotate injection sites systematically (abdomen, thighs, upper arms) to reduce local irritation and avoid lipohypertrophy[10].",
            "Inject slowly and steadily; wait a few seconds before withdrawing the needle to ensure complete delivery.",
            "Administer on the same day each week for consistency; if a dose is missed, take it as soon as possible within 5 days of the missed dose[4].",
            "GLP-1 receptor agonists may cause gastrointestinal side effects (nausea, vomiting); gradual dose escalation helps minimize these effects[1][3]."
        ]),
        "mechanism": "Semaglutide is a GLP-1 receptor agonist with 94% sequence homology to native human GLP-1[4]. It promotes weight loss through multiple mechanisms: reducing appetite and food intake via central nervous system effects, slowing gastric emptying, and improving glycemic control through glucose-dependent insulin secretion[1][3]. The extended half-life of approximately 7 days is due to albumin binding and resistance to DPP-4 degradation, enabling convenient once-weekly dosing[1]. Clinical trials have demonstrated significant weight loss (mean 10\u201315% body weight reduction) in individuals with obesity when combined with lifestyle interventions[1][5].",
        "benefits": json.dumps([
            "Significant weight loss (mean 10\u201315% body weight reduction in clinical trials at 2.4 mg weekly dose) when combined with lifestyle modifications[1][5].",
            "Improved glycemic control through enhanced glucose-dependent insulin secretion and reduced glucagon secretion[3].",
            "Reduced appetite and food intake via central nervous system GLP-1 receptor activation[1].",
            "Cardiovascular benefits demonstrated in outcome trials, including reduced risk of major adverse cardiovascular events[6].",
            "Convenient once-weekly dosing improves adherence compared to daily regimens[1]."
        ]),
        "side_effects": json.dumps([
            "Gastrointestinal effects (most common): nausea, vomiting, diarrhea, constipation, abdominal pain\u2014typically mild to moderate and decreasing with gradual dose escalation[1][3].",
            "Injection-site reactions: redness, swelling, or irritation (generally mild and transient)[11].",
            "Hypoglycemia risk (when combined with insulin or sulfonylureas)\u2014less common with Semaglutide monotherapy due to glucose-dependent mechanism[3].",
            "Rare serious adverse events: pancreatitis, gallbladder disease, acute kidney injury; thyroid C-cell tumors observed in rodent studies (relevance to humans uncertain)[4]."
        ]),
        "lifestyle_factors": "**Maintain a balanced, calorie-controlled diet** with adequate protein intake (1.2\u20131.6 g/kg body weight) to preserve lean muscle mass during weight loss.\n\n**Combine regular physical activity** including both resistance training (2\u20133 days per week) and aerobic exercise (150+ minutes per week) to reinforce metabolic adaptations and improve body composition.\n\n**Prioritize consistent sleep** (7\u20139 hours nightly) and effective stress management to support adherence and metabolic health.\n\n**Stay well-hydrated** (8\u201310 glasses of water daily), especially if experiencing gastrointestinal side effects.\n\n**Monitor progress** through regular weigh-ins, body measurements, photos, and consultation with healthcare providers.",
        "injection_technique": "1. Clean the vial stopper and chosen skin site with separate alcohol swabs; allow both to dry completely before proceeding[11].\n2. Pinch a fold of skin between your fingers; insert the needle at a 45\u201390\u00b0 angle into the subcutaneous tissue (fatty layer, not muscle)[10][12].\n3. **Do not aspirate** (pull back the plunger) when giving a subcutaneous injection[10].\n4. Inject the solution slowly and steadily; wait at least 6 seconds after injection before withdrawing the needle to ensure complete delivery and minimize leakage.\n5. Withdraw the needle and apply light pressure with a clean swab; avoid rubbing vigorously.\n6. **Rotate injection sites systematically** (abdomen, thighs, upper arms) with each weekly injection to prevent lipohypertrophy and maintain consistent absorption[11]. The abdomen is the preferred site for most consistent absorption.\n7. Dispose of used syringes and needles immediately in a proper FDA-approved sharps container[12].",
        "references": json.dumps([
            {"title": "PMC \u2013 Once-Weekly Semaglutide for Weight Management: A Clinical Review", "description": "Comprehensive review of Semaglutide\u2019s mechanism, efficacy, and safety in weight management (clinical data, half-life, GLP-1 receptor activation, weekly dosing)", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8589135/"},
            {"title": "PubMed \u2013 Semaglutide for Weight Loss in Obesity", "description": "Clinical trial data on Semaglutide efficacy and safety for chronic weight management", "url": "https://pubmed.ncbi.nlm.nih.gov/33567185/"},
            {"title": "NCBI Bookshelf \u2013 Semaglutide (StatPearls)", "description": "Comprehensive pharmacology, clinical uses, dosing strategies, adverse effects, and contraindications for Semaglutide", "url": "https://www.ncbi.nlm.nih.gov/books/NBK602500/"},
            {"title": "Mayo Clinic \u2013 Semaglutide (Subcutaneous Route)", "description": "Clinical guidance on Semaglutide administration, side effects, dosing, and patient information including weekly protocol", "url": "https://www.mayoclinic.org/drugs-supplements/semaglutide-subcutaneous-route/description/drg-20406730"},
            {"title": "PMC \u2013 Semaglutide 2.4 mg for Weight Loss: Clinical Evidence", "description": "Evidence-based review of Semaglutide 2.4 mg weekly maintenance dosing and clinical outcomes in obesity treatment", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9486491/"},
            {"title": "PubMed \u2013 Cardiovascular Outcomes with Semaglutide", "description": "Long-term cardiovascular safety and benefits observed in Semaglutide clinical trials", "url": "https://pubmed.ncbi.nlm.nih.gov/27633186/"},
            {"title": "Dripdok \u2013 The Ultimate Guide to Storing Peptides", "description": "Best practices for peptide storage: temperature requirements, lyophilized vs. reconstituted storage, avoiding degradation", "url": "https://dripdok.com/blogs/news/how-to-store-peptides"},
            {"title": "Wittmer Rejuvenation Clinic \u2013 How to Mix Semaglutide with Bacteriostatic Water", "description": "Practical guide for reconstituting Semaglutide with bacteriostatic water, storage after reconstitution, and 28-day use guidelines", "url": "https://wittmerrejuvenation.com/mixing-semaglutide/"},
            {"title": "Prime Peptides \u2013 How Much Bacteriostatic Water to Add to Peptides", "description": "Guidelines for bacteriostatic water reconstitution volumes, concentration calculations, and 28-day shelf life after opening", "url": "https://primepeptides.com/mixing-reconstitution/"},
            {"title": "CDC \u2013 Vaccine Administration: Subcutaneous Route", "description": "Clinical guidelines for subcutaneous injection technique, angle of insertion, site selection, and no-aspiration protocol", "url": "https://www.cdc.gov/vaccines/hcp/admin/resource-library/subcutaneous-injections.html"},
            {"title": "Johns Hopkins Arthritis Center \u2013 How to Give a Subcutaneous Injection", "description": "Step-by-step patient education on subcutaneous injection technique, site rotation, hygiene, and disposal", "url": "https://www.hopkinsarthritis.org/patient-education/drug-information/how-to-give-a-subcutaneous-injection/"},
            {"title": "CDC \u2013 How to Administer Intramuscular and Subcutaneous Vaccine Injections", "description": "Comprehensive injection technique guidelines, safety protocols, sharps disposal, and site-specific recommendations", "url": "https://www.cdc.gov/vaccines/hcp/admin/downloads/IM-Subcut-Injections.pdf"},
            {"title": "NCBI Bookshelf \u2013 Best Practices for Injection Administration", "description": "Clinical best practices for aseptic technique, injection preparation, administration, and post-injection care", "url": "https://www.ncbi.nlm.nih.gov/books/NBK2684/"},
            {"title": "PMC \u2013 Subcutaneous Drug Injection: Pharmacologic Considerations", "description": "Review of subcutaneous route pharmacology, absorption kinetics, and clinical considerations for drug delivery", "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5439198/"},
            {"title": "Pure Lab Peptides", "description": "Semaglutide (5 mg) product page: quality documentation, batch COAs, and research-grade peptide sourcing", "url": "View Source"}
        ]),
        "protocol": "# Semaglutide (5 mg Vial) Dosage Protocol\n\nSemaglutide is a glucagon-like peptide-1 (GLP-1) receptor agonist with a prolonged half-life of approximately 7 days[1], approved for chronic weight management and glycemic control. The extended half-life enables once-weekly subcutaneous dosing, which is the standard clinical approach[1]. This educational protocol presents a gradual weekly titration from 0.25 mg up to a maintenance dose of 2.4 mg over 16+ weeks, using a practical dilution for precise insulin-syringe measurements.\n\n### Quickstart Highlights\n* **Reconstitute**: Add 2.0 mL bacteriostatic water \u2192 ~2.5 mg/mL concentration.\n* **Weekly dose range**: 250\u20132400 mcg (0.25\u20132.4 mg) once weekly (gradual escalation protocol).\n* **Easy measuring**: At 2.5 mg/mL, 1 unit = 0.01 mL \u2248 25 mcg on a U-100 insulin syringe.\n* **Storage**: Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F) and use within 28 days.\n\n---\n\n## 1. Reconstitution & Concentration Math\nStandardizing the concentration at **2.5 mg/mL** ensures manageable injection volumes even at higher maintenance doses.\n\n1. **Vial size**: 5 mg Semaglutide (lyophilized powder).\n2. **Diluent**: Add 2.0 mL bacteriostatic water.\n3. **Resulting concentration**: 2.5 mg/mL (25 mcg per unit on a U-100 syringe).\n\n**Measurement Guide (U-100 Syringe)**:\n* **4 units (0.04 mL)** = 100 mcg\n* **10 units (0.10 mL)** = 250 mcg (0.25 mg)\n* **20 units (0.20 mL)** = 500 mcg (0.50 mg)\n* **40 units (0.40 mL)** = 1000 mcg (1.0 mg)\n* **96 units (0.96 mL)** = 2400 mcg (2.4 mg)\n\n---\n\n## 2. Educational Dosing Protocol\nThis 16+ week gradual titration schedule is designed to minimize gastrointestinal side effects while supporting research into weight management and metabolic health.\n\n| Phase | Duration | Weekly Dose | Volume (at 2.5 mg/mL) |\n| :--- | :--- | :--- | :--- |\n| **Phase 1: Initial** | Weeks 1\u20134 | 250 mcg (0.25 mg) | 10 units (0.10 mL) |\n| **Phase 2: Escalation** | Weeks 5\u20138 | 500 mcg (0.5 mg) | 20 units (0.20 mL) |\n| **Phase 3: Escalation** | Weeks 9\u201312 | 1000 mcg (1.0 mg) | 40 units (0.40 mL) |\n| **Phase 4: Escalation** | Weeks 13\u201316 | 1700 mcg (1.7 mg) | 68 units (0.68 mL) |\n| **Phase 5: Maintenance** | Week 17+ | 2400 mcg (2.4 mg) | 96 units (0.96 mL) |\n\n**Frequency**: Administer once weekly on the same day each week.\n**Administration Route**: Subcutaneous (SC) injection.\n\n---\n\n## 3. Mechanism of Action\nSemaglutide is a GLP-1 receptor agonist with 94% sequence homology to native human GLP-1[4]. It promotes weight loss through multiple mechanisms:\n* **Appetite Regulation**: Reducing appetite and food intake via central nervous system effects.\n* **Gastric Emptying**: Slowing the rate at which the stomach empties.\n* **Glycemic Control**: Improving insulin secretion and suppressing glucagon in a glucose-dependent manner.\n\nThe extended half-life (\u2248 7 days) is achieved through albumin binding and resistance to DPP-4 degradation, enabling once-weekly dosing.\n\n---\n\n## 4. Supply Planning (Protocol Logistics)\nPlanning supplies ensures consistency and aseptic technique throughout the protocol.\n\n| Item | 8-Week Protocol | 12-Week Protocol | 16-Week Protocol |\n| :--- | :--- | :--- | :--- |\n| **Semaglutide (5 mg)** | 1 vial | 2 vials | 3 vials |\n| **Insulin Syringes** | 8 | 12 | 16 |\n| **Bac. Water (10 mL)** | 1 bottle | 1 bottle | 1 bottle |\n| **Alcohol Swabs** | 16 | 24 | 32 |\n\n---\n\n## 5. Storage & Handling\n* **Lyophilized**: Store at \u221220 \u00b0C (\u22124 \u00b0F) for long-term stability. Protect from light.\n* **Reconstituted**: Store at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); stable for up to 28 days. Do not freeze.\n* **Handling**: Gently swirl or roll to dissolve; do not shake the vial vigorously.\n\n---\n\n## 6. References\n1. **PMC**. Once-Weekly Semaglutide for Weight Management: A Clinical Review.\n2. **PubMed**. Semaglutide for Weight Loss in Obesity.\n3. **NCBI Bookshelf**. Semaglutide (StatPearls).\n4. **Mayo Clinic**. Semaglutide (Subcutaneous Route).\n5. **PMC**. Semaglutide 2.4 mg for Weight Loss: Clinical Evidence."
    }
    
    # Update the product in the list
    updated = False
    for i, p in enumerate(products):
        if p.get("id") == product_id:
            products[i] = product_data
            updated = True
            break
    
    if updated:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(products, f, indent=2, ensure_ascii=False)
        print(f"Successfully updated product {product_id} (Semaglutide 5mg)")
    else:
        print(f"Product {product_id} not found.")

if __name__ == "__main__":
    update_product()
