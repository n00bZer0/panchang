# -*- coding: utf-8 -*-
with open("templates/index.html", encoding="utf-8") as f:
    text = f.read()

idx = text.find('className="navbar-controls-row"')
idx_calc = text.find('पञ्चाङ्ग गणना करें', idx)
idx_close = text.find('</div>', idx_calc)
print("Close div at:", idx_close)
print(text[idx_close:idx_close+400])
