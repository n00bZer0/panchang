import vedic_advanced as va
import datetime, pytz

# 1. Test Sankalpa
sample_panchang = {
    'samvat': {'vikram': 2083, 'shaka': 1948},
    'ayana': 'दक्षिणायन',
    'ritu': 'हेमंत',
    'masa': {'purnimanta_hi': 'कार्तिक'},
    'tithi': {'hi': 'दशमी', 'paksha_hi': 'शुक्ल'},
    'vara': {'hi': 'शुक्रवार'},
    'nakshatra': {'hi': 'पूर्वभाद्रपद'},
    'yoga': {'hi': 'हर्षण'},
    'karana': {'hi': 'गरिज'},
    'patra': {'sun_nirayana': 213.11}
}
sankalpa = va.generate_vedic_sankalpa(sample_panchang, 'नई दिल्ली')
print('Sankalpa (len):', len(sankalpa['sanskrit']))
print(sankalpa['sanskrit'][:160] + '...')

# 2. Test Lagna table
tz = pytz.timezone('Asia/Kolkata')
sr = tz.localize(datetime.datetime(2026, 11, 20, 6, 46))
lagnas = va.compute_24_lagna_table(sr, 28.6139, 77.2090, 'Asia/Kolkata')
print('Lagnas count:', len(lagnas))

# 3. Test Horas
ss = tz.localize(datetime.datetime(2026, 11, 20, 17, 27))
sr_next = sr + datetime.timedelta(days=1)
horas = va.compute_24_hora_table(sr, ss, sr_next, 5) # Friday = 5
print('Horas count:', len(horas), 'First hora:', horas[0]['lord_hi'], 'Last hora:', horas[-1]['lord_hi'])

# 4. Test Bhadra
bhadra = va.compute_detailed_bhadra({'en': 'Vishti', 'hi': 'विष्टि', 'ends': '07:16'}, 11, sr, ss) # Meena Rashi = 11
print('Bhadra in Meena:', bhadra['nivasa_loka'], 'Inauspicious on Earth?:', bhadra['is_inauspicious_on_earth'])

# 5. Test Muhurats
muh = va.compute_auspicious_muhurats(sample_panchang, lagnas)
print('Vivah:', muh['vivah']['status_hi'], 'Vahan:', muh['vahan']['status_hi'])

# 6. Test Eclipses
eclipses = va.compute_year_eclipses(2026, 28.6139, 77.2090, 'Asia/Kolkata')
print(f'2026 Eclipses ({len(eclipses)}):')
for e in eclipses:
    print(f"  {e['date']} {e['icon']} {e['type_hi']} ({e['category_hi']}) - {e['visibility_desc']}")

# 7. Test Tarabala
tara = va.compute_tarabala_chandrabala(birth_nak_idx=3, birth_rashi_idx=1, transit_nak_idx=24, transit_rashi_idx=11)
print('Tarabala:', tara['tarabala']['name_hi'], tara['tarabala']['nature'])
print('Chandrabala:', tara['chandrabala']['status_hi'])
