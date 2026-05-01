import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    products = json.load(f)

# Helper to find/replace or insert
def upsert_product(new_product):
    # Standardize all existing fields to avoid missing metadata
    template = products[0].copy()
    for key in template:
        if key not in new_product:
            new_product[key] = template[key] if key != 'id' and key != 'slug' and key != 'name' else None

    for i, p in enumerate(products):
        if p['slug'] == new_product['slug']:
            # Preserve original ID if it already exists in the file (unless it was corrupted)
            new_product['id'] = p['id']
            products[i] = new_product
            print(f"Updated product {new_product['slug']}")
            return
    # If not found, insert
    products.append(new_product)
    print(f"Added product {new_product['slug']}")

# BPC-157 + TB-500 (20 mg Blend)
bpc_20mg = {
    "name": "BPC-157 + TB-500",
    "slug": "bpc-157-tb-500-20mg-blend",
    "description": "BPC-157 (Body Protection Compound-157) is a 15-amino-acid peptide fragment derived from human gastric juice, studied for its cytoprotective and tissue-repair properties across gastrointestinal, musculoskeletal, and neurological systems[1][2]. TB-500 (Thymosin \u03b24) is a 43-amino-acid peptide involved in cell migration, angiogenesis, and wound healing[3][4]. This blend combines both peptides for synergistic tissue-repair research applications.",
    "category": "Blend",
    "dosage": "20 mg blend",
    "vial_size": "20 mg",
    "bac_water_amount": "3.0 mL",
    "concentration": "6.67 mg/mL total (3.33 mg/mL each)",
    "typical_dose_range": "500\u20131500 mcg total daily",
    "syringe_units_note": "At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg total blend on a U-100 insulin syringe.",
    "administration_route": "Subcutaneous injection, once daily.",
    "dosing_phases": json.dumps([
        {"phase": "Standard: Weeks 1\u20132 (Initial)", "dose": "500 mcg (total)", "per_injection": "250 mcg BPC + 250 mcg TB", "volume": "7.5 units (0.075 mL)"},
        {"phase": "Standard: Weeks 3\u20134 (Gradual)", "dose": "666 mcg (total)", "per_injection": "333 mcg BPC + 333 mcg TB", "volume": "10 units (0.10 mL)"},
        {"phase": "Standard: Weeks 5\u20138 (Standard)", "dose": "1,000 mcg (total)", "per_injection": "500 mcg BPC + 500 mcg TB", "volume": "15 units (0.15 mL)"},
        {"phase": "Advanced: Loading (Weeks 1\u20134)", "dose": "1,500 mcg (total)", "per_injection": "750 mcg BPC + 750 mcg TB", "volume": "22.5 units (0.225 mL)"},
        {"phase": "Advanced: Maintenance (Weeks 5\u20138)", "dose": "1,000 mcg (total)", "per_injection": "500 mcg BPC + 500 mcg TB", "volume": "15 units (0.15 mL)"}
    ]),
    "concentration_math": "20 mg total \u00f7 3.0 mL = ~6.67 mg/mL. To find injection volume: desired dose \u00f7 concentration = mL to draw. Multiply mL \u00d7 100 for units on a U-100 syringe.",
    "reconstitution_steps": json.dumps([
        "Draw 3.0 mL bacteriostatic water with a sterile syringe.",
        "Inject slowly down the vial wall; avoid foaming or vigorous shaking.",
        "Gently swirl/roll until fully dissolved (do not shake).",
        "Label with date and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light."
    ]),
    "supplies": json.dumps([
        "Peptide Vials (BPC-157 + TB-500, 20 mg blend each): 8 weeks \u2248 3 vials; 12 weeks \u2248 4 vials; 16 weeks \u2248 5 vials",
        "Insulin Syringes (U-100): Per week: 7 syringes (1/day); 8 weeks: 56 syringes; 12 weeks: 84 syringes; 16 weeks: 112 syringes",
        "Bacteriostatic Water (10 mL bottles): Use 3.0 mL per vial for reconstitution. 8 weeks (3 vials): 9 mL \u2192 1 \u00d7 10 mL bottle; 12 weeks (4 vials): 12 mL \u2192 2 \u00d7 10 mL bottles; 16 weeks (5 vials): 15 mL \u2192 2 \u00d7 10 mL bottles",
        "Alcohol Swabs: One for the vial stopper + one for the injection site each day. 8 weeks: 112 swabs; 12 weeks: 168 swabs; 16 weeks: 224 swabs",
        "Sharps container \u2014 for safe disposal of used syringes"
    ]),
    "protocol_goal": "Recovery Blend \u2014 educational dosing reference for the 20 mg blend format.",
    "protocol_schedule": "once daily subcutaneous injection.",
    "protocol_dose_range": "500\u20131500 mcg",
    "protocol_start_dose": "500 mcg",
    "protocol_target_dose": "1000 mcg",
    "storage_lyophilized": "\u221220\u00b0C (\u22124\u00b0F) \u2014 Store in freezer, protected from light and moisture. Stable for up to 24 months when properly sealed.",
    "storage_reconstituted": "2\u20138\u00b0C (36\u201346\u00b0F) \u2014 Refrigerate immediately after mixing. Use within 25\u201330 days. Do not freeze reconstituted solution.",
    "important_notes": json.dumps([
        "Both peptides are not approved for routine human use (sold for research purposes) and are banned in competitive sports[10].",
        "Use new sterile insulin syringes for each injection; dispose in a sharps container.",
        "Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[7].",
        "Inject slowly; wait a few seconds before withdrawing the needle.",
        "Document daily dose and site rotation to maintain consistency."
    ]),
    "mechanism": "BPC-157 is a stable pentadecapeptide that promotes angiogenesis, modulates nitric oxide pathways, and demonstrates broad cytoprotective effects across gastrointestinal, musculoskeletal, and neurological tissues in preclinical models[1][2]. TB-500 (Thymosin Beta-4) is an actin-sequestering peptide that promotes cell migration, wound healing, and anti-inflammatory responses[3][4]. Combining these peptides may provide complementary mechanisms for tissue repair: BPC-157 for its trophic and anti-inflammatory effects, and TB-500 for enhanced cell migration and angiogenesis[8].",
    "benefits": json.dumps([
        "May support accelerated healing of tendons, ligaments, muscles, and soft tissue injuries[1][5].",
        "Preclinical evidence suggests gastroprotective and anti-inflammatory properties for BPC-157[2].",
        "TB-500 promotes wound healing and may reduce scarring through enhanced cell migration[3]."
    ]),
    "side_effects": json.dumps([
        "Both peptides are generally well tolerated; occasional mild injection-site reactions (redness, itching) may occur with subcutaneous administration.",
        "No significant toxicity has been documented up to high doses in animal studies[11][12]."
    ]),
    "lifestyle_factors": "Prioritize adequate protein intake (1.6\u20132.2 g/kg body weight) to support tissue repair. Follow appropriate rehabilitation protocols for any injuries being addressed. Ensure adequate sleep (7\u20139 hours) to optimize recovery and tissue regeneration. Manage inflammation through balanced nutrition and stress reduction techniques.",
    "injection_technique": "Clean the vial stopper and skin with alcohol; allow to dry completely. Pinch a skinfold; insert the needle at 45\u201390\u00b0 into subcutaneous tissue[13]. Do not aspirate for subcutaneous injections; inject slowly and steadily[13]. Rotate sites systematically (abdomen at least 2 inches from navel, thighs, upper arms) to avoid lipohypertrophy[7]. Apply gentle pressure post-injection; do not rub the site.",
    "references": json.dumps([
        {"title": "PubMed", "description": "Preclinical safety evaluation of body protective compound-157, a potential drug for treating various wounds", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Current Pharmaceutical Design (PubMed)", "description": "Stable gastric pentadecapeptide BPC-157: novel therapy in gastrointestinal tract", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PMC", "description": "Utilizing developmentally essential secreted peptides such as Thymosin Beta-4 for regenerative therapies", "url": "https://pmc.ncbi.nlm.nih.gov/"},
        {"title": "Annals of the New York Academy of Sciences (PubMed)", "description": "Thymosin beta 4 and wound healing: new ideas", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "PMC", "description": "Emerging use of BPC-157 in orthopaedic sports medicine: a systematic review", "url": "https://pmc.ncbi.nlm.nih.gov/"},
        {"title": "Johns Hopkins Arthritis Center", "description": "How to give a subcutaneous injection", "url": "https://hopkinsarthritis.org/"},
        {"title": "PMC", "description": "Subcutaneous drug delivery review: pharmacologic considerations", "url": "https://pmc.ncbi.nlm.nih.gov/"},
        {"title": "ASIPP / Alternative Therapies in Health and Medicine", "description": "Intra-articular injection of BPC-157 for multiple types of knee pain", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "A4M", "description": "Thymosin Beta-4 professional monograph", "url": "https://a4m.com/"},
        {"title": "PubMed", "description": "Detection of thymosin beta-4 and related peptides in sport drug testing", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Journal of Physiology and Pharmacology (PubMed)", "description": "BPC-157 activity at very low doses without toxicity in animal studies", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "Expert Opinion on Biological Therapy (PubMed)", "description": "Thymosin beta-4 and its role in wound healing", "url": "https://pubmed.ncbi.nlm.nih.gov/"},
        {"title": "CDC", "description": "Vaccine administration: subcutaneous route (angle/site; no aspiration)", "url": "https://cdc.gov/"},
        {"title": "NCBI Bookshelf", "description": "Best practices for injection (asepsis, preparation, and administration)", "url": "https://ncbi.nlm.nih.gov/books/"},
        {"title": "Pure Lab Peptides", "description": "BPC-157 + TB-500 (20 mg blend) product page (quality and batch documentation)", "url": "https://purelabpeptides.com/"}
    ]),
    "protocol": "# BPC-157 + TB-500 (20 mg Blend) Dosage Protocol\n\nBPC-157 10mg and TB-500 10mg 20mg blend vial - BPC-157 TB-500 dosage protocol\n\n## Quickstart Highlights\nBPC-157 (Body Protection Compound-157) is a 15-amino-acid peptide fragment derived from human gastric juice, studied for its cytoprotective and tissue-repair properties across gastrointestinal, musculoskeletal, and neurological systems[1][2]. TB-500 (Thymosin \u03b24) is a 43-amino-acid peptide involved in cell migration, angiogenesis, and wound healing[3][4]. This blend combines both peptides for synergistic tissue-repair research applications.\n\n* **Reconstitute**: Add 3.0 mL bacteriostatic water \u2192 ~6.67 mg/mL total concentration (~3.33 mg/mL of each peptide).\n* **Typical daily range**: 250\u2013500 mcg BPC-157 and 250\u2013500 mcg TB-500 (500\u20131000 mcg total).\n* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL \u2248 66.7 mcg total blend on a U-100 insulin syringe.\n* **Storage**: Lyophilized: freeze at \u221220 \u00b0C (\u22124 \u00b0F); after reconstitution, refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); avoid freeze\u2013thaw cycles.\n\n## Dosing & Reconstitution Guide\n*Educational guide for reconstitution and daily dosing*\n\n\n### Standard / Gradual Approach (3 mL = ~6.67 mg/mL total)\nRoute: Subcutaneous injection, once daily[5][6]. This blend contains equal amounts of BPC-157 and TB-500 (10 mg each); every dose drawn provides a 1:1 ratio of both peptides.\n\n| Phase / Week | Daily Dose (Total Blend) | Each Peptide (mcg) | Units (mL) |\n| :--- | :--- | :--- | :--- |\n| Weeks 1\u20132 (Initial) | 500 mcg | 250 mcg BPC + 250 mcg TB-500 | 7.5 units (0.075 mL) |\n| Weeks 3\u20134 (Gradual) | 666 mcg | 333 mcg BPC + 333 mcg TB-500 | 10 units (0.10 mL) |\n| Weeks 5\u20138 (Standard) | 1,000 mcg | 500 mcg BPC + 500 mcg TB-500 | 15 units (0.15 mL) |\n\n**Frequency:** Inject once daily subcutaneously. This schedule uses 3.0 mL dilution to keep per-injection volumes \u22657.5 units for accurate measurement. Rotate injection sites systematically[7].\n\n### Reconstitution Steps\n1. Draw 3.0 mL bacteriostatic water with a sterile syringe.\n2. Inject slowly down the vial wall; avoid foaming or vigorous shaking.\n3. Gently swirl/roll until fully dissolved (do not shake).\n4. Label with date and refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F), protected from light.\n\n### Advanced / Loading Phase (Optional)\nFor acute tissue injuries, some protocols suggest a higher initial loading phase[8][9]. This approach uses higher daily doses during the first 4 weeks before tapering to maintenance. Use with caution; robust human dose-finding data remain limited.\n\n| Phase / Week | Daily Dose (Total Blend) | Each Peptide (mcg) | Units (mL) |\n| :--- | :--- | :--- | :--- |\n| Weeks 1\u20134 (Loading) | 1,500 mcg | 750 mcg BPC + 750 mcg TB-500 | 22.5 units (0.225 mL) |\n| Weeks 5\u20138 (Maintenance) | 1,000 mcg | 500 mcg BPC + 500 mcg TB-500 | 15 units (0.15 mL) |\n\n> **Note:** A small human case series combining BPC-157 and TB-500 for joint injuries reported improved outcomes at higher combined doses (4 mg BPC + 6 mg TB-500 intra-articular) compared to lower doses[8]. However, systemic subcutaneous protocols typically use the ranges above. Treatment duration is generally limited to 8\u201312 weeks before cycling off to evaluate response[9].\n\n> **Important:** This guide is for educational purposes only and is not medical advice. For research use only. Not for human consumption.\n\n\n## Supplies Needed\n*Plan based on an 8\u201316 week daily protocol with phased dosing (averaging ~800 mcg/day over the cycle).*\n\n* **Peptide Vials (BPC-157 + TB-500, 20 mg blend each)**:\n    * 8 weeks \u2248 3 vials\n    * 12 weeks \u2248 4 vials\n    * 16 weeks \u2248 5 vials\n* **Insulin Syringes (U-100)**:\n    * Per week: 7 syringes (1/day)\n    * 8 weeks: 56 syringes\n    * 12 weeks: 84 syringes\n    * 16 weeks: 112 syringes\n* **Bacteriostatic Water (10 mL bottles)**: Use 3.0 mL per vial for reconstitution.\n    * 8 weeks (3 vials): 9 mL \u2192 1 \u00d7 10 mL bottle\n    * 12 weeks (4 vials): 12 mL \u2192 2 \u00d7 10 mL bottles\n    * 16 weeks (5 vials): 15 mL \u2192 2 \u00d7 10 mL bottles\n* **Alcohol Swabs**: One for the vial stopper + one for the injection site each day.\n    * Per week: 14 swabs (2/day)\n    * 8 weeks: 112 swabs \u2192 recommend 2 \u00d7 100-count boxes\n    * 12 weeks: 168 swabs \u2192 recommend 2 \u00d7 100-count boxes\n    * 16 weeks: 224 swabs \u2192 recommend 3 \u00d7 100-count boxes\n\n<SupplierLinks\n  peptide={{ name: \"BPC-157 and TB-500 (20 mg blend) dosage protocol\", link: \"https://purelabpeptides.com/\" }}\n  syringes={{ name: \"Insulin Syringes for subcutaneous peptide injection\", link: \"https://bacteriostaticwater.com/products/easytouch-insulin-syringes-29g-1cc-1-2-box-of-100?_pos=2&_sid=c7f99992a&_ss=r\" }}\n  water={{ name: \"Bacteriostatic water 10ml for peptide reconstitution\", link: \"https://bacteriostaticwater.com/products/bacteriostatic-water-10ml?_pos=1&_sid=2dce13ce1&_ss=r\" }}\n  swabs={{ name: \"EasyTouch alcohol prep pads for injection site sterilization\", link: \"https://bacteriostaticwater.com/products/easytouch-alcohol-prep-pads-medium-2-ply-box-of-100?_pos=1&_sid=12e7cc736&_ss=r\" }}\n/>\n\n\n## Protocol Overview\n*Concise summary of the once-daily regimen.*\n\n* **Goal**: Support tissue repair, wound healing, and recovery from musculoskeletal injuries[1][3].\n* **Schedule**: Daily subcutaneous injections for 8\u201312 weeks (extend to 16 weeks if needed).\n* **Dose Range**: 500\u20131,500 mcg total blend daily (250\u2013750 mcg of each peptide).\n* **Reconstitution**: 3.0 mL per 20 mg vial (~6.67 mg/mL) for accurate unit measurements.\n* **Storage**: Lyophilized frozen; reconstituted refrigerated; avoid repeated freeze\u2013thaw.\n\n## Dosing Protocol\n*Suggested daily phased approach.*\n\n* **Start**: 500 mcg total daily (250 mcg each peptide) for Weeks 1\u20132.\n* **Titrate**: Increase to 666\u20131000 mcg daily for Weeks 3\u20138.\n* **Frequency**: Once per day (subcutaneous).\n* **Cycle Length**: 8\u201312 weeks; optional extension to 16 weeks.\n\n## Storage Instructions\n*Proper storage preserves peptide quality and stability.*\n\n* **Lyophilized**: Store at \u221220 \u00b0C (\u22124 \u00b0F) in dry, dark conditions; minimize moisture exposure.\n* **Reconstituted**: Refrigerate at 2\u20138 \u00b0C (35.6\u201346.4 \u00b0F); use within 4\u20136 weeks; avoid freeze\u2013thaw.\n* Allow vials to reach room temperature before opening to reduce condensation uptake.\n\n## Important Notes\n*Practical considerations for consistency and safety.*\n\n* Both peptides are not approved for routine human use (sold for research purposes) and are banned in competitive sports[10].\n* Use new sterile insulin syringes for each injection; dispose in a sharps container.\n* Rotate injection sites (abdomen, thighs, upper arms) to reduce local irritation[7].\n* Inject slowly; wait a few seconds before withdrawing the needle.\n* Document daily dose and site rotation to maintain consistency.\n\n## How This Works\nBPC-157 is a stable pentadecapeptide that promotes angiogenesis, modulates nitric oxide pathways, and demonstrates broad cytoprotective effects across gastrointestinal, musculoskeletal, and neurological tissues in preclinical models[1][2]. It has shown activity at very low doses (nanogram to microgram per kilogram) without demonstrable toxicity in animal studies[11].\n\nTB-500 (Thymosin Beta-4) is an actin-sequestering peptide that promotes cell migration, wound healing, and anti-inflammatory responses[3][4]. It is well-tolerated in animal and early clinical studies, even at multi-milligram doses[12].\n\nCombining these peptides may provide complementary mechanisms for tissue repair: BPC-157 for its trophic and anti-inflammatory effects, and TB-500 for enhanced cell migration and angiogenesis[8].\n\n\n## Potential Benefits & Side Effects\n*Observations from preclinical and limited clinical literature.*\n\n* May support accelerated healing of tendons, ligaments, muscles, and soft tissue injuries[1][5].\n* Preclinical evidence suggests gastroprotective and anti-inflammatory properties for BPC-157[2].\n* TB-500 promotes wound healing and may reduce scarring through enhanced cell migration[3].\n* Both peptides are generally well tolerated; occasional mild injection-site reactions (redness, itching) may occur with subcutaneous administration.\n* No significant toxicity has been documented up to high doses in animal studies[11][12].\n\n## Lifestyle Factors\n*Complementary strategies for optimal recovery outcomes.*\n\n* Prioritize adequate protein intake (1.6\u20132.2 g/kg body weight) to support tissue repair.\n* Follow appropriate rehabilitation protocols for any injuries being addressed.\n* Ensure adequate sleep (7\u20139 hours) to optimize recovery and tissue regeneration.\n* Manage inflammation through balanced nutrition and stress reduction techniques.\n\n## Injection Technique\n*General subcutaneous guidance from clinical best-practice resources[6][7].*\n\n1. Clean the vial stopper and skin with alcohol; allow to dry completely.\n2. Pinch a skinfold; insert the needle at 45\u201390\u00b0 into subcutaneous tissue[13].\n3. Do not aspirate for subcutaneous injections; inject slowly and steadily[13].\n4. Rotate sites systematically (abdomen at least 2 inches from navel, thighs, upper arms, flank) to avoid lipohypertrophy[7].\n5. Apply gentle pressure post-injection; do not rub the site.\n\n**Recommended Source**\nWe recommend Pure Lab Peptides for high-purity BPC-157 + TB-500 (20 mg blend).\n\n**Why Pure Lab Peptides?**\n* High-purity, third-party-tested lots with batch COAs.\n* Consistent, ISO-aligned handling and documentation.\n* Reliable fulfillment to maintain cold-chain integrity.\n[Shop at Pure Lab Peptides](https://purelabpeptides.com/)\n\n\n**Important Note**\nThis content is for educational purposes only and is not medical advice.\n\n\n## References\n\n1. **PubMed** \u2014 Preclinical safety evaluation of body protective compound-157, a potential drug for treating various wounds\n2. **Current Pharmaceutical Design (PubMed)** \u2014 Stable gastric pentadecapeptide BPC-157: novel therapy in gastrointestinal tract\n3. **PMC** \u2014 Utilizing developmentally essential secreted peptides such as Thymosin Beta-4 for regenerative therapies\n4. **Annals of the New York Academy of Sciences (PubMed)** \u2014 Thymosin beta 4 and wound healing: new ideas\n5. **PMC** \u2014 Emerging use of BPC-157 in orthopaedic sports medicine: a systematic review\n6. **Johns Hopkins Arthritis Center** \u2014 How to give a subcutaneous injection\n7. **PMC** \u2014 Subcutaneous drug delivery review: pharmacologic considerations\n8. **ASIPP / Alternative Therapies in Health and Medicine** \u2014 Intra-articular injection of BPC-157 for multiple types of knee pain\n9. **A4M** \u2014 Thymosin Beta-4 professional monograph\n10. **PubMed** \u2014 Detection of thymosin beta-4 and related peptides in sport drug testing\n11. **Journal of Physiology and Pharmacology (PubMed)** \u2014 BPC-157 activity at very low doses without toxicity in animal studies\n12. **Expert Opinion on Biological Therapy (PubMed)** \u2014 Thymosin beta-4 and its role in wound healing\n13. **CDC** \u2014 Vaccine administration: subcutaneous route (angle/site; no aspiration)\n14. **NCBI Bookshelf** \u2014 Best practices for injection (asepsis, preparation, and administration)\n15. **Pure Lab Peptides** \u2014 BPC-157 + TB-500 (20 mg blend) product page (quality and batch documentation)\n"
}

upsert_product(bpc_20mg)

with open(filepath, 'w') as f:
    json.dump(products, f, indent=2)

print("Product BPC-157 + TB-500 (20 mg blend) updated successfully.")
