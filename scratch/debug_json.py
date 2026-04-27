import json

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
try:
    with open(file_path, 'r') as f:
        data = json.load(f)
    print("Successfully loaded JSON")
except json.JSONDecodeError as e:
    print(f"Error: {e}")
    with open(file_path, 'r') as f:
        lines = f.readlines()
        line_num = e.lineno
        col_num = e.colno
        print(f"Context at line {line_num}:")
        print(lines[line_num-1])
        print(" " * (col_num-1) + "^")
