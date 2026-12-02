# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_doc = text.find('<!DOCTYPE html>')
print('<!DOCTYPE html> pos:', pos_doc)
print('Length of file:', len(text))
rest = text[pos_doc:]
print('Does rest contain </html>?:', '</html>' in rest)
print('Does rest contain DrikAnandadiCard?:', 'DrikAnandadiCard' in rest)
print('Does rest contain App()?:', 'function App(' in rest or 'function App()' in rest)
print('End of rest:', repr(rest[-200:]))
