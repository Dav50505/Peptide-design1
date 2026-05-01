import json
import sqlite3
import os

def insert_pt141():
    workspace_root = '/Users/davidginzburg/personal/Projects/peptide-admin'
    json_path = os.path.join(workspace_root, 'src/data/products.json')
    db_path = os.path.join(workspace_root, 'data.db')
    
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    pt141 = next((p for p in products if p['slug'] == 'pt-141-10mg'), None)
    if not pt141:
        print("pt-141-10mg not found in JSON")
        return
        
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # We will do a direct INSERT
    cols = list(pt141.keys())
    placeholders = ','.join(['?'] * len(cols))
    cols_str = ','.join(['"' + c + '"' for c in cols])
    query = f"INSERT OR REPLACE INTO products ({cols_str}) VALUES ({placeholders})"
    
    # ensure 'id' is in cols
    # if id is an autoincrement in db, it will be fine since we are supplying it or we can let it be
    values = []
    for c in cols:
        v = pt141[c]
        if isinstance(v, (dict, list)):
            values.append(json.dumps(v))
        else:
            values.append(v)
            
    cur.execute(query, values)
    conn.commit()
    conn.close()
    
    print(f"Successfully inserted {pt141['name']} into local DB")

if __name__ == "__main__":
    insert_pt141()
