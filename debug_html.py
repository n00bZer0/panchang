with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

s_start = text.find('<script type="text/babel">')
s_end = text.rfind('</script>')

sub = text[s_start + 26 : s_end]

import re
matches = [m.start() for m in re.finditer(r'</', sub)]
print(f'Total </ in script: {len(matches)}')
for pos in matches:
    tag = sub[pos:pos+30]
    if not any(tag.startswith(k) for k in ['</div>', '</span>', '</p>', '</h1>', '</h2>', '</h3>', '</h4>', '</table>', '</tbody>', '</thead>', '</tr>', '</td>', '</th>', '</button>', '</select>', '</option>', '</DailyView>', '</MonthlyView>', '</VratsView>', '</TravelView>', '</YearlyView>', '</EclipsesView>', '</SectionHeader>', '</AngaCard>', '</ChoghadiyaCard>', '</SankalpaCard>', '</LagnaTableCard>', '</HoraTableCard>', '</BhadraDetailedCard>', '</AuspiciousMuhuratsCard>', '</TarabalaCard>', '</label>', '</strong', '</b', '</i']):
        print(f'Unusual closing tag: {repr(tag)}')
