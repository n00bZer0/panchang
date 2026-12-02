with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r"tab\s*===\s*'([a-zA-Z0-9_]+)'", text)
print('Unique tab conditions in template:', sorted(list(set(matches))))
