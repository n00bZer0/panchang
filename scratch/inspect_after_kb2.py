# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_expl = text.find('function VedicTermsKnowledgeBar')
pos_end = pos_expl + 1500
print('2500 chars after VedicTermsKnowledgeBar:')
print(text[pos_end:pos_end+1000])
