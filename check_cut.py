with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

s_start = text.find('<script type="text/babel">')
print('s_start:', s_start)
cut_pos = s_start + 26 + 136702
print('Position in file:', cut_pos)
print('Text 100 before cut_pos:\n', repr(text[cut_pos-100:cut_pos]))
print('Text 100 after cut_pos:\n', repr(text[cut_pos:cut_pos+100]))
