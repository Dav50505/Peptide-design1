import json
import sqlite3
import os


def fix_keys():
    # 1. Update products.json
    workspace_root = '/Users/davidginzburg/personal/Projects/peptide-admin'
    json_path = os.path.join(workspace_root, 'src/data/products.json')
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    updated_slugs = []
    
    for p in products:
        if 'dosing_phases' in p and p['dosing_phases']:
            phases = p['dosing_phases']
            if isinstance(phases, str):
                try:
                    phases = json.loads(phases)
                except:
                    continue
            changed = False
            if isinstance(phases, list):
                for phase in phases:
                    if 'volume' in phase:
                        phase['units'] = phase.pop('volume')
                        changed = True
            if changed:
                p['dosing_phases'] = json.dumps(phases) if isinstance(p.get('dosing_phases'), str) else phases
                updated_slugs.append(p['slug']) 
                # Let's check type in products.json. Wait, my code added it as a json.dumps string? Let's check.
                updated_slugs.append(p['slug'])
                
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
        
    print("Updated products.json for:", updated_slugs)

if __name__ == "__main__":
    fix_keys()
