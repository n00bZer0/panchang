# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
print('<!DOCTYPE html> pos:', pos_doc)

pos_script = text.find('text/babel')
print('text/babel pos:', pos_script)

# How many times does DrikCabinetCard appear?
import re
cab_matches = [m.start() for m in re.finditer(r'function DrikCabinetCard', text)]
print('DrikCabinetCard occurrences at positions:', cab_matches)

# How many times does VedicConceptsExplainerModal appear?
expl_matches = [m.start() for m in re.finditer(r'function VedicConceptsExplainerModal', text)]
print('VedicConceptsExplainerModal occurrences at positions:', expl_matches)
