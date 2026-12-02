# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
rest = text[pos_doc:]
pos_html = rest.find('</html>')
clean_html = rest[:pos_html+7]

pos_anand = clean_html.find('function DrikAnandadiCard')
print('function DrikAnandadiCard in clean_html:', pos_anand)
if pos_anand != -1:
    print('100 chars before DrikAnandadiCard in clean_html:')
    print(repr(clean_html[pos_anand-100:pos_anand]))
