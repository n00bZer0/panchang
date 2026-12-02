with open('templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_daily = False
stack = []
for idx, line in enumerate(lines):
    line_no = idx + 1
    if 'function DailyView' in line:
        in_daily = True
    if in_daily and 'function MonthlyView' in line:
        in_daily = False
        break
    
    if in_daily:
        import re
        tokens = re.findall(r'(<div(?=[\s>])|</div>)', line)
        for t in tokens:
            if t.startswith('<div'):
                stack.append(line_no)
            else:
                if stack:
                    popped = stack.pop()
                    if len(stack) == 0:
                        print(f"Stack reached 0 at line {line_no}! Opened at line {popped}")
                else:
                    print(f"Stack underflow at line {line_no}!")
