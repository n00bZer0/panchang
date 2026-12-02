# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = 336877
while pos < len(text) and text[pos] in '\n\r\t ':
    pos += 1
print('First non-whitespace at:', pos)
print(repr(text[pos:pos+300]))
