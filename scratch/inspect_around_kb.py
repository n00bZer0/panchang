# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_expl = text.find('function VedicTermsKnowledgeBar')
print('Around VedicTermsKnowledgeBar:')
print(text[pos_expl:pos_expl+2500])
