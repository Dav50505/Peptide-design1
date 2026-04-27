import json
import sys

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print("JSON is valid.")
except json.JSONDecodeError as e:
    print(f"JSON Error: {e}")
    print(f"Line: {e.lineno}, Col: {e.colno}, Pos: {e.pos}")
    
    # Read around the error
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        start = max(0, e.pos - 50)
        end = min(len(content), e.pos + 50)
        snippet = content[start:end]
        print(f"Snippet: {repr(snippet)}")
        
        # Check for control characters in the snippet
        for i, char in enumerate(snippet):
            if ord(char) < 32:
                print(f"Control character found at pos {start + i}: {ord(char)} ({repr(char)})")
except Exception as e:
    print(f"Error: {e}")
