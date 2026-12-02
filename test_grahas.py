import ephem, math, pytz
from datetime import datetime
from app import make_observer, get_lahiri_ayanamsha, RASHI_NAMES, NAKSHATRA_NAMES

obs = make_observer(datetime(2026, 11, 21, 1, 18, 0, tzinfo=pytz.utc), 28.6139, 77.2090)
jd = ephem.julian_date(obs.date)
aya = get_lahiri_ayanamsha(jd)

planets = [
    ("Surya (Sun)",       "सूर्य",   ephem.Sun()),
    ("Chandra (Moon)",   "चन्द्र",   ephem.Moon()),
    ("Mangala (Mars)",   "मङ्गल",   ephem.Mars()),
    ("Budha (Mercury)",  "बुध",    ephem.Mercury()),
    ("Guru (Jupiter)",   "गुरु",   ephem.Jupiter()),
    ("Shukra (Venus)",   "शुक्र",   ephem.Venus()),
    ("Shani (Saturn)",   "शनि",    ephem.Saturn()),
]

# Mean Lunar Node (Rahu) formula
# Rahu (Mean) = 125.04452 - 1934.136261 * T + 0.0020708 * T^2 + T^3 / 450000
T = (jd - 2451545.0) / 36525.0
rahu_trop = (125.04452 - 1934.136261 * T + 0.0020708 * (T**2) + (T**3) / 450000.0) % 360.0
rahu_sid = (rahu_trop - aya) % 360.0
ketu_sid = (rahu_sid + 180.0) % 360.0

print(f"Ayanamsha: {aya:.4f}°\n")
for name_en, name_hi, p in planets:
    p.compute(obs)
    ecl = ephem.Ecliptic(p)
    trop = math.degrees(ecl.lon) % 360.0
    sid = (trop - aya) % 360.0
    
    # speed for retrograde
    obs_next = make_observer(datetime(2026, 11, 22, 1, 18, 0, tzinfo=pytz.utc), 28.6139, 77.2090)
    p.compute(obs_next)
    ecl_next = ephem.Ecliptic(p)
    trop_next = math.degrees(ecl_next.lon) % 360.0
    sid_next = (trop_next - aya) % 360.0
    
    speed = (sid_next - sid + 180.0) % 360.0 - 180.0
    is_retro = (speed < 0 and "Sun" not in name_en and "Moon" not in name_en)
    
    r_idx = int(sid / 30.0) % 12
    deg = sid % 30.0
    d_int = int(deg)
    m_int = int((deg - d_int) * 60)
    s_int = int(((deg - d_int) * 60 - m_int) * 60)
    
    n_idx = int(sid / (360.0 / 27.0)) % 27
    pada = int((sid % (360.0 / 27.0)) / (360.0 / 108.0)) + 1
    
    motion_str = "वक्री" if is_retro else "मार्गी"
    print(f"{name_hi:5s} ({name_en:16s}): {RASHI_NAMES[r_idx][1]:8s} {d_int:02d}° {m_int:02d}' {s_int:02d}\" | {NAKSHATRA_NAMES[n_idx][1]} (पाद {pada}) | {motion_str}")

# Print Rahu and Ketu (Always Retrograde / वक्री)
for name_en, name_hi, sid in [("Rahu (North Node)", "राहु", rahu_sid), ("Ketu (South Node)", "केतु", ketu_sid)]:
    r_idx = int(sid / 30.0) % 12
    deg = sid % 30.0
    d_int = int(deg)
    m_int = int((deg - d_int) * 60)
    s_int = int(((deg - d_int) * 60 - m_int) * 60)
    n_idx = int(sid / (360.0 / 27.0)) % 27
    pada = int((sid % (360.0 / 27.0)) / (360.0 / 108.0)) + 1
    print(f"{name_hi:5s} ({name_en:16s}): {RASHI_NAMES[r_idx][1]:8s} {d_int:02d}° {m_int:02d}' {s_int:02d}\" | {NAKSHATRA_NAMES[n_idx][1]} (पाद {pada}) | वक्री")
