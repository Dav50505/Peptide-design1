import os

filepath = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

with open(filepath, 'r') as f:
    lines = f.readlines()

new_lines = []
found_livagen = False
for i, line in enumerate(lines):
    if '    "protocol": "# Livagen' in line:
        # Replace the entire broken block starting here.
        # We'll replace lines from here until we see '"name": "MGF"'
        
        # We'll use a clean block for Livagen
        livagen_block = [
            '    "protocol": "# Livagen (20 mg vial) Dosage Protocol\\n## Quickstart Highlights\\nLivagen (Lys-Glu-Asp-Ala) is a synthetic tetrapeptide bioregulator studied for its effects on peptidase inhibition and epigenetic modulation in aging cells[1][4]. Preclinical research demonstrates Livagen strongly inhibits enkephalin-degrading enzymes[1] and induces heterochromatin decondensation with gene reactivation in aged cells[4]. No standardized human dosing exists; this educational protocol presents a once-daily subcutaneous approach based on analogy with similar peptide bioregulators.\\n\\n* **Reconstitute**: Add 3.0 mL bacteriostatic water \\u2192 ~6.67 mg/mL concentration.\\n* **Typical daily range**: 0.5\\u20132.0 mg once daily (gradual titration over 8\\u201312 weeks).\\n* **Easy measuring**: At 6.67 mg/mL, 1 unit = 0.01 mL \\u2248 0.0667 mg (66.7 mcg) on a U-100 insulin syringe.\\n* **Storage**: Lyophilized: freeze at \\u221220 \\u00b0C (\\u22124 \\u00b0F); after reconstitution, refrigerate at 2\\u20138 \\u00b0C (35.6\\u201346.4 \\u00b0F); avoid freeze\\u2013thaw cycles.\\n\\n## Dosing & Reconstitution Guide\\n*Educational guide for titration and reconstitution*\\n\\n### Standard Titration Approach (3 mL = 6.67 mg/mL)\\n| Phase | Daily Dose (mg) | Units (U-100) |\\n| :--- | :--- | :--- |\\n| Weeks 1\\u20132 | 0.5 mg | 7.5 units |\\n| Weeks 3\\u20134 | 0.75 mg | 11 units |\\n| Weeks 5\\u20138 | 1.0 mg | 15 units |\\n\\n**Frequency:** Administer once daily subcutaneously.",\n',
            '    "price": null,\n',
            '    "status": "active",\n',
            '    "vial_size": "20 mg"\n',
            '  },\n',
            '  {\n',
            '    "id": 47,\n'
        ]
        new_lines.extend(livagen_block)
        found_livagen = True
        
        # Now we need to find where the NEXT stable start is.
        # Previously line 1927 was '"name": "MGF"'.
        # But my bad script added other ID 47s.
        
    elif found_livagen:
        # Skip until we find "name": "MGF"
        if '"name": "MGF"' in line:
            new_lines.append(line)
            found_livagen = False # Stop skipping
    else:
        new_lines.append(line)

with open(filepath, 'w') as f:
    f.writelines(new_lines)

print("Repaired products.json by syncing Livagen and MGF blocks.")
