# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
rest = text[pos_doc:]
pos_html = rest.find('</html>')
clean_html = rest[:pos_html+7]

pos_anand = clean_html.find('function DrikAnandadiCard')
start = clean_html.rfind('function ', 0, pos_anand)
print('Previous function start:', start)
print(clean_html[start:pos_anand])
