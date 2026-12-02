# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
rest = text[pos_doc:]
pos_html = rest.find('</html>')
clean_html = rest[:pos_html+7]

pos_cab = clean_html.find('function DrikCabinetCard')
print('Is function DrikCabinetCard inside clean_html?:', pos_cab)
if pos_cab != -1:
    print('Context of DrikCabinetCard in clean_html:')
    print(clean_html[pos_cab:pos_cab+500])
