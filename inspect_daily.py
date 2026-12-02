with open('templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Let's inspect DailyView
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
        # Simple tag tracker
        # look for <div and </div
        # Also <SectionHeader, <AngaCard, etc.
        import re
        opens = re.findall(r'<div(?=[\s>])', line)
        closes = re.findall(r'</div>', line)
        for _ in opens:
            stack.append(line_no)
        for _ in closes:
            if stack:
                opened_at = stack.pop()
            else:
                print(f"ERROR: Extra </div> at line {line_no}")

print(f"Remaining unclosed divs in DailyView: {len(stack)}")
for o in stack:
    print(f"  Unclosed <div> from line {o}: {lines[o-1].strip()[:60]}")
