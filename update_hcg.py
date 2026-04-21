import json
import os

with open('src/data/products.json', 'r') as f:
    products = json.load(f)

for product in products:
    if product['id'] == 33 and product['name'] == 'HCG':
        product['description'] = "Complete reconstitution guide and dosing protocol for HCG in a 5,000 IU vial. Includes concentration math, injection technique, and storage requirements."
        
        product['bac_water_amount'] = "2.0 mL"
        product['concentration'] = "2,500 IU/mL"
        product['typical_dose_range'] = "500–1,500 IU"
        product['syringe_units_note'] = "At 2,500 IU/mL, 20 units (0.20 mL) = 500 IU."
        product['storage_quick_note'] = "Lyophilized: refrigerate at 2–8 °C. After reconstitution: refrigerate at 2–8 °C, use within 60 days."
        product['administration_route'] = "Subcutaneous injection 3× weekly."
        
        product['dosing_phases'] = json.dumps([
            {
                "phase": "Standard Maintenance",
                "duration": "Weeks 1–12",
                "dose": "500 IU (20 units)",
                "frequency": "3× weekly"
            },
            {
                "phase": "High-Dose Recovery",
                "duration": "Weeks 1–4",
                "dose": "1,500 IU (60 units)",
                "frequency": "3× weekly"
            },
            {
                "phase": "High-Dose Recovery",
                "duration": "Weeks 5–8",
                "dose": "2,000 IU (80 units)",
                "frequency": "3× weekly"
            },
            {
                "phase": "High-Dose Recovery Maintenance",
                "duration": "Weeks 9–12",
                "dose": "1,000 IU (40 units)",
                "frequency": "3× weekly"
            }
        ])
        
        product['concentration_math'] = "Reconstitute with 2.0 mL bacteriostatic water → 2,500 IU/mL.\nDosing Calculations:\n250 IU = 10 units (0.10 mL)\n500 IU = 20 units (0.20 mL)\n1,000 IU = 40 units (0.40 mL)"
        
        product['reconstitution_steps'] = json.dumps([
            "Draw 2.0 mL bacteriostatic water with a sterile syringe.",
            "Inject slowly down the vial wall; avoid foaming or vigorous shaking.",
            "Gently swirl or roll until the powder fully dissolves (clear solution).",
            "Label vial with reconstitution date and concentration (2,500 IU/mL); refrigerate immediately at 2–8 °C (35.6–46.4 °F)."
        ])
        
        product['supplies'] = json.dumps([
            "Peptide Vials (HCG, 5000 IU each): 3-5 vials depending on protocol length (8-16 weeks)",
            "Insulin Syringes (U-100): 3 syringes per week (Mon/Wed/Fri)",
            "Bacteriostatic Water (10 mL bottles): 1 10mL bottle per 5 vials (2.0 mL/vial)",
            "Alcohol Swabs: 6 swabs per week (2 per injection day)"
        ])
        
        product['protocol_goal'] = "Maintain testicular function and fertility during TRT or restore endogenous testosterone production post-cycle."
        product['protocol_schedule'] = "Subcutaneous injections 3 times weekly for 8–16 weeks."
        product['protocol_dose_range'] = "Standard maintenance: 500 IU per injection (1,500 IU/week); high-dose recovery: 1,500–2,500 IU per injection."
        product['protocol_start_dose'] = "500 IU 3x weekly"
        product['protocol_target_dose'] = "500-1500 IU 3x weekly depending on phase"
        
        product['storage_lyophilized'] = "Refrigerate at 2–8 °C (35.6–46.4 °F). Can be stored at room temperature but refrigeration is preferred for long-term storage."
        product['storage_reconstituted'] = "Refrigerate at 2–8 °C (35.6–46.4 °F). Stable for up to 60 days when using bacteriostatic water. Do NOT freeze."
        
        product['important_notes'] = json.dumps([
            "Use new sterile insulin syringes; wipe vial stopper with alcohol before each draw; never reuse needles.",
            "Rotate between abdomen (2+ inches from navel), outer thighs, and upper arms to prevent irritation.",
            "Inject slowly; wait 5–10 seconds before withdrawing needle to ensure full dispersal.",
            "Consider periodic testosterone and estradiol testing; HCG can increase estradiol conversion.",
            "Track injection dates, doses, and sites for consistency throughout the protocol."
        ])
        
        product['mechanism'] = "HCG is a glycoprotein hormone structurally similar to luteinizing hormone (LH). It binds to the same LH receptors in testicular Leydig cells, stimulating endogenous testosterone production. Unlike endogenous LH (which has a 30-minute half-life), HCG's extended 36-hour half-life provides sustained gonadal stimulation."
        
        product['benefits'] = "Fertility Preservation: Maintains intratesticular testosterone and spermatogenesis during TRT.\nTesticular Size: Prevents or reverses testicular atrophy associated with exogenous testosterone use.\nTestosterone Recovery: Restores endogenous testosterone production in hypogonadotropic hypogonadism or post-cycle scenarios.\nHormonal Balance: Provides physiologic downstream hormone production (pregnenolone, DHEA)."
        
        product['side_effects'] = "Estradiol Elevation: HCG stimulates testicular aromatase, potentially increasing estradiol.\nInjection Site Reactions: Mild redness, swelling, or discomfort.\nAcne/Oily Skin: Due to increased testosterone and estradiol production.\nTesticular Discomfort: Occasional aching or sensitivity as dormant Leydig cells reactivate.\nGynecomastia Risk: Rare but possible if estradiol becomes significantly elevated."
        
        product['lifestyle_factors'] = "Sleep Optimization: Aim for 7–9 hours of quality sleep.\nStress Management: Manage chronic stress to avoid elevated cortisol.\nNutrition: Maintain adequate dietary fats, sufficient protein and micronutrient intake (zinc, vitamin D, magnesium).\nExercise: Resistance training supports anabolic hormone production.\nAvoid Testicular Heat: Minimize hot tub/sauna use, tight underwear."
        
        product['injection_technique'] = "Wash hands thoroughly. Remove HCG vial from refrigerator; wipe rubber stopper with alcohol swab and allow to dry. Draw prescribed dose into insulin syringe; tap out air bubbles. Select injection site (Abdomen, outer thigh, or back of upper arm) and clean with alcohol swab. Pinch a fold of skin. Insert needle at 90-degree angle (straight in). Do NOT aspirate. Slowly depress plunger. Wait 5–10 seconds after injecting, then withdraw needle. Gently press injection site with clean cotton or gauze."
        
        product['references'] = json.dumps([
            {
                "title": "National Center for Biotechnology Information (NCBI) — Human Chorionic Gonadotropin",
                "url": "https://www.ncbi.nlm.nih.gov/"
            },
            {
                "title": "The Journal of Clinical Endocrinology & Metabolism (2005) — Low-dose hCG maintains intratesticular testosterone",
                "url": "https://academic.oup.com/jcem"
            }
        ])

with open('src/data/products.json', 'w') as f:
    json.dump(products, f, indent=2)

print("Updated products.json")
