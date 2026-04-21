import os

file_path = 'src/data/products.json'

with open(file_path, 'r') as f:
    lines = f.readlines()

p_idx = -1
b_idx = -1

for i, line in enumerate(lines):
    if '"protocol":' in line and (1550 <= i <= 1570):
        p_idx = i
    if 'Button href' in line and (1550 <= i <= 1570):
        b_idx = i

if p_idx != -1 and b_idx != -1:
    print(f"Found protocol at {p_idx+1} and button at {b_idx+1}")
    
    # Check if line p_idx starts correctly
    # It should look like:     "protocol": "# ...
    # Wait, the key is "protocol": 
    # If the value is missing a quote, fix it.
    
    line = lines[p_idx]
    if '"protocol": #' in line:
        # Missing opening quote
        line = line.replace('"protocol": #', '"protocol": "#')
    
    # Check if it ends correctly
    # If it's a huge line, it might already have the closing quote.
    # But wait, if b_idx is a separate line, then p_idx might be missing its closing quote?
    # No, sed showed p_idx ended with \n"
    
    if line.strip().endswith('\\n"'):
         # It's closed.
         pass
    elif not line.strip().endswith('"'):
         # It's NOT closed. Add closing quote.
         line = line.rstrip()
         if line.endswith(','):
             line = line[:-1].rstrip() + '",\n'
         else:
             line = line + '"\n'

    lines[p_idx] = line

    # Now handle the button line
    if b_idx != p_idx:
        print(f"Removing stray line {b_idx+1}")
        del lines[b_idx]
    
    with open(file_path, 'w') as f:
        f.writelines(lines)
    print("Success")
else:
    print(f"Not found. p_idx={p_idx}, b_idx={b_idx}")
