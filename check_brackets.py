import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

start_marker = '<script type="text/babel">'
end_marker = '</script>'

s_idx = content.find(start_marker)
e_idx = content.rfind(end_marker)

js = content[s_idx + len(start_marker):e_idx]

# Check bracket balance
stack = []
lines = js.split("\n")
for line_no, line in enumerate(lines, 1):
    for col, ch in enumerate(line, 1):
        if ch in "({[":
            stack.append((ch, line_no, col))
        elif ch in ")}]":
            if not stack:
                print(f"Extra closing {ch} at line {line_no}:{col}")
            else:
                top, l, c = stack.pop()
                if (top == '(' and ch != ')') or (top == '{' and ch != '}') or (top == '[' and ch != ']'):
                    print(f"Mismatched {top} from line {l}:{c} with {ch} at line {line_no}:{col}")

if stack:
    print(f"Unclosed brackets ({len(stack)} remaining):")
    for top, l, c in stack[-10:]:
        print(f"  Unclosed {top} from line {l}:{c}")
else:
    print("All brackets balanced!")
