with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

s_start = text.find('<script type="text/babel">')
s_end = text.rfind('</script>')
print('Script starts at:', s_start, 'ends at:', s_end)

sub = text[s_start + 26 : s_end]
if '</script' in sub.lower():
    print('FOUND premature </script> in script!')
    pos = sub.lower().find('</script')
    print('Context:', repr(sub[pos-50:pos+50]))
else:
    print('No premature </script> in script.')

# Now check: where does the code in the user's screenshot begin?
# In the user screenshot: 'ksha (Lahiri) Ayanamsha • Drik Ganita'
match_str = 'Chitrapaksha (Lahiri) Ayanamsha'
pos2 = text.find(match_str)
print(f'Found {match_str} at position {pos2}')
print('50 chars before it:', repr(text[pos2-150:pos2]))
