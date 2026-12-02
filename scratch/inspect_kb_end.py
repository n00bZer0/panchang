# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_kb = text.find('function VedicTermsKnowledgeBar')
pos_end_kb = text.find('}\n\n', pos_kb)
print('End of VedicTermsKnowledgeBar is at:', pos_end_kb)
print('Following 1000 chars:')
print(repr(text[pos_end_kb:pos_end_kb+500]))
