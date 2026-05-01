import json
import sqlite3
import os

def sync_all():
    json_path = 'src/data/products.json'
    db_path = 'data.db'
    
    if not os.path.exists(json_path):
        print(f"{json_path} not found")
        return
        
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    print(f"Loaded {len(products)} products from JSON.")
    
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # Get columns from table
    cur.execute("PRAGMA table_info(products)")
    columns = [col[1] for col in cur.fetchall() if col[1] != 'id']
    
    inserted = 0
    updated = 0
    
    for p in products:
        slug = p.get('slug')
        if not slug:
            continue
            
        cur.execute("SELECT id FROM products WHERE slug = ?", (slug,))
        row = cur.fetchone()
        
        def s(v):
            if isinstance(v, (list, dict)):
                return json.dumps(v, ensure_ascii=False)
            return v

        vals = [s(p.get(c)) for c in columns]
        
        if row:
            set_clause = ", ".join([f'"{c}" = ?' for c in columns])
            cur.execute(f"UPDATE products SET {set_clause} WHERE slug = ?", vals + [slug])
            updated += 1
        else:
            placeholders = ", ".join(["?" for _ in columns])
            quoted_cols = ", ".join([f'"{c}"' for c in columns])
            cur.execute(f"INSERT INTO products ({quoted_cols}) VALUES ({placeholders})", vals)
            inserted += 1
            
    conn.commit()
    conn.close()
    print(f"Sync complete. Inserted: {inserted}, Updated: {updated}, Total: {inserted + updated}")

if __name__ == "__main__":
    sync_all()
