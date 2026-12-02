with open('templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

stack = []
for idx, line in enumerate(lines):
    line_no = idx + 1
    # Check script tag
    import re
    tokens = re.findall(r'(<div(?=[\s>])|</div>)', line)
    for t in tokens:
        if t.startswith('<div'):
            stack.append(line_no)
        else:
            if stack:
                stack.pop()
            else:
                print(f"ERROR: Extra </div> at line {line_no}")

print(f"Remaining open divs across entire file: {len(stack)}")
for s in stack:
    print(f"  Unclosed from line {s}: {lines[s-1].strip()[:50]}")
