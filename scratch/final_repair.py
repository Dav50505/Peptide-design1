import json

file_path = '/Users/davidginzburg/personal/Projects/peptide-admin/src/data/products.json'
with open(file_path, 'r') as f:
    content = f.read()

# Fix the double comma issue
# From:
# },
#   },
#   {
# To:
#   },
#   {

content = content.replace('},\n  },\n  {', '  },\n  {')

# Also fix the indentation of the block I inserted.
# It seems I inserted it without the leading 2 spaces for the object.

# Actually, I'll just load it as a list of strings and fix it.
lines = content.splitlines()

# Re-validate the whole file line by line to find the error
try:
    # Try to fix obvious errors
    fixed_lines = []
    for line in lines:
        if line == '{' and len(fixed_lines) > 0 and fixed_lines[-1].strip() == '}':
            # Missing comma between objects
            fixed_lines[-1] = fixed_lines[-1] + ','
        fixed_lines.append(line)
    
    # Check for the double comma again
    new_content = '\n'.join(fixed_lines)
    
    # Final check: can we load it?
    # No, let's just use the json module to FORMAT it if it's close.
    
except Exception as e:
    print(f"Error during preprocessing: {e}")

# Let's try to just load the whole thing and dump it.
# If it's invalid, we will find the EXACT spot.
try:
    data = json.loads(new_content)
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Successfully fixed and formatted JSON.")
except json.JSONDecodeError as e:
    print(f"JSON Error: {e}")
    # Print the context
    lines = new_content.splitlines()
    start = max(0, e.lineno - 5)
    end = min(len(lines), e.lineno + 5)
    for i in range(start, end):
        prefix = ">> " if i == e.lineno - 1 else "   "
        print(f"{prefix}{i+1}: {lines[i]}")
