# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = list(re.finditer(r'type=["\']date["\']', text))
print(f"Total date inputs: {len(matches)}")
for idx, m in enumerate(matches):
    pos = m.start()
    print(f"\n--- Date Input {idx+1} ---")
    print(text[pos-80:pos+250])
