# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = 336877 + 10
print('Length of file:', len(text))
print('Text after 336887:', repr(text[pos:pos+500]))
