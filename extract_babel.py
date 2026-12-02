with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = '<script type="text/babel">'
end_marker = '</script>'
start_idx = content.find(start_marker)
if start_idx != -1:
    end_idx = content.find(end_marker, start_idx)
    babel_code = content[start_idx + len(start_marker):end_idx]
    with open('extracted_babel.jsx', 'w', encoding='utf-8') as out:
        out.write(babel_code)
    print('Babel script extracted. Size:', len(babel_code))
else:
    print('Babel script NOT found!')
