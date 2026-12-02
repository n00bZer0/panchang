# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_expl = text.find('function VedicConceptsExplainerModal')
print('Around pos_expl (332336):')
print(text[pos_expl+len('function VedicConceptsExplainerModal'):pos_expl+2500])
