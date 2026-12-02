with open('templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_daily = False
stack = []
for idx, line in enumerate(lines):
    line_no = idx + 1
    if 'function DailyView' in line:
        in_daily = True
        print(f"DailyView starts at line {line_no}")
    if in_daily and 'function MonthlyView' in line:
        in_daily = False
        print(f"DailyView ends before line {line_no}")
        break
    
    if in_daily:
        import re
        # Find all <div> and </div>
        tokens = re.findall(r'(<div(?=[\s>])|</div>)', line)
        for t in tokens:
            if t.startswith('<div'):
                stack.append((line_no, line.strip()[:60]))
            else:
                if stack:
                    popped = stack.pop()
                else:
                    print(f"ERROR: Extra </div> at line {line_no}: {line.strip()[:60]}")

print(f"Remaining stack size: {len(stack)}")
for s in stack:
    print(f"Unclosed: line {s[0]}: {s[1]}")
