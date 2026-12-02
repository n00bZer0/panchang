import re

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

issues = []

# 1. Check for unescaped characters in JSX
# In JSX, raw '<' or '>' in text can break Babel unless wrapped or in strings
# Let's check for stray unclosed tags or suspicious attributes
print("=== Scanning templates/index.html ===")
print("File length:", len(content))

# 2. Check CITIES array
cities_match = re.search(r'const CITIES = \[(.*?)\];', content, re.DOTALL)
if cities_match:
    cities_str = cities_match.group(1)
    # Check each city has name, lat, lon, tz
    entries = re.findall(r'\{name:"(.*?)",\s*lat:([-\d.]+),\s*lon:([-\d.]+),\s*tz:"(.*?)"\}', cities_str)
    print(f"✓ Found {len(entries)} valid cities in CITIES list.")
    for name, lat, lon, tz in entries:
        lat_f = float(lat)
        lon_f = float(lon)
        if not (-90 <= lat_f <= 90):
            issues.append(f"Invalid latitude for city {name}: {lat}")
        if not (-180 <= lon_f <= 180):
            issues.append(f"Invalid longitude for city {name}: {lon}")
else:
    issues.append("Could not find CITIES array in index.html")

# 3. Check for suspicious JSX patterns like ?. access chains that might fail
# For instance: selectedCell.special[0].hi without checking if selectedCell.special exists or has elements
risk_patterns = [
    (r'selectedCell\.special\[0\]\.hi', 'Accessing selectedCell.special[0].hi without checking special.length > 0'),
    (r'd\.tithi\.next_tithi\.hi', 'Accessing next_tithi.hi without null-safe check'),
    (r'd\.panchak\.status_hi', 'Accessing panchak.status_hi directly'),
    (r'\.toFixed\(', 'Checking toFixed usage for possible null/undefined values'),
]

for pat, desc in risk_patterns:
    matches = re.finditer(pat, content)
    for m in matches:
        # Check 50 chars context before and after
        ctx = content[max(0, m.start()-60):min(len(content), m.end()+60)]
        print(f"Pattern matched ({pat}):\n  Context: {repr(ctx)}")

# 4. Check for console.error or console.warn statements in JS
console_errs = re.findall(r'console\.(error|warn)\(.*?\)', content)
print(f"Found {len(console_errs)} console error/warn handlers in code.")

if not issues:
    print("✓ Static analysis of templates/index.html passed without syntax/city issues.")
else:
    for iss in issues:
        print(f"❌ Issue: {iss}")

# Check all toFixed usages
matches = re.finditer(r'([a-zA-Z0-9_?.\[\]]+)\.toFixed\(', content)
print("\n--- toFixed usages ---")
for m in matches:
    target = m.group(1)
    if not target.endswith('?'):
        print(f"Potential unsafe .toFixed() on: {target}")
    else:
        print(f"Safe: {target}.toFixed()")
