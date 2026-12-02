# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
rest = text[pos_doc:]
pos_html = rest.find('</html>')
print('pos_html in rest:', pos_html)
print('Length of rest:', len(rest))
print('Text after </html> in rest:', repr(rest[pos_html+7:pos_html+300]))
