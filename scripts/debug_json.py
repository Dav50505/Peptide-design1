import json

with open('src/data/products.json', 'r') as f:
    content = f.read()
    try:
        json.loads(content)
        print("JSON is valid")
    except json.JSONDecodeError as e:
        print(f"Error: {e}")
        print(f"Line: {e.lineno}")
        print(f"Col: {e.colno}")
        print(f"Pos: {e.pos}")
        start = max(0, e.pos - 50)
        end = min(len(content), e.pos + 50)
        print(f"Context: {repr(content[start:end])}")
