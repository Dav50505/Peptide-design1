import json
import sys

def check_json(file_path):
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        print(f"Successfully loaded {len(data)} products.")
        
        # Check for duplicate IDs or slugs
        ids = set()
        slugs = set()
        for i, product in enumerate(data):
            pid = product.get('id')
            slug = product.get('slug')
            if pid in ids:
                print(f"Duplicate ID found: {pid} at index {i}")
            if slug in slugs:
                print(f"Duplicate slug found: {slug} at index {i}")
            ids.add(pid)
            slugs.add(slug)
            
            # Check for empty or suspicious values
            for key, value in product.items():
                if value is None and key not in ['price', 'image_url']:
                    pass # Some nulls are fine
                if isinstance(value, str) and (value.endswith('\\n') or value.endswith('\n')):
                    # Check if it ends with literal \n followed by garbage
                    pass

        print("Finished checks.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_json('src/data/products.json')
