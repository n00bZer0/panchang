with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_marker = '<script type="text/babel">'
end_marker = '</script>'
start_idx = html.find(start_marker)
end_idx = html.find(end_marker, start_idx)

babel_code = html[start_idx + len(start_marker):end_idx]

with open('extracted_babel.jsx', 'w', encoding='utf-8') as f:
    f.write(babel_code)

print("Extracted babel code size:", len(babel_code))
