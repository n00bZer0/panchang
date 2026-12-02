with open('templates/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

s_idx = html.find('<script type="text/babel">')
e_idx = html.rfind('</script>')
js = html[s_idx + 26:e_idx]

components = ['App', 'DailyView', 'MonthlyView', 'VratsView', 'TravelView', 'YearlyView', 'AngaCard']
for comp in components:
    assert f'function {comp}' in js, f'Missing {comp}'

print('All components present and verified!')
