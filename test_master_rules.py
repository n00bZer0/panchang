import app, pytz
import pure_rules_master

tz = pytz.timezone('Asia/Kolkata')
lat, lon = 28.6139, 77.2090

test_dates = [
    ("2026-01-14", "Makar Sankranti"),
    ("2026-03-03", "Holika Dahan"),
    ("2026-03-04", "Dhulandi"),
    ("2026-03-19", "Chaitra Navratri / Gudi Padwa"),
    ("2026-03-27", "Ram Navami"),
    ("2026-04-14", "Mesha Sankranti / Baisakhi"),
    ("2026-04-19", "Akshaya Tritiya"),
    ("2026-08-28", "Raksha Bandhan"),
    ("2026-09-04", "Krishna Janmashtami"),
    ("2026-09-14", "Ganesh Chaturthi"),
    ("2026-10-11", "Sharad Navratri"),
    ("2026-10-19", "Durga Ashtami"),
    ("2026-10-20", "Dussehra / Vijayadashami"),
    ("2026-10-29", "Karwa Chauth"),
    ("2026-11-06", "Dhanteras"),
    ("2026-11-08", "Diwali / Lakshmi Puja"),
    ("2026-11-15", "Chhath Puja"),
    ("2026-11-20", "Devutthana Ekadashi"),
    ("2026-11-21", "Tulsi Vivah"),
]

print("=== TESTING PURE RULES MASTER TABLE (93 RULES) ===")
for d_str, expected in test_dates:
    rec = app.compute_full_panchang(d_str, lat, lon, 'Asia/Kolkata')
    dt = app.date_obj(*map(int, d_str.split('-')))
    fests = pure_rules_master.evaluate_pure_rules_for_date(dt, lat, lon, tz, rec)
    names = [f['hi'] for f in fests]
    print(f"\nDate: {d_str} (Expected: {expected})")
    print(f"  Purnimanta Month: {rec['masa']['purnimanta_hi']}, Tithi: {rec['tithi']['hi']}")
    print(f"  Detected Master Rules ({len(fests)}):")
    for f in fests:
        print(f"    - [{f['id']}] {f['hi']} ({f['category']}) | Vyapti: {f['vyapti']}")
