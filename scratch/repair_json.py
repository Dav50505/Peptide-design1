import json
import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    lines = f.readlines()

# Find the broken section. We know it's around 1926.
# It currently looks like:
# **Frequency:** Administer once daily subcutaneously."
#   },
#   {
#     "id": 47,

# We want it to be valid JSON.
# The protocol string started at line 1926.

# Let's search for the line starting with '    "protocol": "# Livagen'
start_idx = -1
for i, line in enumerate(lines):
    if '    "protocol": "# Livagen' in line:
        start_idx = i
        break

if start_idx != -1:
    # We will replace the lines from start_idx to the next healthy "id": 47 or similar
    # Actually, we can just rewrite the whole Livagen protocol block correctly.
    
    new_protocol_lines = [
        '    "protocol": "# Livagen (20 mg vial) Dosage Protocol\\n## Quickstart Highlights\\nLivagen (Lys-Glu-Asp-Ala) is a synthetic tetrapeptide bioregulator studied for its effects on peptidase inhibition and epigenetic modulation in aging cells[1][4]. Preclinical research demonstrates Livagen strongly inhibits enkephalin-degrading enzymes[1] and induces heterochromatin decondensation with gene reactivation in aged cells[4]. No standardized human dosing exists; this educational protocol presents a once-daily subcutaneous approach based on analogy with similar peptide bioregulators.\\n\\n* **Reconstitute**: Add 3.0 mL bacteriostatic water \\u2192 ~6.67 mg/mL concentration.\\n* **Typical daily range**: 0.5\\u20132.0 mg once daily (gradual titration over 8\\u201312 weeks).\\n* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL \\u2248 0.0667 mg (66.7 mcg) on a U-100 insulin syringe.\\n* **Storage**: Lyophilized: freeze at \\u221220 \\u00b0C (\\u22124 \\u00b0F); after reconstitution, refrigerate at 2\\u20138 \\u00b0C (35.6\\u201346.4 \\u00b0F); avoid freeze\\u2013thaw cycles.\\n\\n## Dosing & Reconstitution Guide\\n*Educational guide for titration and reconstitution*\\n\\n### Standard Titration Approach (3 mL = 6.67 mg/mL)\\n| Phase | Daily Dose (mg) | Units (U-100) |\\n| :--- | :--- | :--- |\\n| Weeks 1\\u20132 | 0.5 mg | 7.5 units |\\n| Weeks 3\\u20134 | 0.75 mg | 11 units |\\n| Weeks 5\\u20138 | 1.0 mg | 15 units |\\n\\n**Frequency:** Administer once daily subcutaneously.",\n',
        '    "price": null,\n',
        '    "status": "active",\n',
        '    "description": "Complete reconstitution guide and dosing protocol for Mechano Growth Factor (MGF) in a 5 mg vial. This educational protocol details a daily subcutaneous titration approach designed to leverage the mechanical signaling window for satellite cell activation and tissue repair research.",\n',
        '    "image_url": null,\n',
        '    "vial_size": "20 mg"\n',
        '  },\n',
        '  {\n',
        '    "id": 47,\n'
    ]
    # Wait, I need to check what was deleted between Livagen and MGF.
    # Looking at the original failure, it seems it jumped from Livagen's protocol to ID 47's start.
    # So I should stop at "id": 47.
    
    # Let's find where MGF starts now.
    end_idx = -1
    for i in range(start_idx, len(lines)):
        if '"id": 47,' in lines[i]:
            end_idx = i
            break
            
    if end_idx != -1:
        # Replacement
        updated_lines = lines[:start_idx] + new_protocol_lines + lines[end_idx+1:]
        with open(filepath, 'w') as f:
            f.writelines(updated_lines)
        print("Successfully repaired products.json")
    else:
        print("Could not find end of broken block")
else:
    print("Could not find start of broken block")
