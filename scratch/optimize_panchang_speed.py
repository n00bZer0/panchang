# -*- coding: utf-8 -*-
import re

with open('app.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Insert Caches after app = Flask(...)
cache_header = """app = Flask(__name__, template_folder="templates")

# ===========================================================================
# ULTRA-FAST HIGH-PERFORMANCE IN-MEMORY CACHE
# ===========================================================================
_PANCHANG_CACHE = {}
_MONTHLY_CACHE = {}
_VRATS_CACHE = {}
_YEARLY_CACHE = {}
_MAX_CACHE_SIZE = 2000

def _get_cache_key(prefix, *args):
    normalized = []
    for a in args:
        if isinstance(a, float):
            normalized.append(round(a, 2))
        else:
            normalized.append(str(a))
    return f"{prefix}:" + ":".join(map(str, normalized))
"""

if "_PANCHANG_CACHE = {}" not in text:
    text = text.replace('app = Flask(__name__, template_folder="templates")', cache_header, 1)

# 2. Update compute_full_panchang ending times with lite check
old_ending_times = """    # Accurate ending times
    tithi_end      = find_ending_time(obs, 'tithi', TITHI_SIZE, tz, local_date)
    nak_end        = find_ending_time(obs, 'nakshatra', NAK_SIZE, tz, local_date)
    yoga_end       = find_ending_time(obs, 'yoga', YOGA_SIZE, tz, local_date)
    karana_end     = find_ending_time(obs, 'karana', 6.0, tz, local_date)
    moon_rashi_end = find_ending_time(obs, 'moon_rashi', 30.0, tz, local_date)"""

new_ending_times = """    # Accurate ending times
    tithi_end      = find_ending_time(obs, 'tithi', TITHI_SIZE, tz, local_date)
    nak_end        = find_ending_time(obs, 'nakshatra', NAK_SIZE, tz, local_date) if not lite else "—"
    yoga_end       = find_ending_time(obs, 'yoga', YOGA_SIZE, tz, local_date) if not lite else "—"
    karana_end     = find_ending_time(obs, 'karana', 6.0, tz, local_date) if not lite else "—"
    moon_rashi_end = find_ending_time(obs, 'moon_rashi', 30.0, tz, local_date) if not lite else "—" """

if old_ending_times in text:
    text = text.replace(old_ending_times, new_ending_times, 1)

# 3. Update compute_comprehensive_tithi call with lite check
old_comp_tithi = """    # Compute multi-tithi analysis, timeline, kshaya/vriddhi detection
    tithi_comp = compute_comprehensive_tithi(local_date, sunrise_utc, lat, lon, tz, tithi_idx, tithi_frac, tithi_end)"""

new_comp_tithi = """    # Compute multi-tithi analysis, timeline, kshaya/vriddhi detection
    if lite:
        tithi_comp = {
            "index": tithi_idx,
            "en": TITHI_NAMES[tithi_idx][0],
            "hi": TITHI_NAMES[tithi_idx][1],
            "paksha_en": paksha[0],
            "paksha_hi": paksha[1],
            "ends": tithi_end,
            "fraction": round(tithi_frac, 4),
            "timeline": [],
            "is_kshaya": False,
            "is_vriddhi": False
        }
    else:
        tithi_comp = compute_comprehensive_tithi(local_date, sunrise_utc, lat, lon, tz, tithi_idx, tithi_frac, tithi_end)"""

if old_comp_tithi in text:
    text = text.replace(old_comp_tithi, new_comp_tithi, 1)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Applied speed optimizations to app.py successfully!")
