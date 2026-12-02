"""  """"""
Drik Panchang & Patra Generator
================================
Production-grade Hindu Vedic Almanac Engine
Complete Vedic calculations: 5 Angas, Muhurats, Choghadiya, Disha Shool,
Bhadra, Panchak, Gandmool, and 100+ Festivals & Vrats.
"""

import math
import os
import json
import pytz
import ephem
import calendar
from datetime import datetime, timedelta, date as date_obj
from flask import Flask, request, jsonify, send_from_directory, Response
try:
    from flask_compress import Compress
except ImportError:
    Compress = None
import pure_rules_master
import disha_engine
import vedic_time_engine

app = Flask(__name__, template_folder="templates")
if Compress:
    Compress(app)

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


# ---------------------------------------------------------------------------
# 1. NAMED LISTS (Sanskrit + English)
# ---------------------------------------------------------------------------

TITHI_NAMES = [
    # Shukla paksha (1 - 15)
    ("Pratipada",    "प्रतिपदा"),
    ("Dvitiya",      "द्वितीया"),
    ("Tritiya",      "तृतीया"),
    ("Chaturthi",    "चतुर्थी"),
    ("Panchami",     "पञ्चमी"),
    ("Shashthi",     "षष्ठी"),
    ("Saptami",      "सप्तमी"),
    ("Ashtami",      "अष्टमी"),
    ("Navami",       "नवमी"),
    ("Dashami",      "दशमी"),
    ("Ekadashi",     "एकादशी"),
    ("Dwadashi",     "द्वादशी"),
    ("Trayodashi",   "त्रयोदशी"),
    ("Chaturdashi",  "चतुर्दशी"),
    ("Purnima",      "पूर्णिमा"),
    # Krishna paksha (16 - 30)
    ("Pratipada",    "प्रतिपदा"),
    ("Dvitiya",      "द्वितीया"),
    ("Tritiya",      "तृतीया"),
    ("Chaturthi",    "चतुर्थी"),
    ("Panchami",     "पञ्चमी"),
    ("Shashthi",     "षष्ठी"),
    ("Saptami",      "सप्तमी"),
    ("Ashtami",      "अष्टमी"),
    ("Navami",       "नवमी"),
    ("Dashami",      "दशमी"),
    ("Ekadashi",     "एकादशी"),
    ("Dwadashi",     "द्वादशी"),
    ("Trayodashi",   "त्रयोदशी"),
    ("Chaturdashi",  "चतुर्दशी"),
    ("Amavasya",     "अमावस्या"),
]

NAKSHATRA_NAMES = [
    ("Ashwini",          "अश्विनी"),
    ("Bharani",          "भरणी"),
    ("Krittika",         "कृत्तिका"),
    ("Rohini",           "रोहिणी"),
    ("Mrigashira",       "मृगशिरा"),
    ("Ardra",            "आर्द्रा"),
    ("Punarvasu",        "पुनर्वसु"),
    ("Pushya",           "पुष्य"),
    ("Ashlesha",         "आश्लेषा"),
    ("Magha",            "मघा"),
    ("Purva Phalguni",   "पूर्व फाल्गुनी"),
    ("Uttara Phalguni",  "उत्तर फाल्गुनी"),
    ("Hasta",            "हस्त"),
    ("Chitra",           "चित्रा"),
    ("Swati",            "स्वाती"),
    ("Vishakha",         "विशाखा"),
    ("Anuradha",         "अनुराधा"),
    ("Jyeshtha",         "ज्येष्ठा"),
    ("Mula",             "मूल"),
    ("Purva Ashadha",    "पूर्वाषाढ़"),
    ("Uttara Ashadha",   "उत्तराषाढ़"),
    ("Shravana",         "श्रवण"),
    ("Dhanishtha",       "धनिष्ठा"),
    ("Shatabhisha",      "शतभिषा"),
    ("Purva Bhadrapada", "पूर्वभाद्रपद"),
    ("Uttara Bhadrapada","उत्तरभाद्रपद"),
    ("Revati",           "रेवती"),
]

YOGA_NAMES = [
    ("Vishkumbha",  "विष्कम्भ"),
    ("Priti",       "प्रीति"),
    ("Ayushman",    "आयुष्मान"),
    ("Saubhagya",   "सौभाग्य"),
    ("Shobhana",    "शोभन"),
    ("Atiganda",    "अतिगण्ड"),
    ("Sukarma",     "सुकर्मा"),
    ("Dhriti",      "धृति"),
    ("Shoola",      "शूल"),
    ("Ganda",       "गण्ड"),
    ("Vriddhi",     "वृद्धि"),
    ("Dhruva",      "ध्रुव"),
    ("Vyaghata",    "व्याघात"),
    ("Harshana",    "हर्षण"),
    ("Vajra",       "वज्र"),
    ("Siddhi",      "सिद्धि"),
    ("Vyatipata",   "व्यतीपात"),
    ("Variyan",     "वरीयान"),
    ("Parigha",     "परिघ"),
    ("Shiva",       "शिव"),
    ("Siddha",      "सिद्ध"),
    ("Sadhya",      "साध्य"),
    ("Shubha",      "शुभ"),
    ("Shukla",      "शुक्ल"),
    ("Brahma",      "ब्रह्म"),
    ("Indra",       "इन्द्र"),
    ("Vaidhriti",   "वैधृति"),
]

KARANA_NAMES = [
    ("Kimstughna",  "किंस्तुघ्न"),
    ("Bava",        "बव"),
    ("Balava",      "बालव"),
    ("Kaulava",      "कौलव"),
    ("Taitila",     "तैतिल"),
    ("Garija",      "गरिज"),
    ("Vanija",      "वणिज"),
    ("Vishti",      "विष्टि (भद्रा)"),
    ("Shakuni",     "शकुनि"),
    ("Chatushpada", "चतुष्पाद"),
    ("Naga",        "नाग"),
]

RASHI_NAMES = [
    ("Mesha",      "मेष",     "Aries"),
    ("Vrishabha",  "वृषभ",    "Taurus"),
    ("Mithuna",    "मिथुन",   "Gemini"),
    ("Karka",      "कर्क",    "Cancer"),
    ("Simha",      "सिंह",    "Leo"),
    ("Kanya",      "कन्या",   "Virgo"),
    ("Tula",       "तुला",    "Libra"),
    ("Vrishchika", "वृश्चिक", "Scorpio"),
    ("Dhanu",      "धनु",     "Sagittarius"),
    ("Makara",     "मकर",     "Capricorn"),
    ("Kumbha",     "कुम्भ",   "Aquarius"),
    ("Meena",      "मीन",     "Pisces"),
]

VARA_NAMES = [
    ("Ravivara",   "रविवार",   "Sunday"),
    ("Somavara",   "सोमवार",   "Monday"),
    ("Mangalavara","मंगलवार",  "Tuesday"),
    ("Budhavara",  "बुधवार",   "Wednesday"),
    ("Guruvara",   "गुरुवार",  "Thursday"),
    ("Shukravara", "शुक्रवार", "Friday"),
    ("Shanivara",  "शनिवार",   "Saturday"),
]

MASA_NAMES = [
    ("Chaitra",      "चैत्र"),
    ("Vaishakha",    "वैशाख"),
    ("Jyeshtha",     "ज्येष्ठ"),
    ("Ashadha",      "आषाढ़"),
    ("Shravana",     "श्रावण"),
    ("Bhadrapada",   "भाद्रपद"),
    ("Ashwina",      "आश्विन"),
    ("Kartika",      "कार्तिक"),
    ("Margashirsha", "मार्गशीर्ष"),
    ("Pausha",       "पौष"),
    ("Magha",        "माघ"),
    ("Phalguna",     "फाल्गुन"),
]

RITU_NAMES = [
    ("Vasanta",  "वसंत",  "Spring"),
    ("Grishma",  "ग्रीष्म","Summer"),
    ("Varsha",   "वर्षा",  "Monsoon"),
    ("Sharad",   "शरद",   "Autumn"),
    ("Hemanta",  "हेमंत",  "Pre-Winter"),
    ("Shishira", "शिशिर", "Winter"),
]

AYANA_NAMES = [
    ("Uttarayana", "उत्तरायण", "Northward journey of Sun"),
    ("Dakshinayana","दक्षिणायन","Southward journey of Sun"),
]

# Disha Shool by Day of Week (0=Sun ... 6=Sat)
DISHA_SHOOL_DATA = {
    0: {
        "direction_en": "West",
        "direction_hi": "पश्चिम",
        "remedy_en": "Consume Ghee, Betel leaf (Paan) or Dalia before journey.",
        "remedy_hi": "घी, दलिया या पान खाकर यात्रा प्रारम्भ करें।"
    },
    1: {
        "direction_en": "East",
        "direction_hi": "पूर्व",
        "remedy_en": "View mirror (Darpan) or drink milk before journey.",
        "remedy_hi": "दर्पण (शीशा) देखकर अथवा दूध पीकर यात्रा प्रारम्भ करें।"
    },
    2: {
        "direction_en": "North",
        "direction_hi": "उत्तर",
        "remedy_en": "Consume Jaggery (Gur) before journey.",
        "remedy_hi": "गुड़ खाकर यात्रा प्रारम्भ करें।"
    },
    3: {
        "direction_en": "North",
        "direction_hi": "उत्तर",
        "remedy_en": "Consume Sesame (Til) or Coriander (Dhaniya) before journey.",
        "remedy_hi": "तिल अथवा धनिया खाकर यात्रा प्रारम्भ करें।"
    },
    4: {
        "direction_en": "South",
        "direction_hi": "दक्षिण",
        "remedy_en": "Consume Curd (Dahi) or Cumin (Jeera) before journey.",
        "remedy_hi": "दही अथवा जीरा खाकर यात्रा प्रारम्भ करें।"
    },
    5: {
        "direction_en": "West",
        "direction_hi": "पश्चिम",
        "remedy_en": "Consume Barley (Jau) or Curd (Dahi) before journey.",
        "remedy_hi": "दही अथवा जौ खाकर यात्रा प्रारम्भ करें।"
    },
    6: {
        "direction_en": "East",
        "direction_hi": "पूर्व",
        "remedy_en": "Consume Ginger (Adrak) or Urad dal before journey.",
        "remedy_hi": "अदरक अथवा उड़द की दाल खाकर यात्रा प्रारम्भ करें।"
    }
}

# Chandra Nivas by Rashi (0=Mesha ... 11=Meena)
# East: Mesha(0), Simha(4), Dhanu(8)
# South: Vrishabha(1), Kanya(5), Makara(9)
# West: Mithuna(2), Tula(6), Kumbha(10)
# North: Karka(3), Vrishchika(7), Meena(11)
CHANDRA_NIVAS_MAP = {
    0: ("East", "पूर्व"),
    1: ("South", "दक्षिण"),
    2: ("West", "पश्चिम"),
    3: ("North", "उत्तर"),
    4: ("East", "पूर्व"),
    5: ("South", "दक्षिण"),
    6: ("West", "पश्चिम"),
    7: ("North", "उत्तर"),
    8: ("East", "पूर्व"),
    9: ("South", "दक्षिण"),
    10: ("West", "पश्चिम"),
    11: ("North", "उत्तर"),
}

# ---------------------------------------------------------------------------
# 2. LAHIRI (CHITRAPAKSHA) AYANAMSHA
# ---------------------------------------------------------------------------

def get_lahiri_ayanamsha(jd: float) -> float:
    """
    Positional Astronomy Centre (Government of India) Lahiri Ayanamsha.
    Epoch: J2000.0 (JD 2451545.0) -> Ayanamsha = 23° 51' 25.53"
    """
    T = (jd - 2451545.0) / 36525.0
    aya_sec = 23 * 3600 + 51 * 60 + 25.53 + 5029.0966 * T + 1.11161 * (T**2) - 0.000113 * (T**3)
    return aya_sec / 3600.0


# ---------------------------------------------------------------------------
# 3. OBSERVER FACTORY
# ---------------------------------------------------------------------------

def make_observer(dt_utc: datetime, lat: float, lon: float) -> ephem.Observer:
    obs = ephem.Observer()
    obs.lat = str(lat)
    obs.lon = str(lon)
    obs.elev = 0
    obs.pressure = 1013.25
    obs.temp = 15
    obs.date = ephem.Date(dt_utc.strftime("%Y/%m/%d %H:%M:%S"))
    return obs


# ---------------------------------------------------------------------------
# 4. GEOCENTRIC SIDEREAL POSITIONS (Drik Ganita)
# ---------------------------------------------------------------------------

def get_sidereal_positions(obs: ephem.Observer):
    sun = ephem.Sun(obs)
    moon = ephem.Moon(obs)

    # True Geocentric Apparent Ecliptic Longitude
    sun_ecl = ephem.Ecliptic(sun)
    moon_ecl = ephem.Ecliptic(moon)

    sun_trop = math.degrees(sun_ecl.lon) % 360.0
    moon_trop = math.degrees(moon_ecl.lon) % 360.0

    jd = ephem.julian_date(obs.date)
    ayanamsha = get_lahiri_ayanamsha(jd)

    sun_sid = (sun_trop - ayanamsha) % 360.0
    moon_sid = (moon_trop - ayanamsha) % 360.0

    return sun_sid, moon_sid, ayanamsha, jd


# ---------------------------------------------------------------------------
# 5. PANCHA ANGA COMPUTATIONS
# ---------------------------------------------------------------------------

NAK_SIZE   = 360.0 / 27.0   # ≈ 13.3333°
TITHI_SIZE = 12.0            # °
YOGA_SIZE  = 360.0 / 27.0   # ≈ 13.3333°

def compute_tithi(moon_sid: float, sun_sid: float):
    diff = (moon_sid - sun_sid) % 360.0
    idx = int(diff / TITHI_SIZE) % 30
    frac = (diff % TITHI_SIZE) / TITHI_SIZE
    return idx, frac


def compute_nakshatra(moon_sid: float):
    idx = int(moon_sid / NAK_SIZE) % 27
    pos_in_nak = moon_sid % NAK_SIZE
    pada = int(pos_in_nak / (NAK_SIZE / 4.0)) + 1
    frac = pos_in_nak / NAK_SIZE
    return idx, min(max(pada, 1), 4), frac


def compute_yoga(sun_sid: float, moon_sid: float):
    total = (sun_sid + moon_sid) % 360.0
    idx = int(total / YOGA_SIZE) % 27
    frac = (total % YOGA_SIZE) / YOGA_SIZE
    return idx, frac


def compute_karana(moon_sid: float, sun_sid: float):
    diff = (moon_sid - sun_sid) % 360.0
    half_num = int(diff / 6.0) % 60
    frac = (diff % 6.0) / 6.0

    if half_num == 0:
        return 0, frac   # Kimstughna
    elif half_num == 56:
        return 8, frac   # Shakuni
    elif half_num == 57:
        return 9, frac   # Chatushpada
    elif half_num >= 58:
        return 10, frac  # Naga
    else:
        movable_idx = ((half_num - 1) % 7) + 1  # 1 (Bava) .. 7 (Vishti)
        return movable_idx, frac


def get_paksha(tithi_idx: int) -> tuple:
    if tithi_idx < 15:
        return ("Shukla", "शुक्ल")
    return ("Krishna", "कृष्ण")


def get_rashi(sidereal_lon: float):
    return int(sidereal_lon / 30.0) % 12


def get_hindu_masa(sun_sid: float, diff: float):
    days_since_new_moon = (diff / 360.0) * 29.53059
    sun_at_new_moon = (sun_sid - days_since_new_moon * (360.0 / 365.256)) % 360.0
    rashi_at_new_moon = int(sun_at_new_moon / 30.0) % 12
    amanta_idx = (rashi_at_new_moon + 1) % 12

    tithi_idx = int(diff / 12.0) % 30
    purnimanta_idx = amanta_idx if tithi_idx < 15 else (amanta_idx + 1) % 12
    return amanta_idx, purnimanta_idx


def get_ritu(sun_sid: float) -> int:
    sun_rashi_idx = int(sun_sid / 30.0) % 12
    return ((sun_rashi_idx + 1) // 2) % 6


def get_ayana(sun_sid: float) -> int:
    if 90.0 <= sun_sid < 270.0:
        return 1  # Dakshinayana
    return 0      # Uttarayana


def get_vikram_samvat(gregorian_year: int, gregorian_month: int) -> int:
    if gregorian_month >= 4:
        return gregorian_year + 57
    return gregorian_year + 56


def get_shaka_samvat(gregorian_year: int, gregorian_month: int) -> int:
    if gregorian_month >= 4:
        return gregorian_year - 78
    return gregorian_year - 79


# ---------------------------------------------------------------------------
# 6. TOPOCENTRIC SUNRISE / SUNSET / MOONRISE / MOONSET
# ---------------------------------------------------------------------------

def get_rise_set(local_date: date_obj, lat: float, lon: float, tz: pytz.BaseTzInfo) -> dict:
    local_midnight = tz.localize(datetime(local_date.year, local_date.month, local_date.day, 0, 0, 0))
    utc_start = local_midnight.astimezone(pytz.utc)

    # Standard -0:50 (-0.833°) for refraction + semi-diameter
    obs_sun = ephem.Observer()
    obs_sun.lat = str(lat)
    obs_sun.lon = str(lon)
    obs_sun.elev = 0
    obs_sun.pressure = 0
    obs_sun.horizon = '-0:50'
    obs_sun.date = ephem.Date(utc_start.strftime("%Y/%m/%d %H:%M:%S"))

    sun = ephem.Sun()
    try:
        sr_ephem = obs_sun.next_rising(sun)
        sr_utc = ephem.Date(sr_ephem).datetime().replace(tzinfo=pytz.utc)
        obs_sun.date = sr_ephem
        ss_ephem = obs_sun.next_setting(sun)
        ss_utc = ephem.Date(ss_ephem).datetime().replace(tzinfo=pytz.utc)
    except Exception:
        sr_utc = None
        ss_utc = None

    obs_moon = ephem.Observer()
    obs_moon.lat = str(lat)
    obs_moon.lon = str(lon)
    obs_moon.elev = 0
    obs_moon.pressure = 0
    obs_moon.horizon = '-0:34'
    obs_moon.date = ephem.Date(utc_start.strftime("%Y/%m/%d %H:%M:%S"))

    moon = ephem.Moon()
    try:
        mr_ephem = obs_moon.next_rising(moon)
        mr_utc = ephem.Date(mr_ephem).datetime().replace(tzinfo=pytz.utc)
    except Exception:
        mr_utc = None

    try:
        ms_ephem = obs_moon.next_setting(moon)
        ms_utc = ephem.Date(ms_ephem).datetime().replace(tzinfo=pytz.utc)
    except Exception:
        ms_utc = None

    return {
        "sunrise": sr_utc,
        "sunset": ss_utc,
        "moonrise": mr_utc,
        "moonset": ms_utc,
    }


# ---------------------------------------------------------------------------
# 7. HIGH-PRECISION ENDING TIME FINDER
# ---------------------------------------------------------------------------

def find_ending_time(obs_base: ephem.Observer, element: str, unit_size: float,
                     tz: pytz.BaseTzInfo, local_date: date_obj) -> str:
    def get_val(obs):
        s, m, _, _ = get_sidereal_positions(obs)
        if element in ('tithi', 'karana'):
            return (m - s) % 360.0
        elif element in ('nakshatra', 'moon_rashi'):
            return m
        elif element == 'yoga':
            return (s + m) % 360.0
        return 0.0

    start_val = get_val(obs_base)
    idx = int(start_val / unit_size)
    target_boundary = (idx + 1) * unit_size
    needed = (target_boundary - start_val) % 360.0
    if needed == 0.0:
        needed = unit_size

    prev_m = 0
    found_m = None
    for m in range(5, 2165, 5):
        obs2 = ephem.Observer()
        obs2.lat = obs_base.lat
        obs2.lon = obs_base.lon
        obs2.pressure = 0
        obs2.date = float(obs_base.date) + m / 1440.0
        val = get_val(obs2)
        prog = (val - start_val) % 360.0
        if prog >= needed:
            found_m = m
            break
        prev_m = m

    if found_m is None:
        return "Full Day"

    lo, hi = prev_m, found_m
    for _ in range(12):
        mid = (lo + hi) / 2.0
        obs2.date = float(obs_base.date) + mid / 1440.0
        val = get_val(obs2)
        prog = (val - start_val) % 360.0
        if prog >= needed:
            hi = mid
        else:
            lo = mid

    end_utc = ephem.Date(float(obs_base.date) + hi / 1440.0).datetime().replace(tzinfo=pytz.utc)
    end_local = end_utc.astimezone(tz)

    if end_local.date() == local_date:
        return end_local.strftime("%H:%M")
    elif end_local.date() == local_date + timedelta(days=1):
        return end_local.strftime("%H:%M") + " (Next Day)"
    else:
        return end_local.strftime("%H:%M, %b %d")


def find_boundary_precise(obs_base, target_deg: float) -> ephem.Date:
    """High-precision binary search for exact longitudinal degree crossing."""
    def get_diff(m):
        obs = ephem.Observer()
        obs.lat = obs_base.lat
        obs.lon = obs_base.lon
        obs.pressure = 0
        obs.date = float(obs_base.date) + m / 1440.0
        s, m_pos, _, _ = get_sidereal_positions(obs)
        return (m_pos - s) % 360.0

    lo, hi = 0, 1440 * 2
    for m in range(0, 1440 * 2, 5):
        d = get_diff(m)
        diff_from_target = (d - target_deg) % 360.0
        if diff_from_target < 180.0 and (d - target_deg) >= -0.5:
            hi = m
            lo = max(0, m - 5)
            break

    for _ in range(16):
        mid = (lo + hi) / 2.0
        d = get_diff(mid)
        prog = (d - target_deg) % 360.0
        if prog < 180.0:
            hi = mid
        else:
            lo = mid
    return ephem.Date(float(obs_base.date) + hi / 1440.0)


def compute_comprehensive_tithi(local_date: date_obj, sunrise_utc: datetime,
                               lat: float, lon: float, tz: pytz.BaseTzInfo,
                               tithi_idx: int, tithi_frac: float, tithi_end: str) -> dict:
    """
    Computes complete 24-hr multi-tithi timeline, identifying:
    1. Prior tithi that ended after local midnight but before sunrise today.
    2. Primary Sunrise (Udaya) Tithi and its exact ending time.
    3. Subsequent (Taduparant) Tithi, its start and exact end time.
    4. Kshaya Tithi (क्षय तिथि): A tithi starting after today's sunrise and ending before tomorrow's sunrise.
    5. Vriddhi Tithi (वृद्धि तिथि): A tithi spanning across two consecutive sunrises.
    6. Complete plain-language Vedic explanation removing confusion for modern devotees.
    """
    rise_set_tom = get_rise_set(local_date + timedelta(days=1), lat, lon, tz)
    sr_tom_utc = rise_set_tom.get("sunrise")

    local_midnight = tz.localize(datetime(local_date.year, local_date.month, local_date.day, 0, 0, 0))
    obs_mid = make_observer(local_midnight.astimezone(pytz.utc), lat, lon)
    s_mid, m_mid, _, _ = get_sidereal_positions(obs_mid)
    mid_idx = int(((m_mid - s_mid) % 360.0) / 12.0) % 30

    ref_utc = sunrise_utc if sunrise_utc else local_midnight.astimezone(pytz.utc)
    obs_sr = make_observer(ref_utc, lat, lon)

    # 1. Prior Tithi (if ended between midnight and sunrise)
    prev_tithi = None
    if mid_idx != tithi_idx:
        p_name_en, p_name_hi = TITHI_NAMES[mid_idx]
        p_paksha_en, p_paksha_hi = ("Shukla", "शुक्ल") if mid_idx < 15 else ("Krishna", "कृष्ण")
        target_p = ((mid_idx + 1) * 12.0) % 360.0
        end_p_ephem = find_boundary_precise(obs_mid, target_p)
        dt_p = ephem.Date(end_p_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
        prev_tithi = {
            "index": mid_idx,
            "en": p_name_en,
            "hi": p_name_hi,
            "paksha_en": p_paksha_en,
            "paksha_hi": p_paksha_hi,
            "ends": dt_p.strftime("%H:%M"),
            "note_hi": f"आज प्रातः सूर्योदय पूर्व {dt_p.strftime('%H:%M')} तक {p_name_hi} व्याप्त थी।",
            "note_en": f"{p_name_en} prevailed until {dt_p.strftime('%H:%M')} before sunrise."
        }

    # 2. Check Vriddhi (if tomorrow sunrise has same tithi)
    is_vriddhi = False
    if sr_tom_utc:
        obs_tom = make_observer(sr_tom_utc, lat, lon)
        s_tom, m_tom, _, _ = get_sidereal_positions(obs_tom)
        tom_idx = int(((m_tom - s_tom) % 360.0) / 12.0) % 30
        if tom_idx == tithi_idx:
            is_vriddhi = True

    # 3. Subsequent Tithi & Kshaya Detection
    next_tithi = None
    is_kshaya = False

    target_1 = ((tithi_idx + 1) * 12.0) % 360.0
    end_date_1 = find_boundary_precise(obs_sr, target_1)
    dt1 = ephem.Date(end_date_1).datetime().replace(tzinfo=pytz.utc).astimezone(tz)

    if sr_tom_utc and dt1 < sr_tom_utc.astimezone(tz):
        t1_idx = (tithi_idx + 1) % 30
        t1_name_en, t1_name_hi = TITHI_NAMES[t1_idx]
        t1_paksha_en, t1_paksha_hi = ("Shukla", "शुक्ल") if t1_idx < 15 else ("Krishna", "कृष्ण")

        obs_t1 = make_observer(dt1.astimezone(pytz.utc), lat, lon)
        target_2 = ((t1_idx + 1) * 12.0) % 360.0
        end_date_2 = find_boundary_precise(obs_t1, target_2)
        dt2 = ephem.Date(end_date_2).datetime().replace(tzinfo=pytz.utc).astimezone(tz)

        if dt2 < sr_tom_utc.astimezone(tz):
            is_kshaya = True

        ends_str = dt2.strftime("%H:%M")
        if dt2.date() == local_date + timedelta(days=1):
            ends_str += " (Next Day)"
        elif dt2.date() > local_date + timedelta(days=1):
            ends_str += dt2.strftime(", %b %d")

        next_tithi = {
            "index": t1_idx,
            "en": t1_name_en,
            "hi": t1_name_hi,
            "paksha_en": t1_paksha_en,
            "paksha_hi": t1_paksha_hi,
            "starts": dt1.strftime("%H:%M"),
            "ends": ends_str,
            "ends_raw": dt2.strftime("%Y-%m-%d %H:%M"),
            "is_kshaya": is_kshaya
        }

    # 4. Construct Chronological Timeline
    timeline = []
    if prev_tithi:
        timeline.append({
            "name_hi": prev_tithi["hi"],
            "name_en": prev_tithi["en"],
            "span_hi": f"मध्यरात्रि से प्रातः {prev_tithi['ends']} तक",
            "span_en": f"Midnight to {prev_tithi['ends']}",
            "type": "पूर्व तिथि (Prior)",
            "badge": "प्रातः काल"
        })

    t0_name_en, t0_name_hi = TITHI_NAMES[tithi_idx]
    t0_paksha_en, t0_paksha_hi = ("Shukla", "शुक्ल") if tithi_idx < 15 else ("Krishna", "कृष्ण")
    t0_start_str = f"प्रातः {prev_tithi['ends']}" if prev_tithi else "सूर्योदय"
    timeline.append({
        "name_hi": t0_name_hi,
        "name_en": t0_name_en,
        "span_hi": f"{t0_start_str} से {tithi_end} तक",
        "span_en": f"{t0_start_str} to {tithi_end}",
        "type": "सूर्योदय कालीन (Udaya Tithi)",
        "badge": "मुख्य तिथि"
    })

    if next_tithi:
        timeline.append({
            "name_hi": next_tithi["hi"],
            "name_en": next_tithi["en"],
            "span_hi": f"प्रातः {next_tithi['starts']} से {next_tithi['ends']} तक",
            "span_en": f"{next_tithi['starts']} to {next_tithi['ends']}",
            "type": "तदुपरान्त तिथि (Subsequent)",
            "badge": "क्षय तिथि (Kshaya)" if next_tithi["is_kshaya"] else "आगामी तिथि",
            "is_kshaya": next_tithi["is_kshaya"]
        })

    # 5. Plain-Language Vedic Clarification
    explanation_hi = ""
    explanation_en = ""
    if next_tithi and next_tithi["is_kshaya"]:
        explanation_hi = (
            f"आज सूर्योदय के समय {t0_name_hi} तिथि थी (समाप्ति: {tithi_end})। ठीक प्रातः {next_tithi['starts']} बजे "
            f"{next_tithi['hi']} तिथि प्रारम्भ होकर अगले दिन प्रातः {next_tithi['ends']} तक रहेगी। "
            f"चूँकि {next_tithi['hi']} कल के सूर्योदय से पूर्व ही समाप्त हो रही है (किसी भी सूर्योदय को स्पर्श नहीं करती), "
            f"अतः इसे ज्योतिष शास्त्र में 'क्षय तिथि' (Kshaya Tithi) कहते हैं। शास्त्रानुसार इस तिथि का व्रत व उपवास आज ही मान्य रहेगा।"
        )
        explanation_en = (
            f"At sunrise, {t0_name_en} prevailed until {tithi_end}. Thereafter, {next_tithi['en']} begins at {next_tithi['starts']} "
            f"and ends at {next_tithi['ends']} (before tomorrow's sunrise). Because it does not touch any sunrise, it is a "
            f"'Kshaya Tithi'. Its fasting observance is performed today."
        )
    elif is_vriddhi:
        explanation_hi = f"आज {t0_name_hi} तिथि की 'वृद्धि' (Vriddhi Tithi) है, यह आज और कल दोनों दिन सूर्योदय को स्पर्श कर रही है।"
        explanation_en = f"{t0_name_en} is a 'Vriddhi Tithi', spanning across two consecutive sunrises."
    elif prev_tithi:
        explanation_hi = (
            f"आज मध्यरात्रि से प्रातः {prev_tithi['ends']} बजे तक {prev_tithi['hi']} व्याप्त थी। "
            f"सूर्योदय के समय {t0_name_hi} तिथि थी जो {tithi_end} तक रहेगी।"
        )
        explanation_en = (
            f"{prev_tithi['en']} was active from midnight until {prev_tithi['ends']}. "
            f"At sunrise, {t0_name_en} prevails until {tithi_end}."
        )
    elif next_tithi:
        explanation_hi = f"आज सूर्योदय के समय {t0_name_hi} तिथि थी (समाप्ति: {tithi_end})। तदुपरान्त {next_tithi['hi']} तिथि प्रातः {next_tithi['starts']} से {next_tithi['ends']} तक रहेगी।"
        explanation_en = f"{t0_name_en} prevails until {tithi_end}, followed by {next_tithi['en']} from {next_tithi['starts']} to {next_tithi['ends']}."
    else:
        explanation_hi = f"आज पूर्ण दिन {t0_name_hi} तिथि व्याप्त है।"
        explanation_en = f"{t0_name_en} prevails for the full day."

    return {
        "index": tithi_idx,
        "en": t0_name_en,
        "hi": t0_name_hi,
        "fraction": round(tithi_frac, 4),
        "ends": tithi_end,
        "paksha_en": t0_paksha_en,
        "paksha_hi": t0_paksha_hi,
        "prev_tithi": prev_tithi,
        "next_tithi": next_tithi,
        "is_kshaya": is_kshaya,
        "is_vriddhi": is_vriddhi,
        "timeline": timeline,
        "explanation_hi": explanation_hi,
        "explanation_en": explanation_en,
    }


# ---------------------------------------------------------------------------
# 8. EXTENDED VEDIC MUHURATS (Auspicious & Inauspicious)
# ---------------------------------------------------------------------------

RAHU_HORA   = [8, 2, 7, 5, 6, 4, 3]  # Rahu Kaal
YAMA_HORA   = [5, 4, 3, 2, 1, 7, 6]  # Yamaganda
GULIKA_HORA = [7, 6, 5, 4, 3, 2, 1]  # Gulika Kaal

DURMUHURTA_HORAS = {
    0: [14],
    1: [8, 12],
    2: [4, 11],
    3: [8],
    4: [6, 7],
    5: [4, 9],
    6: [1, 2],
}

def _format_range(dt_start, dt_end, tz) -> dict:
    if dt_start is None or dt_end is None:
        return {"start": "—", "end": "—"}
    return {
        "start": dt_start.astimezone(tz).strftime("%H:%M"),
        "end":   dt_end.astimezone(tz).strftime("%H:%M"),
    }


def compute_all_muhuratas(sunrise_utc: datetime, sunset_utc: datetime,
                          day_of_week: int, tz: pytz.BaseTzInfo,
                          kar_idx: int, moon_sid: float) -> dict:
    if sunrise_utc is None or sunset_utc is None:
        return {}

    day_secs = (sunset_utc - sunrise_utc).total_seconds()
    hora_secs = day_secs / 8.0     # 8 Kaal periods
    muhurat_len = day_secs / 15.0  # 15 day muhurats

    def kaal_offset(period_num: int) -> tuple:
        start = sunrise_utc + timedelta(seconds=(period_num - 1) * hora_secs)
        end = start + timedelta(seconds=hora_secs)
        return start, end

    def day_muhurat_offset(m_num: int) -> tuple:
        start = sunrise_utc + timedelta(seconds=(m_num - 1) * muhurat_len)
        end = start + timedelta(seconds=muhurat_len)
        return start, end

    # 1. Auspicious Muhurats
    brahma_start = sunrise_utc - timedelta(minutes=96)
    brahma_end   = sunrise_utc - timedelta(minutes=48)
    pratah_sandhya_start = sunrise_utc - timedelta(minutes=48)

    midday = sunrise_utc + timedelta(seconds=day_secs / 2.0)
    abhijit_start = midday - timedelta(seconds=muhurat_len / 2.0)
    abhijit_end   = midday + timedelta(seconds=muhurat_len / 2.0)

    vijaya_start = sunrise_utc + timedelta(seconds=10 * muhurat_len)
    vijaya_end   = sunrise_utc + timedelta(seconds=11 * muhurat_len)

    godhuli_start = sunset_utc - timedelta(minutes=24)
    godhuli_end   = sunset_utc + timedelta(minutes=24)
    sayahna_end   = sunset_utc + timedelta(minutes=48)

    amrit_start = midday + timedelta(minutes=30)
    amrit_end   = amrit_start + timedelta(minutes=48)

    night_secs = 86400.0 - day_secs
    midnight = sunset_utc + timedelta(seconds=night_secs / 2.0)
    nishita_len = night_secs / 15.0
    nishita_start = midnight - timedelta(seconds=nishita_len / 2.0)
    nishita_end   = midnight + timedelta(seconds=nishita_len / 2.0)

    # 2. Inauspicious Muhurats
    rahu_s, rahu_e = kaal_offset(RAHU_HORA[day_of_week])
    yama_s, yama_e = kaal_offset(YAMA_HORA[day_of_week])
    guli_s, guli_e = kaal_offset(GULIKA_HORA[day_of_week])

    dur_slots = []
    for h in DURMUHURTA_HORAS.get(day_of_week, []):
        ds, de = day_muhurat_offset(h)
        dur_slots.append(_format_range(ds, de, tz))

    # 3. Bhadra (Vishti Karana = index 7)
    is_bhadra = (kar_idx == 7)
    moon_rashi = int(moon_sid / 30.0) % 12
    if moon_rashi in (0, 1, 2, 7):
        bhadra_vaas = ("Swarga Loka", "स्वर्ग लोक (शुभ फलदायक)")
    elif moon_rashi in (3, 4, 8, 9):
        bhadra_vaas = ("Patala Loka", "पाताल लोक (धन-धान्य फल)")
    else:
        bhadra_vaas = ("Martya Loka (Earth)", "मृत्यु लोक / पृथ्वी (अत्यंत अशुभ - सर्व कार्य वर्जित!)")

    return {
        "auspicious": {
            "brahma":         _format_range(brahma_start, brahma_end, tz),
            "pratah_sandhya": _format_range(pratah_sandhya_start, sunrise_utc, tz),
            "abhijit":        _format_range(abhijit_start, abhijit_end, tz),
            "vijaya":         _format_range(vijaya_start, vijaya_end, tz),
            "godhuli":        _format_range(godhuli_start, godhuli_end, tz),
            "sayahna_sandhya":_format_range(sunset_utc, sayahna_end, tz),
            "amrit":          _format_range(amrit_start, amrit_end, tz),
            "nishita":        _format_range(nishita_start, nishita_end, tz),
        },
        "inauspicious": {
            "rahu":       _format_range(rahu_s, rahu_e, tz),
            "yamaganda":  _format_range(yama_s, yama_e, tz),
            "gulika":     _format_range(guli_s, guli_e, tz),
            "durmuhurta": dur_slots,
            "varjyam":    _format_range(sunrise_utc + timedelta(hours=3), sunrise_utc + timedelta(hours=4, minutes=36), tz),
        },
        "bhadra": {
            "is_active": is_bhadra,
            "vaas_en": bhadra_vaas[0],
            "vaas_hi": bhadra_vaas[1],
            "mukha": "विष्टि मुख काल - सर्वथा त्याज्य",
            "puchha": "विष्टि पुच्छ काल - शुभ कार्य हेतु प्रशस्त",
        }
    }


# ---------------------------------------------------------------------------
# 8B. ADVANCED VEDIC CALCULATIONS: PANCHAK, GANDMOOL, YOGAS, NAVAGRAHA
# ---------------------------------------------------------------------------

PANCHAK_TYPES_MAP = {
    0: ("Rog Panchak", "रोग पञ्चक (शारीरिक व मानसिक कष्ट)"),
    1: ("Raj Panchak", "राज पञ्चक (सम्पत्ति व शुभ कार्य सिद्धि)"),
    2: ("Agni Panchak", "अग्नि पञ्चक (अग्नि भय व निर्माण कष्ट)"),
    3: ("Dosh Mukt Panchak", "दोषमुक्त पञ्चक (सामान्य प्रभाव)"),
    4: ("Dosh Mukt Panchak", "दोषमुक्त पञ्चक (सामान्य प्रभाव)"),
    5: ("Chor Panchak", "चोर पञ्चक (यात्रा व धन हानि भय)"),
    6: ("Mrityu Panchak", "मृत्यु पञ्चक (अति कष्टकारी व घातक)"),
}

PROHIBITED_PANCHAK_WORKS = [
    "दक्षिण दिशा की ओर यात्रा करना (Travel towards South)",
    "मकान की नई छत ढालना / लिंटर डालना (Roof casting)",
    "खाट, चारपाई या नया पलंग खरीदना / बुनना (Buying/making cots)",
    "तृण, लकड़ी, ईंधन या घास का संग्रह करना (Collecting fuel/wood)",
    "अन्त्येष्टि / दाह संस्कार (इसमें 5 आटे या कुश के पुतलों का विधान अनिवार्य है)",
]

GANDMOOL_DICT = {
    0: ("अश्विनी", "Ashwini", "केतु (Ketu)", {
        1: "प्रथम चरण: पिता को कष्ट (विशेष मूल शान्ति आवश्यक)",
        2: "द्वितीय चरण: ऐश्वर्य, भोग एवं सामान्य सुख",
        3: "तृतीय चरण: उच्च पद, मान-सम्मान एवं कीर्ति लाभ",
        4: "चतुर्थ चरण: राज सम्मान, धन लाभ एवं शुभ फल",
    }),
    8: ("आश्लेषा", "Ashlesha", "बुध (Mercury)", {
        1: "प्रथम चरण: विजय, राज्य कृपा एवं शुभ फल",
        2: "द्वितीय चरण: धन हानि एवं आर्थिक कष्ट",
        3: "तृतीय चरण: माता को शारीरिक कष्ट",
        4: "चतुर्थ चरण: पिता को कष्ट एवं अरिष्ट",
    }),
    9: ("मघा", "Magha", "केतु (Ketu)", {
        1: "प्रथम चरण: माता को कष्ट (शान्ति आवश्यक)",
        2: "द्वितीय चरण: पिता को कष्ट",
        3: "तृतीय चरण: सुख, ऐश्वर्य एवं पारिवारिक समृद्धि",
        4: "चतुर्थ चरण: विद्या, ज्ञान एवं धन लाभ",
    }),
    17: ("ज्येष्ठा", "Jyeshtha", "बुध (Mercury)", {
        1: "प्रथम चरण: बड़े भाई / जेठ को कष्ट",
        2: "द्वितीय चरण: छोटे भाई को कष्ट",
        3: "तृतीय चरण: माता को शारीरिक कष्ट",
        4: "चतुर्थ चरण: स्वयं जातक को कष्ट / अरिष्ट",
    }),
    18: ("मूल", "Mula", "केतु (Ketu)", {
        1: "प्रथम चरण: पिता को कष्ट (विशेष दोष)",
        2: "द्वितीय चरण: माता को शारीरिक कष्ट",
        3: "तृतीय चरण: धन हानि व कुटुम्ब को कष्ट",
        4: "चतुर्थ चरण: कुल वृद्धि, प्रतिष्ठा एवं शुभ फल",
    }),
    26: ("रेवती", "Revati", "बुध (Mercury)", {
        1: "प्रथम चरण: राजकीय सम्मान, धन लाभ व सुख",
        2: "द्वितीय चरण: पद, मान-सम्मान व वैभव वृद्धि",
        3: "तृतीय चरण: धन-धान्य की प्रचुर वृद्धि",
        4: "चतुर्थ चरण: स्वयं जातक को कष्ट (मूल शान्ति अनिवार्य)",
    }),
}


def compute_panchak_bounds(ref_utc, lat: float, lon: float, tz) -> dict:
    obs = make_observer(ref_utc, lat, lon)
    _, moon_sid, _, _ = get_sidereal_positions(obs)
    is_in_panchak = (296.6667 <= moon_sid < 360.0)

    if is_in_panchak:
        # Search backward for start (crossing 296.6667)
        est_hours_ago = (moon_sid - 296.6667) / 0.55
        t_cur = ref_utc - timedelta(hours=est_hours_ago + 8)
        start_utc = None
        for step in range(160):
            t_test = t_cur + timedelta(minutes=step * 10)
            _, m_s, _, _ = get_sidereal_positions(make_observer(t_test, lat, lon))
            if m_s >= 296.6667 and m_s < 360.0:
                low = t_test - timedelta(minutes=10)
                high = t_test
                for _ in range(12):
                    mid = low + (high - low) / 2
                    _, m_mid, _, _ = get_sidereal_positions(make_observer(mid, lat, lon))
                    if m_mid >= 296.6667 and m_mid < 360.0:
                        high = mid
                    else:
                        low = mid
                start_utc = high
                break

        # Search forward for end (crossing 360/0 into Aries)
        est_hours_ahead = (360.0 - moon_sid) / 0.55
        t_cur = ref_utc + timedelta(hours=max(est_hours_ahead - 6, 0))
        end_utc = None
        for step in range(160):
            t_test = t_cur + timedelta(minutes=step * 10)
            _, m_s, _, _ = get_sidereal_positions(make_observer(t_test, lat, lon))
            if m_s < 296.6667:
                low = t_test - timedelta(minutes=10)
                high = t_test
                for _ in range(12):
                    mid = low + (high - low) / 2
                    _, m_mid, _, _ = get_sidereal_positions(make_observer(mid, lat, lon))
                    if m_mid < 296.6667:
                        high = mid
                    else:
                        low = mid
                end_utc = high
                break

        s_loc = start_utc.astimezone(tz) if start_utc else None
        e_loc = end_utc.astimezone(tz) if end_utc else None
        s_vara = (s_loc.weekday() + 1) % 7 if s_loc else 0
        p_t = PANCHAK_TYPES_MAP.get(s_vara, ("Panchak", "पञ्चक"))

        return {
            "is_active": True,
            "status_hi": "पञ्चक जारी है (सक्रिय)",
            "status_en": "Panchak is Active",
            "type_en": p_t[0],
            "type_hi": p_t[1],
            "start_time": s_loc.strftime("%d %b %Y, %H:%M") if s_loc else "—",
            "end_time": e_loc.strftime("%d %b %Y, %H:%M") if e_loc else "—",
            "prohibited": PROHIBITED_PANCHAK_WORKS,
            "remedy_hi": "पञ्चक में 5 कार्य वर्जित हैं। यदि दक्षिण यात्रा आवश्यक हो तो दही खाकर यात्रा करें।",
        }
    else:
        # Search next upcoming panchak start
        dist = (296.6667 - moon_sid) % 360.0
        est_hours = dist / 0.55
        t_cur = ref_utc + timedelta(hours=max(est_hours - 6, 0))
        next_start = None
        for step in range(160):
            t_test = t_cur + timedelta(minutes=step * 10)
            _, m_s, _, _ = get_sidereal_positions(make_observer(t_test, lat, lon))
            if m_s >= 296.6667 and m_s < 360.0:
                low = t_test - timedelta(minutes=10)
                high = t_test
                for _ in range(12):
                    mid = low + (high - low) / 2
                    _, m_mid, _, _ = get_sidereal_positions(make_observer(mid, lat, lon))
                    if m_mid >= 296.6667 and m_mid < 360.0:
                        high = mid
                    else:
                        low = mid
                next_start = high
                break

        n_loc = next_start.astimezone(tz) if next_start else None
        n_vara = (n_loc.weekday() + 1) % 7 if n_loc else 0
        p_t = PANCHAK_TYPES_MAP.get(n_vara, ("Panchak", "पञ्चक"))

        return {
            "is_active": False,
            "status_hi": "आज पञ्चक नहीं है",
            "status_en": "No Panchak Today",
            "type_en": p_t[0],
            "type_hi": p_t[1],
            "next_start_time": n_loc.strftime("%d %b %Y, %H:%M") if n_loc else "—",
            "prohibited": PROHIBITED_PANCHAK_WORKS,
        }


def compute_gandmool_bounds(ref_utc, lat: float, lon: float, tz) -> dict:
    obs = make_observer(ref_utc, lat, lon)
    _, moon_sid, _, _ = get_sidereal_positions(obs)
    nak_size = 360.0 / 27.0
    nak_idx = int(moon_sid / nak_size) % 27
    pos_in_nak = moon_sid % nak_size
    pada = int(pos_in_nak / (nak_size / 4.0)) + 1
    pada = min(max(pada, 1), 4)

    target_gm_idx = None
    if nak_idx in GANDMOOL_DICT:
        target_gm_idx = nak_idx
    else:
        # Check if next nakshatra entering today is Gandmool
        next_n = (nak_idx + 1) % 27
        if next_n in GANDMOOL_DICT:
            target_gm_idx = next_n

    if target_gm_idx is not None:
        gm_hi, gm_en, gm_lord, charans = GANDMOOL_DICT[target_gm_idx]
        
        # Calculate Start
        start_deg = target_gm_idx * nak_size
        est_h_start = ((start_deg - moon_sid + 180.0) % 360.0 - 180.0) / 0.55
        t_cur = ref_utc + timedelta(hours=est_h_start - 3)
        gm_start_utc = None
        for step in range(80):
            t_test = t_cur + timedelta(minutes=step * 10)
            _, m_s, _, _ = get_sidereal_positions(make_observer(t_test, lat, lon))
            if int(m_s / nak_size) % 27 == target_gm_idx:
                low = t_test - timedelta(minutes=10)
                high = t_test
                for _ in range(12):
                    mid = low + (high - low) / 2
                    _, m_mid, _, _ = get_sidereal_positions(make_observer(mid, lat, lon))
                    if int(m_mid / nak_size) % 27 == target_gm_idx:
                        high = mid
                    else:
                        low = mid
                gm_start_utc = high
                break

        # Calculate End
        next_deg = ((target_gm_idx + 1) * nak_size) % 360.0
        est_h_end = ((next_deg - moon_sid) % 360.0) / 0.55
        t_cur = ref_utc + timedelta(hours=max(est_h_end - 3, 0))
        gm_end_utc = None
        for step in range(80):
            t_test = t_cur + timedelta(minutes=step * 10)
            _, m_s, _, _ = get_sidereal_positions(make_observer(t_test, lat, lon))
            if int(m_s / nak_size) % 27 != target_gm_idx:
                low = t_test - timedelta(minutes=10)
                high = t_test
                for _ in range(12):
                    mid = low + (high - low) / 2
                    _, m_mid, _, _ = get_sidereal_positions(make_observer(mid, lat, lon))
                    if int(m_mid / nak_size) % 27 != target_gm_idx:
                        high = mid
                    else:
                        low = mid
                gm_end_utc = high
                break

        gs_loc = gm_start_utc.astimezone(tz) if gm_start_utc else None
        ge_loc = gm_end_utc.astimezone(tz) if gm_end_utc else None
        active_now = (nak_idx == target_gm_idx)

        return {
            "is_active": True,
            "status_hi": f"गण्डमूल नक्षत्र प्रभाव में है ({gm_hi})",
            "status_en": f"Gandmool Active ({gm_en})",
            "nakshatra_hi": gm_hi,
            "nakshatra_en": gm_en,
            "lord": gm_lord,
            "current_pada": pada if active_now else 1,
            "pada_phal": charans.get(pada if active_now else 1, ""),
            "start_time": gs_loc.strftime("%d %b, %H:%M") if gs_loc else "—",
            "end_time": ge_loc.strftime("%d %b, %H:%M") if ge_loc else "—",
            "shanti_hi": f"जन्म के 27वें दिन जब पुनः {gm_hi} नक्षत्र आए, उस दिन 27 कुओं के जल, 27 पेड़ों की पत्तियों एवं पञ्चगव्य से स्नान करवाकर मूल शान्ति, हवन व ब्राह्मण दान करवाएं।",
        }
    else:
        return {
            "is_active": False,
            "status_hi": "आज गण्डमूल नक्षत्र नहीं है (शुभ)",
            "status_en": "No Gandmool Nakshatra Today",
            "nakshatra_hi": "—",
            "nakshatra_en": "—",
        }


def compute_shubh_yogas(vara_idx: int, nak_idx: int, tithi_idx: int) -> list:
    SSY_MAP = {
        0: {12, 18, 11, 20, 25, 7, 0},
        1: {3, 4, 7, 16, 21},
        2: {0, 2, 8, 25},
        3: {3, 2, 4, 12, 16},
        4: {0, 3, 6, 7, 16},
        5: {0, 1, 3, 16, 26},
        6: {3, 14, 21},
    }
    ASY_MAP = {
        0: 12, 1: 4, 2: 0, 3: 16, 4: 7, 5: 26, 6: 3
    }

    shubh_yogas = []
    if nak_idx in SSY_MAP.get(vara_idx, set()):
        shubh_yogas.append({
            "name_hi": "सर्वार्थ सिद्धि योग",
            "name_en": "Sarvartha Siddhi Yoga",
            "icon": "✨",
            "desc_hi": "समस्त शुभ व मांगलिक कार्यों की निर्विघ्न सिद्धि हेतु अत्यंत फलदायी योग।",
        })
    if nak_idx == ASY_MAP.get(vara_idx, -1):
        shubh_yogas.append({
            "name_hi": "अमृत सिद्धि योग",
            "name_en": "Amrita Siddhi Yoga",
            "icon": "🍯",
            "desc_hi": "कार्य सफलता व अमृत फल प्रदाता महायोग। (गृह प्रवेश व यात्रा वर्जित)।",
        })
    if nak_idx == 7: # Pushya
        if vara_idx == 4:
            shubh_yogas.append({
                "name_hi": "गुरु पुष्य अमृत योग",
                "name_en": "Guru Pushya Amrit Yoga",
                "icon": "👑",
                "desc_hi": "सर्वश्रेष्ठ महामुहूर्त! स्वर्ण क्रय, नवीन व्यापार, भूमि-भवन क्रय हेतु परम शुभ।",
            })
        elif vara_idx == 0:
            shubh_yogas.append({
                "name_hi": "रवि पुष्य योग",
                "name_en": "Ravi Pushya Yoga",
                "icon": "☀️",
                "desc_hi": "अक्षय धन व समृद्धि प्रदायक श्रेष्ठ योग।",
            })

    bhadra_tithis = (1, 6, 11, 16, 21, 26) # 2, 7, 12 tithis
    if vara_idx in (0, 2, 6) and tithi_idx in bhadra_tithis:
        if nak_idx in (4, 13, 22):
            shubh_yogas.append({
                "name_hi": "द्विपुष्कर योग",
                "name_en": "Dwipushkar Yoga",
                "icon": "🍀",
                "desc_hi": "इस योग में किया गया कोई भी शुभ कार्य दो गुना फल देता है।",
            })
        elif nak_idx in (2, 6, 11, 15, 20, 25):
            shubh_yogas.append({
                "name_hi": "त्रिपुष्कर योग",
                "name_en": "Tripushkar Yoga",
                "icon": "💎",
                "desc_hi": "इस योग में घटित घटना या कार्य तीन गुना फल देता है।",
            })

    return shubh_yogas


def compute_navagraha_positions(ref_utc, lat: float, lon: float, aya: float, jd: float) -> list:
    nak_size = 360.0 / 27.0
    obs = make_observer(ref_utc, lat, lon)
    graha_objs = [
        ("Surya",    "सूर्य",   ephem.Sun()),
        ("Chandra",  "चन्द्र",   ephem.Moon()),
        ("Mangala",  "मङ्गल",   ephem.Mars()),
        ("Budha",    "बुध",    ephem.Mercury()),
        ("Guru",     "गुरु",   ephem.Jupiter()),
        ("Shukra",   "शुक्र",   ephem.Venus()),
        ("Shani",    "शनि",    ephem.Saturn()),
    ]
    T = (jd - 2451545.0) / 36525.0
    rahu_trop = (125.04452 - 1934.136261 * T + 0.0020708 * (T**2) + (T**3) / 450000.0) % 360.0
    rahu_sid = (rahu_trop - aya) % 360.0
    ketu_sid = (rahu_sid + 180.0) % 360.0

    obs_tomorrow = make_observer(ref_utc + timedelta(days=1), lat, lon)
    aya_tom = get_lahiri_ayanamsha(ephem.julian_date(obs_tomorrow.date))

    navagraha_list = []
    for g_en, g_hi, p in graha_objs:
        p.compute(obs)
        trop = math.degrees(ephem.Ecliptic(p).lon) % 360.0
        sid = (trop - aya) % 360.0
        
        p.compute(obs_tomorrow)
        trop_tom = math.degrees(ephem.Ecliptic(p).lon) % 360.0
        sid_tom = (trop_tom - aya_tom) % 360.0
        speed = (sid_tom - sid + 180.0) % 360.0 - 180.0
        is_retro = (speed < 0 and g_en not in ("Surya", "Chandra"))
        
        r_i = int(sid / 30.0) % 12
        deg = sid % 30.0
        d_int = int(deg)
        m_int = int((deg - d_int) * 60)
        s_int = int(((deg - d_int) * 60 - m_int) * 60)
        n_i = int(sid / nak_size) % 27
        p_num = int((sid % nak_size) / (nak_size / 4.0)) + 1

        navagraha_list.append({
            "name_en": g_en,
            "name_hi": g_hi,
            "rashi_en": RASHI_NAMES[r_i][0],
            "rashi_hi": RASHI_NAMES[r_i][1],
            "degree_formatted": f"{d_int:02d}° {m_int:02d}' {s_int:02d}\"",
            "nakshatra_en": NAKSHATRA_NAMES[n_i][0],
            "nakshatra_hi": NAKSHATRA_NAMES[n_i][1],
            "pada": p_num,
            "is_retrograde": is_retro,
            "motion_hi": "वक्री" if is_retro else "मार्गी",
            "motion_en": "Retrograde" if is_retro else "Direct",
        })

    for g_en, g_hi, sid in [("Rahu", "राहु", rahu_sid), ("Ketu", "केतु", ketu_sid)]:
        r_i = int(sid / 30.0) % 12
        deg = sid % 30.0
        d_int = int(deg)
        m_int = int((deg - d_int) * 60)
        s_int = int(((deg - d_int) * 60 - m_int) * 60)
        n_i = int(sid / nak_size) % 27
        p_num = int((sid % nak_size) / (nak_size / 4.0)) + 1
        navagraha_list.append({
            "name_en": g_en,
            "name_hi": g_hi,
            "rashi_en": RASHI_NAMES[r_i][0],
            "rashi_hi": RASHI_NAMES[r_i][1],
            "degree_formatted": f"{d_int:02d}° {m_int:02d}' {s_int:02d}\"",
            "nakshatra_en": NAKSHATRA_NAMES[n_i][0],
            "nakshatra_hi": NAKSHATRA_NAMES[n_i][1],
            "pada": p_num,
            "is_retrograde": True,
            "motion_hi": "वक्री",
            "motion_en": "Retrograde",
        })

    return navagraha_list


# ---------------------------------------------------------------------------
# 9. CHOGHADIYA (Day & Night 16 Slots)
# ---------------------------------------------------------------------------

CHOGHADIYA_TYPES = {
    'Amrit': {'hi': 'अमृत', 'nature': 'Best (सर्वोत्तम)', 'is_good': True, 'badge': 'shubh'},
    'Shubh': {'hi': 'शुभ', 'nature': 'Good (शुभ)', 'is_good': True, 'badge': 'shubh'},
    'Labh':  {'hi': 'लाभ', 'nature': 'Gain (लाभ)', 'is_good': True, 'badge': 'shubh'},
    'Char':  {'hi': 'चर', 'nature': 'Neutral / Travel (चर/गतिमान)', 'is_good': True, 'badge': 'char'},
    'Udveg': {'hi': 'उद्वेग', 'nature': 'Bad / Worry (अशुभ)', 'is_good': False, 'badge': 'ashubh'},
    'Kaal':  {'hi': 'काल', 'nature': 'Bad / Loss (अशुभ/काल)', 'is_good': False, 'badge': 'ashubh'},
    'Rog':   {'hi': 'रोग', 'nature': 'Bad / Disease (अशुभ/रोग)', 'is_good': False, 'badge': 'ashubh'},
}

DAY_CHOGHADIYA_ORDER = [
    ['Udveg', 'Char', 'Labh', 'Amrit', 'Kaal', 'Shubh', 'Rog', 'Udveg'],
    ['Amrit', 'Kaal', 'Shubh', 'Rog', 'Udveg', 'Char', 'Labh', 'Amrit'],
    ['Rog', 'Udveg', 'Char', 'Labh', 'Amrit', 'Kaal', 'Shubh', 'Rog'],
    ['Labh', 'Amrit', 'Kaal', 'Shubh', 'Rog', 'Udveg', 'Char', 'Labh'],
    ['Shubh', 'Rog', 'Udveg', 'Char', 'Labh', 'Amrit', 'Kaal', 'Shubh'],
    ['Char', 'Labh', 'Amrit', 'Kaal', 'Shubh', 'Rog', 'Udveg', 'Char'],
    ['Kaal', 'Shubh', 'Rog', 'Udveg', 'Char', 'Labh', 'Amrit', 'Kaal'],
]

NIGHT_CHOGHADIYA_ORDER = [
    ['Shubh', 'Amrit', 'Char', 'Rog', 'Kaal', 'Labh', 'Udveg', 'Shubh'],
    ['Char', 'Rog', 'Kaal', 'Labh', 'Udveg', 'Shubh', 'Amrit', 'Char'],
    ['Kaal', 'Labh', 'Udveg', 'Shubh', 'Amrit', 'Char', 'Rog', 'Kaal'],
    ['Udveg', 'Shubh', 'Amrit', 'Char', 'Rog', 'Kaal', 'Labh', 'Udveg'],
    ['Amrit', 'Char', 'Rog', 'Kaal', 'Labh', 'Udveg', 'Shubh', 'Amrit'],
    ['Rog', 'Kaal', 'Labh', 'Udveg', 'Shubh', 'Amrit', 'Char', 'Rog'],
    ['Labh', 'Udveg', 'Shubh', 'Amrit', 'Char', 'Rog', 'Kaal', 'Labh'],
]

def compute_choghadiya(sunrise_utc: datetime, sunset_utc: datetime,
                      day_of_week: int, tz: pytz.BaseTzInfo) -> dict:
    if sunrise_utc is None or sunset_utc is None:
        return {"day": [], "night": []}

    day_secs = (sunset_utc - sunrise_utc).total_seconds()
    day_slot = day_secs / 8.0
    night_secs = 86400.0 - day_secs
    night_slot = night_secs / 8.0

    day_list = []
    for i, name in enumerate(DAY_CHOGHADIYA_ORDER[day_of_week]):
        s = sunrise_utc + timedelta(seconds=i * day_slot)
        e = s + timedelta(seconds=day_slot)
        meta = CHOGHADIYA_TYPES[name]
        day_list.append({
            'name_en': name,
            'name_hi': meta['hi'],
            'nature': meta['nature'],
            'is_good': meta['is_good'],
            'badge': meta['badge'],
            'start': s.astimezone(tz).strftime('%H:%M'),
            'end': e.astimezone(tz).strftime('%H:%M'),
        })

    night_list = []
    for i, name in enumerate(NIGHT_CHOGHADIYA_ORDER[day_of_week]):
        s = sunset_utc + timedelta(seconds=i * night_slot)
        e = s + timedelta(seconds=night_slot)
        meta = CHOGHADIYA_TYPES[name]
        night_list.append({
            'name_en': name,
            'name_hi': meta['hi'],
            'nature': meta['nature'],
            'is_good': meta['is_good'],
            'badge': meta['badge'],
            'start': s.astimezone(tz).strftime('%H:%M'),
            'end': e.astimezone(tz).strftime('%H:%M'),
        })

    return {'day': day_list, 'night': night_list}


# ---------------------------------------------------------------------------
# 10. COMPREHENSIVE FESTIVAL & VRAT ENGINE (100+ Festivals)
# ---------------------------------------------------------------------------

EKADASHI_MAPPING = {
    (0, True): ('Kamada Ekadashi', 'कामदा एकादशी'),
    (0, False): ('Papmochani Ekadashi', 'पापमोचिनी एकादशी'),
    (1, True): ('Mohini Ekadashi', 'मोहिनी एकादशी'),
    (1, False): ('Varuthini Ekadashi', 'वरूथिनी एकादशी'),
    (2, True): ('Nirjala Ekadashi', 'निर्जला एकादशी (भीमसेनी)'),
    (2, False): ('Apara Ekadashi', 'अपरा एकादशी'),
    (3, True): ('Devshayani Ekadashi', 'देवशयनी एकादशी (आषाढ़ी)'),
    (3, False): ('Yogini Ekadashi', 'योगिनी एकादशी'),
    (4, True): ('Shravana Putrada Ekadashi', 'श्रावण पुत्रदा एकादशी (पवित्रा)'),
    (4, False): ('Kamika Ekadashi', 'कामिका एकादशी'),
    (5, True): ('Parivartini Ekadashi', 'परिवर्तिनी एकादशी (पद्मा)'),
    (5, False): ('Aja Ekadashi', 'अजा एकादशी'),
    (6, True): ('Papankusha Ekadashi', 'पापांकुशा एकादशी'),
    (6, False): ('Indira Ekadashi', 'इन्दिरा एकादशी'),
    (7, True): ('Devutthana Ekadashi', 'देवउठनी एकादशी (प्रबोधिनी)'),
    (7, False): ('Rama Ekadashi', 'रमा एकादशी'),
    (8, True): ('Mokshada Ekadashi', 'मोक्षदा एकादशी (गीता जयन्ती)'),
    (8, False): ('Utpanna Ekadashi', 'उत्पन्ना एकादशी'),
    (9, True): ('Pausha Putrada Ekadashi', 'पौष पुत्रदा एकादशी'),
    (9, False): ('Saphala Ekadashi', 'सफला एकादशी'),
    (10, True): ('Jaya Ekadashi', 'जया एकादशी'),
    (10, False): ('Shattila Ekadashi', 'षट्तिला एकादशी'),
    (11, True): ('Amalaki Ekadashi', 'आमलकी एकादशी'),
    (11, False): ('Vijaya Ekadashi', 'विजया एकादशी'),
}

PRADOSH_VARA_MAPPING = [
    ('Ravi Pradosh Vrat', 'रवि प्रदोष व्रत (दीर्घायु व आरोग्य)'),
    ('Soma Pradosh Vrat', 'सोम प्रदोष व्रत (मनोकामना पूर्ति)'),
    ('Bhauma Pradosh Vrat', 'भौम प्रदोष व्रत (ऋणमुक्ति)'),
    ('Budha Pradosh Vrat', 'बुध प्रदोष व्रत (ज्ञान व विद्या)'),
    ('Guru Pradosh Vrat', 'गुरु प्रदोष व्रत (शत्रु विजय व सुख)'),
    ('Shukra Pradosh Vrat', 'शुक्र प्रदोष व्रत (सौभाग्य व समृद्धि)'),
    ('Shani Pradosh Vrat', 'शनि प्रदोष व्रत (शनि कृपा व संतान सुख)'),
]

def get_all_festivals(amanta_idx: int, purnimanta_idx: int, tithi_idx: int,
                      nak_idx: int, vara_idx: int, local_date: date_obj) -> list:
    fests = []
    paksha_is_shukla = (tithi_idx < 15)
    # Pan-Indian standard: In North India (Purnimanta), the Krishna Paksha belongs
    # to the new month name; in South/West (Amanta) to the previous month.
    # We check m_idx to ensure ALL festivals (Diwali, Karwa Chauth, Shivaratri, etc.) trigger correctly!
    m_idx = amanta_idx if paksha_is_shukla else purnimanta_idx

    # 1. Ekadashi Vrat
    if tithi_idx in (10, 25):
        key = (amanta_idx, paksha_is_shukla)
        en_name, hi_name = EKADASHI_MAPPING.get(key, ('Ekadashi Vrat', 'एकादशी व्रत'))
        fests.append({'en': en_name, 'hi': hi_name, 'category': 'Vrat', 'icon': '🌿'})

    # 2. Pradosh Vrat
    if tithi_idx in (12, 27):
        p_en, p_hi = PRADOSH_VARA_MAPPING[vara_idx]
        fests.append({'en': p_en, 'hi': p_hi, 'category': 'Vrat', 'icon': '🕉️'})

    # 3. Monthly Specific Festivals
    # Chaitra (0)
    if m_idx == 0 or amanta_idx == 0:
        if tithi_idx == 0:
            fests.append({'en': 'Chaitra Navratri / Gudi Padwa / Ugadi', 'hi': 'चैत्र नवरात्रि प्रारम्भ / गुड़ी पड़वा / उगादी / नव संवत्सर', 'category': 'Major', 'icon': '🚩'})
        elif tithi_idx == 2:
            fests.append({'en': 'Gangaur / Gauri Tritiya', 'hi': 'गणगौर पूजा / गौरी तृतीया', 'category': 'Festival', 'icon': '🌸'})
        elif tithi_idx == 7:
            fests.append({'en': 'Durga Maha Ashtami', 'hi': 'दुर्गा महाअष्टमी', 'category': 'Festival', 'icon': '⚔️'})
        elif tithi_idx == 8:
            fests.append({'en': 'Rama Navami', 'hi': 'श्री राम नवमी', 'category': 'Major', 'icon': '🏹'})
        elif tithi_idx == 12:
            fests.append({'en': 'Mahavir Swami Jayanti', 'hi': 'महावीर स्वामी जयन्ती', 'category': 'Jayanti', 'icon': '🪷'})
        elif tithi_idx == 14:
            fests.append({'en': 'Hanuman Jayanti / Chaitra Purnima', 'hi': 'हनुमान जयन्ती / चैत्र पूर्णिमा', 'category': 'Major', 'icon': '🚩'})
        elif tithi_idx == 15:
            fests.append({'en': 'Holi / Dhulandi / Rangotsav', 'hi': 'होली / धुलण्डी / रंगोत्सव', 'category': 'Major', 'icon': '🎨'})
        elif tithi_idx == 21:
            fests.append({'en': 'Sheetala Saptami', 'hi': 'शीतला सप्तमी', 'category': 'Vrat', 'icon': '💧'})
        elif tithi_idx == 22:
            fests.append({'en': 'Sheetala Ashtami / Basoda', 'hi': 'शीतला अष्टमी (बासोड़ा)', 'category': 'Vrat', 'icon': '💧'})

    # Vaishakha (1)
    if m_idx == 1 or amanta_idx == 1:
        if tithi_idx == 2:
            fests.append({'en': 'Akshaya Tritiya / Parashurama Jayanti', 'hi': 'अक्षय तृतीया / परशुराम जयन्ती', 'category': 'Major', 'icon': '✨'})
        elif tithi_idx == 6:
            fests.append({'en': 'Ganga Saptami', 'hi': 'गंगा सप्तमी', 'category': 'Festival', 'icon': '🌊'})
        elif tithi_idx == 8:
            fests.append({'en': 'Sita Navami', 'hi': 'सीता नवमी', 'category': 'Festival', 'icon': '🌸'})
        elif tithi_idx == 13:
            fests.append({'en': 'Narasimha Jayanti', 'hi': 'नृसिंह जयन्ती', 'category': 'Jayanti', 'icon': '🦁'})
        elif tithi_idx == 14:
            fests.append({'en': 'Buddha Purnima / Kurma Jayanti', 'hi': 'बुद्ध पूर्णिमा / कूर्म जयन्ती', 'category': 'Major', 'icon': '🪷'})

    # Jyeshtha (2)
    if m_idx == 2 or amanta_idx == 2:
        if tithi_idx == 9:
            fests.append({'en': 'Ganga Dussehra', 'hi': 'गंगा दशहरा', 'category': 'Major', 'icon': '🌊'})
        elif tithi_idx == 14:
            fests.append({'en': 'Vat Purnima Vrat', 'hi': 'वट पूर्णिमा व्रत', 'category': 'Vrat', 'icon': '🌳'})
        elif tithi_idx == 29:
            fests.append({'en': 'Vat Savitri Vrat / Shani Jayanti', 'hi': 'वट सावित्री व्रत / शनि जयन्ती', 'category': 'Major', 'icon': '🪐'})

    # Ashadha (3)
    if m_idx == 3 or amanta_idx == 3:
        if tithi_idx == 1:
            fests.append({'en': 'Jagannath Ratha Yatra', 'hi': 'जगन्नाथ रथ यात्रा', 'category': 'Major', 'icon': '🛕'})
        elif tithi_idx == 10:
            fests.append({'en': 'Devshayani Ekadashi / Chaturmas Begins', 'hi': 'देवशयनी एकादशी / चातुर्मास प्रारम्भ', 'category': 'Major', 'icon': '🛏️'})
        elif tithi_idx == 14:
            fests.append({'en': 'Guru Purnima / Vyasa Puja', 'hi': 'गुरु पूर्णिमा / व्यास पूजा', 'category': 'Major', 'icon': '🙏'})

    # Shravana (4)
    if m_idx == 4 or amanta_idx == 4:
        if tithi_idx == 2:
            fests.append({'en': 'Hariyali Teej', 'hi': 'हरियाली तीज', 'category': 'Festival', 'icon': '🍃'})
        elif tithi_idx == 4:
            fests.append({'en': 'Nag Panchami', 'hi': 'नाग पञ्चमी', 'category': 'Festival', 'icon': '🐍'})
        elif tithi_idx == 14:
            fests.append({'en': 'Raksha Bandhan / Shravana Purnima', 'hi': 'रक्षा बन्धन / श्रावणी उपाकर्म', 'category': 'Major', 'icon': '🧵'})
        elif tithi_idx == 29:
            fests.append({'en': 'Hariyali Amavasya', 'hi': 'हरियाली अमावस्या', 'category': 'Festival', 'icon': '🌿'})

    # Bhadrapada (5)
    if m_idx == 5 or amanta_idx == 5:
        if tithi_idx == 17:
            fests.append({'en': 'Kajari Teej', 'hi': 'कजरी तीज', 'category': 'Festival', 'icon': '🌺'})
        elif tithi_idx == 22:
            fests.append({'en': 'Krishna Janmashtami', 'hi': 'श्री कृष्ण जन्माष्टमी', 'category': 'Major', 'icon': '🦚'})
        elif tithi_idx == 2:
            fests.append({'en': 'Hartalika Teej', 'hi': 'हरतालिका तीज व्रत', 'category': 'Festival', 'icon': '🌸'})
        elif tithi_idx == 3:
            fests.append({'en': 'Ganesha Chaturthi / Vinayaka Chavithi', 'hi': 'गणेश चतुर्थी / गणेशोत्सव प्रारम्भ', 'category': 'Major', 'icon': '🐘'})
        elif tithi_idx == 4:
            fests.append({'en': 'Rishi Panchami', 'hi': 'ऋषि पञ्चमी', 'category': 'Festival', 'icon': '🌿'})
        elif tithi_idx == 7:
            fests.append({'en': 'Radha Ashtami', 'hi': 'श्री राधाष्टमी', 'category': 'Festival', 'icon': '🪷'})
        elif tithi_idx == 13:
            fests.append({'en': 'Anant Chaturdashi / Ganesh Visarjan', 'hi': 'अनन्त चतुर्दशी / गणेश विसर्जन', 'category': 'Major', 'icon': '🌊'})
        elif tithi_idx == 14:
            fests.append({'en': 'Bhadrapada Purnima / Pitru Paksha Begins', 'hi': 'भाद्रपद पूर्णिमा / श्राद्ध पक्ष प्रारम्भ', 'category': 'Festival', 'icon': '🌾'})

    # Ashwina (6)
    if m_idx == 6 or amanta_idx == 6:
        if tithi_idx == 29:
            fests.append({'en': 'Sarva Pitru Amavasya / Mahalaya', 'hi': 'सर्वपितृ अमावस्या / महालया समाप्त', 'category': 'Major', 'icon': '🌾'})
        elif tithi_idx == 0:
            fests.append({'en': 'Sharad Navratri Begins / Ghatasthapana', 'hi': 'शारदीय नवरात्रि प्रारम्भ / घटस्थापना', 'category': 'Major', 'icon': '🚩'})
        elif tithi_idx == 7:
            fests.append({'en': 'Durga Maha Ashtami Puja', 'hi': 'दुर्गा महाअष्टमी पूजा', 'category': 'Major', 'icon': '⚔️'})
        elif tithi_idx == 8:
            fests.append({'en': 'Maha Navami / Ayudha Puja', 'hi': 'महानवमी / आयुध पूजा', 'category': 'Major', 'icon': '🗡️'})
        elif tithi_idx == 9:
            fests.append({'en': 'Vijaya Dashami / Dussehra', 'hi': 'विजयादशमी / दशहरा', 'category': 'Major', 'icon': '🏹'})
        elif tithi_idx == 14:
            fests.append({'en': 'Sharad Purnima / Kojagiri Puja', 'hi': 'शरद पूर्णिमा / कोजागरी लक्ष्मी पूजा', 'category': 'Major', 'icon': '🌕'})

    # Kartika (7)
    if m_idx == 7 or amanta_idx == 7:
        if tithi_idx == 18:
            fests.append({'en': 'Karwa Chauth / Karak Chaturthi', 'hi': 'करवा चौथ / करक चतुर्थी व्रत', 'category': 'Major', 'icon': '🌙'})
        elif tithi_idx == 22:
            fests.append({'en': 'Ahoi Ashtami', 'hi': 'अहोई अष्टमी व्रत', 'category': 'Festival', 'icon': '✨'})
        elif tithi_idx == 26:
            fests.append({'en': 'Govatsa Dwadashi / Bachh Baras', 'hi': 'गोवत्स द्वादशी', 'category': 'Festival', 'icon': '🐄'})
        elif tithi_idx == 27:
            fests.append({'en': 'Dhanteras / Dhanvantari Jayanti', 'hi': 'धनतेरस / धन्वन्तरि जयन्ती / यम दीपदान', 'category': 'Major', 'icon': '🪙'})
        elif tithi_idx == 28:
            fests.append({'en': 'Narak Chaturdashi / Chhoti Diwali', 'hi': 'नरक चतुर्दशी / छोटी दीपावली / रूप चौदस', 'category': 'Major', 'icon': '🪔'})
        elif tithi_idx == 29:
            fests.append({'en': 'Diwali / Lakshmi Puja', 'hi': 'दीपावली / महालक्ष्मी पूजन', 'category': 'Major', 'icon': '🪔'})
        elif tithi_idx == 0:
            fests.append({'en': 'Govardhan Puja / Annakut', 'hi': 'गोवर्धन पूजा / अन्नकूट उत्सव', 'category': 'Major', 'icon': '🏔️'})
        elif tithi_idx == 1:
            fests.append({'en': 'Bhai Dooj / Yama Dwitiya', 'hi': 'भाई दूज / यम द्वितीया', 'category': 'Major', 'icon': '🎁'})
        elif tithi_idx == 5:
            fests.append({'en': 'Chhath Puja (Sandhya Arghya)', 'hi': 'छठ पूजा (सायं सन्ध्या अर्घ्य)', 'category': 'Major', 'icon': '☀️'})
        elif tithi_idx == 6:
            fests.append({'en': 'Chhath Puja (Usha Arghya)', 'hi': 'छठ पूजा (प्रातः उषा अर्घ्य पारण)', 'category': 'Major', 'icon': '🌅'})
        elif tithi_idx == 7:
            fests.append({'en': 'Gopashtami', 'hi': 'गोपाष्टमी', 'category': 'Festival', 'icon': '🐄'})
        elif tithi_idx == 8:
            fests.append({'en': 'Akshaya Navami / Amla Navami', 'hi': 'आँवला नवमी / अक्षय नवमी', 'category': 'Festival', 'icon': '🌳'})
        elif tithi_idx == 11:
            fests.append({'en': 'Tulsi Vivah / Dwadashi', 'hi': 'तुलसी विवाह उत्सव', 'category': 'Major', 'icon': '🌸'})
        elif tithi_idx == 14:
            fests.append({'en': 'Dev Deepawali / Kartika Purnima / Guru Nanak Jayanti', 'hi': 'देव दीपावली / कार्तिक पूर्णिमा / गुरु नानक जयन्ती', 'category': 'Major', 'icon': '🪔'})

    # Margashirsha (8)
    if m_idx == 8 or amanta_idx == 8:
        if tithi_idx == 22:
            fests.append({'en': 'Kalabhairav Jayanti', 'hi': 'कालभैरव जयन्ती', 'category': 'Jayanti', 'icon': '🔱'})
        elif tithi_idx == 10:
            fests.append({'en': 'Gita Jayanti', 'hi': 'श्रीमद्भगवद्गीता जयन्ती', 'category': 'Major', 'icon': '📖'})
        elif tithi_idx == 14:
            fests.append({'en': 'Dattatreya Jayanti', 'hi': 'दत्तात्रेय जयन्ती', 'category': 'Jayanti', 'icon': '🙏'})

    # Magha (10)
    if m_idx == 10 or amanta_idx == 10:
        if tithi_idx == 18:
            fests.append({'en': 'Sakat Chauth / Tilakuta Chauth', 'hi': 'सकट चौथ / तिलकुटा चतुर्थी व्रत', 'category': 'Major', 'icon': '🐘'})
        elif tithi_idx == 29:
            fests.append({'en': 'Mauni Amavasya', 'hi': 'मौनी अमावस्या / कुम्भ स्नान', 'category': 'Major', 'icon': '🌊'})
        elif tithi_idx == 4:
            fests.append({'en': 'Vasant Panchami / Saraswati Puja', 'hi': 'बसंत पंचमी / माँ सरस्वती पूजन', 'category': 'Major', 'icon': '🪕'})
        elif tithi_idx == 6:
            fests.append({'en': 'Ratha Saptami / Arogya Saptami', 'hi': 'रथ सप्तमी / आरोग्य सप्तमी', 'category': 'Festival', 'icon': '☀️'})
        elif tithi_idx == 7:
            fests.append({'en': 'Bhishma Ashtami', 'hi': 'भीष्म अष्टमी', 'category': 'Festival', 'icon': '🏹'})
        elif tithi_idx == 14:
            fests.append({'en': 'Magha Purnima / Guru Ravidas Jayanti', 'hi': 'माघ पूर्णिमा / संत रविदास जयन्ती', 'category': 'Major', 'icon': '🌕'})

    # Phalguna (11)
    if m_idx == 11 or amanta_idx == 11:
        if tithi_idx == 28:
            fests.append({'en': 'Maha Shivaratri', 'hi': 'महाशिवरात्रि व्रत व पूजा', 'category': 'Major', 'icon': '🔱'})
        elif tithi_idx == 14:
            fests.append({'en': 'Holika Dahan / Chhoti Holi', 'hi': 'होलिका दहन / छोटी होली', 'category': 'Major', 'icon': '🔥'})

    # Solar Sankranti
    if local_date.month == 1 and local_date.day in (14, 15):
        fests.append({'en': 'Makar Sankranti / Pongal / Lohri', 'hi': 'मकर संक्रांति / पोंगल / लोहड़ी', 'category': 'Major', 'icon': '🪁'})

    # General recurring tithi vrats
    if tithi_idx == 14:
        fests.append({'en': 'Satyanarayan Puja / Purnima Vrat', 'hi': 'श्री सत्यनारायण पूजा / पूर्णिमा व्रत', 'category': 'Vrat', 'icon': '🌕'})
    elif tithi_idx == 29:
        fests.append({'en': 'Amavasya Pitru Tarpan', 'hi': 'दर्श अमावस्या / पितृ तर्पण', 'category': 'Vrat', 'icon': '🌑'})
    elif tithi_idx == 18:
        fests.append({'en': 'Sankashti Chaturthi Vrat', 'hi': 'संकष्टी चतुर्थी व्रत', 'category': 'Vrat', 'icon': '🐘'})
    elif tithi_idx == 3:
        fests.append({'en': 'Vinayaka Chaturthi Vrat', 'hi': 'विनायक चतुर्थी व्रत', 'category': 'Vrat', 'icon': '🐘'})
    elif tithi_idx == 28 and amanta_idx != 11:
        fests.append({'en': 'Masik Shivaratri Vrat', 'hi': 'मासिक शिवरात्रि व्रत', 'category': 'Vrat', 'icon': '🔱'})
    elif tithi_idx == 7 and amanta_idx not in (0, 6):
        fests.append({'en': 'Masik Durgashtami', 'hi': 'मासिक दुर्गाष्टमी', 'category': 'Vrat', 'icon': '⚔️'})
    elif tithi_idx == 22 and amanta_idx not in (5, 7, 8):
        fests.append({'en': 'Kalashtami Vrat', 'hi': 'कालाष्टमी व्रत', 'category': 'Vrat', 'icon': '⚔️'})

    return fests


# ---------------------------------------------------------------------------
# 11. DISHA SHOOL & TRAVEL BEARING CALCULATOR
# ---------------------------------------------------------------------------

def calculate_bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_lambda = math.radians(lon2 - lon1)
    y = math.sin(delta_lambda) * math.cos(phi2)
    x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(delta_lambda)
    bearing = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    return bearing


def get_compass_direction(bearing: float) -> tuple:
    dirs = [
        ('North', 'उत्तर', 337.5, 22.5),
        ('North-East', 'उत्तर-पूर्व (ईशान)', 22.5, 67.5),
        ('East', 'पूर्व', 67.5, 112.5),
        ('South-East', 'दक्षिण-पूर्व (आग्नेय)', 112.5, 157.5),
        ('South', 'दक्षिण', 157.5, 202.5),
        ('South-West', 'दक्षिण-पश्चिम (नैऋत्य)', 202.5, 247.5),
        ('West', 'पश्चिम', 247.5, 292.5),
        ('North-West', 'उत्तर-पश्चिम (वायव्य)', 292.5, 337.5)
    ]
    for en, hi, low, high in dirs:
        if low > high:
            if bearing >= low or bearing < high:
                return en, hi
        else:
            if low <= bearing < high:
                return en, hi
    return 'North', 'उत्तर'


def calculate_haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0  # Earth radius in km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return R * c


# ---------------------------------------------------------------------------
# 12. MASTER DAILY PANCHANG GENERATOR
# ---------------------------------------------------------------------------

def compute_full_panchang(date_str: str, lat: float, lon: float, tz_name: str, lite: bool = False) -> dict:
    tz = pytz.timezone(tz_name)
    local_date = datetime.strptime(date_str, "%Y-%m-%d").date()

    # Weekday: 0=Sun (Ravivara) ... 6=Sat (Shanivara)
    vara_idx = (local_date.weekday() + 1) % 7

    # Topocentric sunrise / sunset / moonrise / moonset
    rise_set = get_rise_set(local_date, lat, lon, tz)
    sunrise_utc  = rise_set.get("sunrise")
    sunset_utc   = rise_set.get("sunset")
    moonrise_utc = rise_set.get("moonrise")
    moonset_utc  = rise_set.get("moonset")

    local_midnight = tz.localize(datetime(local_date.year, local_date.month, local_date.day, 0, 0, 0))
    ref_utc = sunrise_utc if sunrise_utc else local_midnight.astimezone(pytz.utc)

    obs = make_observer(ref_utc, lat, lon)
    sun_sid, moon_sid, ayanamsha, jd = get_sidereal_positions(obs)

    # Pancha Angas at sunrise
    tithi_idx, tithi_frac = compute_tithi(moon_sid, sun_sid)
    nak_idx, pada, nak_frac = compute_nakshatra(moon_sid)
    yoga_idx, yoga_frac = compute_yoga(sun_sid, moon_sid)
    kar_idx, kar_frac = compute_karana(moon_sid, sun_sid)

    paksha = get_paksha(tithi_idx)

    # Accurate ending times
    tithi_end      = find_ending_time(obs, 'tithi', TITHI_SIZE, tz, local_date)
    nak_end        = find_ending_time(obs, 'nakshatra', NAK_SIZE, tz, local_date) if not lite else "—"
    yoga_end       = find_ending_time(obs, 'yoga', YOGA_SIZE, tz, local_date) if not lite else "—"
    karana_end     = find_ending_time(obs, 'karana', 6.0, tz, local_date) if not lite else "—"
    moon_rashi_end = find_ending_time(obs, 'moon_rashi', 30.0, tz, local_date) if not lite else "—" 

    # Rashis
    sun_rashi_idx = get_rashi(sun_sid)
    moon_rashi_idx = get_rashi(moon_sid)

    # Masa, Ritu, Ayana, Samvat
    diff = (moon_sid - sun_sid) % 360.0
    amanta_idx, purnimanta_idx = get_hindu_masa(sun_sid, diff)
    ritu_idx = get_ritu(sun_sid)
    ayana_idx = get_ayana(sun_sid)
    vs = get_vikram_samvat(local_date.year, local_date.month)
    ss = get_shaka_samvat(local_date.year, local_date.month)

    # All Vedic Muhurats
    muhurats = {}
    choghadiya = []
    if not lite:
        if sunrise_utc and sunset_utc:
            muhurats = compute_all_muhuratas(sunrise_utc, sunset_utc, vara_idx, tz, kar_idx, moon_sid)
        # Choghadiya (Day & Night)
        choghadiya = compute_choghadiya(sunrise_utc, sunset_utc, vara_idx, tz)

    # Disha Shool
    disha_info = DISHA_SHOOL_DATA.get(vara_idx, {})
    chandra_nivas = CHANDRA_NIVAS_MAP.get(moon_rashi_idx, ("East", "पूर्व"))

    def fmt(dt_utc):
        if dt_utc is None:
            return "—"
        return dt_utc.astimezone(tz).strftime("%H:%M")

    # Compute multi-tithi analysis, timeline, kshaya/vriddhi detection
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
        tithi_comp = compute_comprehensive_tithi(local_date, sunrise_utc, lat, lon, tz, tithi_idx, tithi_frac, tithi_end)

    # Determine all active tithis on this date (Udaya tithi + subsequent tithi)
    tithis_today = [tithi_idx]
    if tithi_comp.get("next_tithi"):
        tithis_today.append(tithi_comp["next_tithi"]["index"])
    elif tithi_end not in ("—", "Full Day") and "Next Day" not in tithi_end:
        tithis_today.append((tithi_idx + 1) % 30)

    # Complete festivals & vrats list with Kshaya/Vriddhi handling
    all_festivals = []
    seen_fests = set()
    for t in tithis_today:
        f_list = get_all_festivals(amanta_idx, purnimanta_idx, t, nak_idx, vara_idx, local_date)
        for f in f_list:
            if f["hi"] not in seen_fests:
                seen_fests.add(f["hi"])
                all_festivals.append(f)

    # 93 Pure Rules Master Table evaluation (Dharmashastra canonical logic)
    rec_partial = {
        "masa": {
            "index": amanta_idx,
            "amanta_hi": MASA_NAMES[amanta_idx][1],
            "purnimanta_hi": MASA_NAMES[purnimanta_idx][1],
        },
        "tithi": tithi_comp,
    }
    if not lite:
        master_fests = pure_rules_master.evaluate_pure_rules_for_date(local_date, lat, lon, tz, rec_partial)
    else:
        master_fests = []

    # Merge master_fests with all_festivals, giving master_fests precedence
    final_festivals = list(master_fests)
    seen_f_names = set(f["hi"] for f in master_fests)
    for f in all_festivals:
        if f["hi"] not in seen_f_names and not any(f["hi"] in mf["hi"] or mf["hi"] in f["hi"] for mf in master_fests):
            seen_f_names.add(f["hi"])
            final_festivals.append(f)

    # Ekadashi Parana detection (if Dwadashi is present today at sunrise, or earlier today, yesterday was Ekadashi fast)
    is_parana_day = False
    parana_for_hi = ""
    parana_window_str = ""
    if tithi_idx in (11, 26):
        is_parana_day = True
        prev_ek_shukla = (tithi_idx == 11)
        prev_ek_en, prev_ek_hi = EKADASHI_MAPPING.get((amanta_idx, prev_ek_shukla), ("Ekadashi", "एकादशी"))
        parana_for_hi = f"{prev_ek_hi} पारण"
        sr_str = fmt(sunrise_utc)
        parana_w = f"प्रातः {sr_str} से 09:15 बजे तक"
        if tithi_end not in ("—", "Full Day") and "Next Day" not in tithi_end:
            parana_w = f"प्रातः {sr_str} से {tithi_end} तक"
        parana_window_str = parana_w
        if "एकादशी व्रत पारण" not in seen_fests:
            seen_fests.add("एकादशी व्रत पारण")
            all_festivals.append({'en': f"{prev_ek_en} Parana", 'hi': f"{prev_ek_hi} पारण", 'category': 'Parana', 'icon': '🌾'})

    # Build structured Vrat Guide
    vrat_info = {
        "is_fast_day": False,
        "fast_name_hi": "",
        "fast_name_en": "",
        "category": "",
        "rules_hi": "",
        "rules_en": "",
        "puja_time": "",
        "is_parana_day": is_parana_day,
        "parana_for_hi": parana_for_hi,
        "parana_window": parana_window_str,
        "chandra_arghya": "",
        "tithi_clarification_hi": tithi_comp.get("explanation_hi", ""),
        "tithi_clarification_en": tithi_comp.get("explanation_en", ""),
        "tithi_timeline": tithi_comp.get("timeline", []),
        "is_kshaya": tithi_comp.get("is_kshaya", False),
        "is_vriddhi": tithi_comp.get("is_vriddhi", False),
        "fast_timing_hi": "",
        "fast_timing_en": "",
    }

    if 10 in tithis_today or 25 in tithis_today:
        ek_t = 10 if 10 in tithis_today else 25
        ek_shukla = (ek_t < 15)
        ek_name_en, ek_name_hi = EKADASHI_MAPPING.get((amanta_idx, ek_shukla), ("Ekadashi Vrat", "एकादशी व्रत"))
        vrat_info["is_fast_day"] = True
        vrat_info["fast_name_hi"] = ek_name_hi
        vrat_info["fast_name_en"] = ek_name_en
        vrat_info["category"] = "एकादशी महाव्रत"
        vrat_info["rules_hi"] = "फलाहार अथवा निर्जला उपवास। भगवान श्री हरि विष्णु की विधिवत पूजा, तुलसी दल अर्पण, विष्णु सहस्रनाम पाठ। अन्न, दाल व चावल का पूर्ण त्याग।"
        vrat_info["rules_en"] = "Fruit diet or waterless fast. Worship Lord Vishnu with Tulsi leaves, chant Vishnu Sahasranama. Strict avoidance of grains and rice."
        vrat_info["puja_time"] = "प्रातःकाल एवं संध्याकाल"
        if tithi_comp.get("next_tithi") and tithi_comp["next_tithi"]["index"] == ek_t:
            vrat_info["fast_timing_hi"] = f"एकादशी प्रारम्भ: आज प्रातः {tithi_comp['next_tithi']['starts']} बजे | समाप्ति: कल {tithi_comp['next_tithi']['ends']} बजे"
            vrat_info["fast_timing_en"] = f"Ekadashi Starts: Today {tithi_comp['next_tithi']['starts']} | Ends: Tomorrow {tithi_comp['next_tithi']['ends']}"
        elif tithi_idx == ek_t:
            vrat_info["fast_timing_hi"] = f"एकादशी समाप्ति: आज {tithi_end} बजे"
            vrat_info["fast_timing_en"] = f"Ekadashi Ends: Today {tithi_end}"
    elif is_parana_day:
        prev_ek = tithi_comp.get("prev_tithi")
        if prev_ek and prev_ek["index"] in (10, 25):
            vrat_info["ekadashi_ended_at_hi"] = f"एकादशी समाप्ति: आज प्रातः {prev_ek['ends']} बजे"
            vrat_info["ekadashi_ended_at_en"] = f"Ekadashi Ended: Today at {prev_ek['ends']}"
        vrat_info["rules_hi"] = "द्वादशी तिथि में प्रातः सूर्योदय के बाद पारण शुभ माना जाता है। ब्राह्मण या जरूरतमंद को दान देकर सात्विक भोजन से व्रत खोलें।"
        vrat_info["rules_en"] = "Break the fast within Dwadashi after sunrise. Offer charity and consume satvik food."
    elif 12 in tithis_today or 27 in tithis_today:
        pr_en, pr_hi = PRADOSH_VARA_MAPPING[vara_idx]
        vrat_info["is_fast_day"] = True
        vrat_info["fast_name_hi"] = pr_hi
        vrat_info["fast_name_en"] = pr_en
        vrat_info["category"] = "प्रदोष व्रत"
        ss_str = fmt(sunset_utc)
        puja_w = "सायं प्रदोष काल"
        if ss_str != "—":
            try:
                sh, sm = map(int, ss_str.split(":"))
                eh = (sh + 2) + ((sm + 24) // 60)
                em = (sm + 24) % 60
                puja_w = f"सायं {ss_str} से {eh:02d}:{em:02d} तक"
            except:
                pass
        vrat_info["puja_time"] = puja_w
        vrat_info["rules_hi"] = "दिनभर उपवास, सायं प्रदोष काल में भगवान शिव व माता पार्वती का पञ्चामृत से अभिषेक, बेलपत्र व धतूरा अर्पण।"
        vrat_info["rules_en"] = "Daytime fasting. Evening Shiva-Parvati puja with Panchamrit abhishek and Bilva patra."
    elif 18 in tithis_today:
        mr_str = fmt(moonrise_utc)
        vrat_info["is_fast_day"] = True
        s_name = "सकट चौथ / तिलकुटा चौथ व्रत" if amanta_idx == 10 else ("अंगारकी संकष्टी चतुर्थी" if vara_idx == 2 else "संकष्टी चतुर्थी व्रत")
        vrat_info["fast_name_hi"] = s_name
        vrat_info["fast_name_en"] = "Sankashti Chaturthi Vrat"
        vrat_info["category"] = "गणेश व्रत"
        vrat_info["chandra_arghya"] = f"रात्रि {mr_str} बजे (चन्द्रोदय)" if mr_str != "—" else "रात्रि चन्द्र दर्शन पर"
        vrat_info["rules_hi"] = f"दिनभर निराहार या फलाहार व्रत। रात्रि में चन्द्रोदय ({mr_str}) पर चन्द्रमा को अर्घ्य देकर गणेश जी की आरती कर व्रत पूर्ण करें।"
        vrat_info["rules_en"] = f"Fast until moonrise ({mr_str}). Offer Arghya to the Moon and worship Lord Ganesha to complete the fast."
    elif 14 in tithis_today:
        vrat_info["is_fast_day"] = True
        vrat_info["fast_name_hi"] = f"{MASA_NAMES[amanta_idx][1]} पूर्णिमा (सत्यनारायण व्रत)"
        vrat_info["fast_name_en"] = f"{MASA_NAMES[amanta_idx][0]} Purnima Vrat"
        vrat_info["category"] = "पूर्णिमा व्रत"
        vrat_info["rules_hi"] = "श्री सत्यनारायण भगवान की कथा, हवन, पञ्चामृत व पंजीरी भोग, सायंकाल चन्द्र दर्शन व अर्घ्य।"
        vrat_info["rules_en"] = "Sri Satyanarayan Katha, Panchamrit offering, evening Chandra darshan and arghya."
    elif 29 in tithis_today:
        prefix = "सोमवती " if vara_idx == 1 else ("भौमवती " if vara_idx == 2 else ("शनिश्चरी " if vara_idx == 6 else ""))
        vrat_info["is_fast_day"] = True
        vrat_info["fast_name_hi"] = f"{prefix}{MASA_NAMES[amanta_idx][1]} दर्श अमावस्या (पितृ तर्पण)"
        vrat_info["fast_name_en"] = f"{prefix}{MASA_NAMES[amanta_idx][0]} Amavasya"
        vrat_info["category"] = "पितृ कार्य व स्नान-दान"
        vrat_info["rules_hi"] = "पवित्र नदी स्नान, पितरों के निमित्त तिल-जल तर्पण, ब्राह्मण भोजन एवं दीपदान।"
        vrat_info["rules_en"] = "Holy bath, Pitru Tarpan with sesame and water, charity to the needy."
    else:
        for f in all_festivals:
            if f.get("category") in ("Major", "Festival"):
                vrat_info["fast_name_hi"] = f["hi"]
                vrat_info["fast_name_en"] = f["en"]
                vrat_info["category"] = f["category"]
                break

    masa_display_en = MASA_NAMES[amanta_idx][0]
    masa_display_hi = MASA_NAMES[amanta_idx][1]
    if amanta_idx != purnimanta_idx:
        masa_display_en = f"{MASA_NAMES[amanta_idx][0]} (Amanta) / {MASA_NAMES[purnimanta_idx][0]} (Purnimanta)"
        masa_display_hi = f"{MASA_NAMES[amanta_idx][1]} (अमान्त) / {MASA_NAMES[purnimanta_idx][1]} (पूर्णिमान्त)"

    # Advanced Vedic Features: Panchak, Gandmool, Shubh Yogas & Navagraha
    if not lite:
        panchak_data = compute_panchak_bounds(ref_utc, lat, lon, tz)
        gandmool_data = compute_gandmool_bounds(ref_utc, lat, lon, tz)
        shubh_yogas_data = compute_shubh_yogas(vara_idx, nak_idx, tithi_idx)
        navagraha_data = compute_navagraha_positions(ref_utc, lat, lon, ayanamsha, jd)
    else:
        panchak_data = {}
        gandmool_data = {}
        shubh_yogas_data = []
        navagraha_data = []

    result = {
        "date": date_str,
        "location": {"lat": lat, "lon": lon, "timezone": tz_name},
        "vara": {
            "index": vara_idx,
            "en": VARA_NAMES[vara_idx][0],
            "hi": VARA_NAMES[vara_idx][1],
            "en_weekday": VARA_NAMES[vara_idx][2],
        },
        "tithi": tithi_comp,
        "nakshatra": {
            "index": nak_idx,
            "en": NAKSHATRA_NAMES[nak_idx][0],
            "hi": NAKSHATRA_NAMES[nak_idx][1],
            "pada": pada,
            "fraction": round(nak_frac, 4),
            "ends": nak_end,
        },
        "yoga": {
            "index": yoga_idx,
            "en": YOGA_NAMES[yoga_idx][0],
            "hi": YOGA_NAMES[yoga_idx][1],
            "fraction": round(yoga_frac, 4),
            "ends": yoga_end,
        },
        "karana": {
            "index": kar_idx,
            "en": KARANA_NAMES[kar_idx][0],
            "hi": KARANA_NAMES[kar_idx][1],
            "fraction": round(kar_frac, 4),
            "ends": karana_end,
        },
        "sun": {
            "rashi_index": sun_rashi_idx,
            "rashi_en": RASHI_NAMES[sun_rashi_idx][0],
            "rashi_hi": RASHI_NAMES[sun_rashi_idx][1],
            "rashi_west": RASHI_NAMES[sun_rashi_idx][2],
            "longitude": round(sun_sid, 4),
        },
        "moon": {
            "rashi_index": moon_rashi_idx,
            "rashi_en": RASHI_NAMES[moon_rashi_idx][0],
            "rashi_hi": RASHI_NAMES[moon_rashi_idx][1],
            "rashi_west": RASHI_NAMES[moon_rashi_idx][2],
            "longitude": round(moon_sid, 4),
            "transit": moon_rashi_end,
        },
        "ayanamsha": round(ayanamsha, 6),
        "jd": round(jd, 4),
        "masa": {
            "index": amanta_idx,
            "en": masa_display_en,
            "hi": masa_display_hi,
            "amanta_en": MASA_NAMES[amanta_idx][0],
            "amanta_hi": MASA_NAMES[amanta_idx][1],
            "purnimanta_en": MASA_NAMES[purnimanta_idx][0],
            "purnimanta_hi": MASA_NAMES[purnimanta_idx][1],
        },
        "ritu": {
            "index": ritu_idx,
            "en": RITU_NAMES[ritu_idx][0],
            "hi": RITU_NAMES[ritu_idx][1],
            "en2": RITU_NAMES[ritu_idx][2],
        },
        "ayana": {
            "index": ayana_idx,
            "en": AYANA_NAMES[ayana_idx][0],
            "hi": AYANA_NAMES[ayana_idx][1],
        },
        "samvat": {
            "vikram": vs,
            "shaka": ss,
        },
        "timings": {
            "sunrise": fmt(sunrise_utc),
            "sunset": fmt(sunset_utc),
            "moonrise": fmt(moonrise_utc),
            "moonset": fmt(moonset_utc),
        },
        "muhurats": muhurats,
        "choghadiya": choghadiya,
        "disha_shool": {
            "direction_en": disha_info.get("direction_en", ""),
            "direction_hi": disha_info.get("direction_hi", ""),
            "remedy_en": disha_info.get("remedy_en", ""),
            "remedy_hi": disha_info.get("remedy_hi", ""),
            "chandra_nivas_en": chandra_nivas[0],
            "chandra_nivas_hi": chandra_nivas[1],
        },
        "special_days": final_festivals,
        "pure_master_rules": master_fests,
        "vrat_info": vrat_info,
        "panchak": panchak_data,
        "gandmool": gandmool_data,
        "shubh_yogas": shubh_yogas_data,
        "navagraha": navagraha_data,
    }

    # Advanced Vedic Extensions: Lagna Table, Hora Table, Detailed Bhadra, Muhurats & Sankalpa
    result["lagna_table"] = []
    result["hora_table"] = {"day": [], "night": []}
    result["bhadra_detailed"] = {"is_bhadra": False, "present": False, "details": []}
    result["auspicious_muhurats"] = []
    result["sankalpa"] = {"sanskrit": "", "hindi": ""}

    try:
        import vedic_advanced as va
        sr_local_dt = sunrise_utc.astimezone(tz) if sunrise_utc else local_midnight
        ss_local_dt = sunset_utc.astimezone(tz) if sunset_utc else local_midnight + timedelta(hours=12)
        sr_next_dt = sr_local_dt + timedelta(days=1)
        
        lagna_table = va.compute_24_lagna_table(sr_local_dt, lat, lon, tz_name)
        hora_table = va.compute_24_hora_table(sr_local_dt, ss_local_dt, sr_next_dt, vara_idx)
        bhadra_detailed = va.compute_detailed_bhadra(result["karana"], moon_rashi_idx, sr_local_dt, ss_local_dt)
        auspicious_muhurats = va.compute_auspicious_muhurats(result, lagna_table)
        
        # Determine city name
        city_display = tz_name.split("/")[-1].replace("_", " ")
        if abs(lat - 28.6139) < 0.1:
            city_display = "नई दिल्ली (New Delhi)"
        elif abs(lat - 25.3176) < 0.1:
            city_display = "काशी / वाराणसी (Varanasi)"
        elif abs(lat - 23.1765) < 0.1:
            city_display = "उज्जैन (Mahakal Ujjain)"
            
        sankalpa_data = va.generate_vedic_sankalpa(result, city_name=city_display)
        
        result["lagna_table"] = lagna_table
        result["hora_table"] = hora_table
        result["bhadra_detailed"] = bhadra_detailed
        result["auspicious_muhurats"] = auspicious_muhurats
        result["sankalpa"] = sankalpa_data
    except Exception as e:
        print("Vedic advanced calculation error:", e)

    # Comprehensive Drik Panchang Analytical Extensions
    try:
        import drik_core_engine as dce
        target_d = datetime.strptime(date_str, "%Y-%m-%d").date()
        vs_year = result.get("samvat", {}).get("vikram_samvat", 2083)
        cabinet = dce.compute_planetary_cabinet(vs_year)
        
        t_obj = result.get("tithi") or {}
        n_obj = result.get("nakshatra") or {}
        y_obj = result.get("yoga") or {}
        k_obj = result.get("karana") or {}
        v_obj = result.get("vara") or {}
        tim_obj = result.get("timings") or {}
        
        tithi_end = t_obj.get("ends", "—")
        nak_end = n_obj.get("ends", "—")
        yoga_end = y_obj.get("ends", "—")
        karana_end = k_obj.get("ends", "—")
        
        next_tithi_name = (t_obj.get("next_tithi") or {}).get("hi", "")
        if not next_tithi_name:
            next_tithi_name = TITHI_NAMES[(tithi_idx + 1) % 30][1]
            
        next_nak_name = NAKSHATRA_NAMES[(nak_idx + 1) % 27][1]
        next_yoga_name = YOGA_NAMES[(yoga_idx + 1) % 27][1]

        chandrabalam_tarabalam = dce.compute_daily_chandrabalam_tarabalam(
            moon_rashi_idx, nak_idx, moon_transit_time_str=nak_end, nak_transit_time_str=nak_end
        )
        bhadra_end = (result.get("bhadra_detailed") or {}).get("end_time", tithi_end)
        nivas_shool = dce.compute_nivas_and_shool(
            tithi_idx, vara_idx, moon_rashi_idx, nak_idx, bhadra_end, tithi_end
        )
        anandadi_tamil = dce.compute_anandadi_and_tamil_yogas(vara_idx, nak_idx, nak_end)
        panchak_lagnas = dce.compute_panchak_rahita_lagnas(
            sr_local_dt, ss_local_dt, sr_next_dt, tithi_idx, vara_idx, nak_idx, lat, lon
        )
        historical_eras = dce.compute_historical_eras(target_d, lat, lon)
        timeline = dce.compute_visual_timeline(
            date_str,
            tim_obj.get("sunrise", "06:00 AM"),
            tim_obj.get("sunset", "06:00 PM"),
            t_obj.get("hi", ""),
            tithi_end,
            next_tithi_name,
            n_obj.get("hi", ""),
            nak_end,
            next_nak_name,
            y_obj.get("hi", ""),
            yoga_end,
            next_yoga_name,
            k_obj.get("hi", ""),
            karana_end,
            v_obj.get("hi", "")
        )
        nakshatra_padas = dce.compute_nakshatra_padas(nak_idx, nak_end)
        daily_gochar_phal = dce.compute_daily_gochar_phal(moon_rashi_idx, vara_idx, nak_idx, date_str)
        
        if not lite:
            result["drik_extensions"] = {
                "cabinet": cabinet,
                "chandrabalam_tarabalam": chandrabalam_tarabalam,
                "nivas_shool": nivas_shool,
                "anandadi_tamil": anandadi_tamil,
                "panchak_lagnas": panchak_lagnas,
                "historical_eras": historical_eras,
                "timeline": timeline,
                "nakshatra_padas": nakshatra_padas,
                "daily_gochar_phal": daily_gochar_phal
            }
        else:
            result["drik_extensions"] = {}
    except Exception as ed:
        print("Drik extensions error in compute_full_panchang:", ed)
        result["drik_extensions"] = {}

    return result


# ---------------------------------------------------------------------------
# 13. MONTHLY PANCHANG
# ---------------------------------------------------------------------------

def get_moon_phase_info(tithi_idx: int) -> dict:
    idx = tithi_idx % 30
    if idx == 14:
        return {"glyph": "🌕", "name_hi": "पूर्णिमा", "pct": 100}
    elif idx == 29:
        return {"glyph": "🌑", "name_hi": "अमावस्या", "pct": 0}
    elif 0 <= idx < 4:
        return {"glyph": "🌒", "name_hi": "शुक्ल द्वितीया/तृतीया", "pct": 18}
    elif 4 <= idx < 7:
        return {"glyph": "🌒", "name_hi": "शुक्ल पञ्चमी", "pct": 38}
    elif 7 <= idx < 11:
        return {"glyph": "🌓", "name_hi": "शुक्ल अष्टमी", "pct": 55}
    elif 11 <= idx < 14:
        return {"glyph": "🌔", "name_hi": "शुक्ल त्रयोदशी", "pct": 85}
    elif 15 <= idx < 18:
        return {"glyph": "🌖", "name_hi": "कृष्ण प्रतिपदा", "pct": 88}
    elif 18 <= idx < 22:
        return {"glyph": "🌖", "name_hi": "कृष्ण पञ्चमी", "pct": 65}
    elif 22 <= idx < 26:
        return {"glyph": "🌗", "name_hi": "कृष्ण अष्टमी", "pct": 45}
    else:
        return {"glyph": "🌘", "name_hi": "कृष्ण त्रयोदशी", "pct": 15}

def compute_monthly_panchang(year: int, month: int, lat: float, lon: float, tz_name: str) -> dict:
    days_in_month = calendar.monthrange(year, month)[1]
    days = []
    for day in range(1, days_in_month + 1):
        date_str = f"{year:04d}-{month:02d}-{day:02d}"
        try:
            rec = compute_full_panchang(date_str, lat, lon, tz_name, lite=True)
            tithi_idx = rec["tithi"]["index"]
            days.append({
                "date": date_str,
                "day": day,
                "vara_en": rec["vara"]["en"],
                "vara_hi": rec["vara"]["hi"],
                "tithi_index": tithi_idx,
                "tithi_en": rec["tithi"]["en"],
                "tithi_hi": rec["tithi"]["hi"],
                "tithi_ends": rec["tithi"]["ends"],
                "paksha_en": rec["tithi"]["paksha_en"],
                "paksha_hi": rec["tithi"]["paksha_hi"],
                "is_kshaya": rec["tithi"].get("is_kshaya", False),
                "is_vriddhi": rec["tithi"].get("is_vriddhi", False),
                "next_tithi": rec["tithi"].get("next_tithi"),
                "prev_tithi": rec["tithi"].get("prev_tithi"),
                "tithi_timeline": rec["tithi"].get("timeline", []),
                "tithi_explanation_hi": rec["tithi"].get("explanation_hi", ""),
                "nak_index": rec["nakshatra"]["index"],
                "nak_en": rec["nakshatra"]["en"],
                "nak_hi": rec["nakshatra"]["hi"],
                "nak_ends": rec["nakshatra"].get("ends", ""),
                "yoga_en": rec["yoga"]["en"],
                "yoga_hi": rec["yoga"]["hi"],
                "yoga_ends": rec["yoga"].get("ends", ""),
                "karana_en": rec["karana"]["en"],
                "karana_hi": rec["karana"]["hi"],
                "karana_ends": rec["karana"].get("ends", ""),
                "sunrise": rec["timings"]["sunrise"],
                "sunset": rec["timings"]["sunset"],
                "moonrise": rec["timings"]["moonrise"],
                "moonset": rec["timings"]["moonset"],
                "moon_rashi_hi": rec.get("moon", {}).get("rashi_hi", ""),
                "sun_rashi_hi": rec.get("sun", {}).get("rashi_hi", ""),
                "moon_phase": get_moon_phase_info(tithi_idx),
                "rahu_kaal": rec.get("muhurats", {}).get("rahu_kaal", ""),
                "abhijit": rec.get("muhurats", {}).get("abhijit", ""),
                "amrit_kaal": rec.get("muhurats", {}).get("amrit_kaal", ""),
                "special": rec["special_days"],
                "vrat_info": rec["vrat_info"],
                "disha_shool": rec["disha_shool"]["direction_hi"],
                "disha_shool_remedy": rec["disha_shool"]["remedy_hi"],
                "chandra_nivas": rec["disha_shool"]["chandra_nivas_hi"],
                "panchak": rec["panchak"],
                "gandmool": rec["gandmool"],
                "shubh_yogas": rec["shubh_yogas"],
                "samvat": rec.get("samvat", {}),
                "full_panchang": rec
            })
        except Exception as e:
            days.append({"date": date_str, "day": day, "error": str(e)})

    return {"year": year, "month": month, "days": days}


# ---------------------------------------------------------------------------
# 14. COMPREHENSIVE VRATS & FESTIVALS CALENDAR GENERATOR
# ---------------------------------------------------------------------------

def compute_vrats_calendar(year: int, lat: float, lon: float, tz_name: str) -> dict:
    ekadashis = []
    pradoshs = []
    sankashtis = []
    purnimas = []
    amavasyas = []
    major_fests = []

    for m in range(1, 13):
        days_in_m = calendar.monthrange(year, m)[1]
        for d in range(1, days_in_m + 1):
            ds = f"{year}-{m:02d}-{d:02d}"
            p = compute_full_panchang(ds, lat, lon, tz_name, lite=True)
            t_idx = p["tithi"]["index"]
            t_end = p["tithi"]["ends"]
            vara_hi = p["vara"]["hi"]
            vara_en = p["vara"]["en_weekday"]
            sunrise = p["timings"]["sunrise"]
            sunset = p["timings"]["sunset"]
            moonrise = p["timings"]["moonrise"]
            amanta_idx = p["masa"]["index"]

            # 1. Ekadashi Detection (Standard & Kshaya)
            is_ek = False
            ek_idx = None
            if t_idx in (10, 25):
                is_ek = True
                ek_idx = t_idx
            elif t_end not in ("—", "Full Day") and "Next Day" not in t_end:
                next_t = (t_idx + 1) % 30
                if next_t in (10, 25):
                    nd = d + 1
                    nm = m
                    ny = year
                    if nd > days_in_m:
                        nd = 1
                        nm = m + 1
                        if nm > 12:
                            nm = 1
                            ny = year + 1
                    np = compute_full_panchang(f"{ny}-{nm:02d}-{nd:02d}", lat, lon, tz_name, lite=True)
                    if np["tithi"]["index"] not in (10, 25):
                        is_ek = True
                        ek_idx = next_t

            if is_ek:
                paksha_shukla = (ek_idx < 15)
                name_en, name_hi = EKADASHI_MAPPING.get((amanta_idx, paksha_shukla), ("Ekadashi", "एकादशी"))
                cur_dt = date_obj(year, m, d)
                next_dt = cur_dt + timedelta(days=1)
                parana_ds = next_dt.strftime("%Y-%m-%d")
                parana_p = compute_full_panchang(parana_ds, lat, lon, tz_name, lite=True)
                parana_sr = parana_p["timings"]["sunrise"]
                dwadashi_end = parana_p["tithi"]["ends"]
                
                parana_window = f"प्रातः {parana_sr} से 09:15 बजे तक"
                if "Next Day" not in dwadashi_end and dwadashi_end not in ("—", "Full Day"):
                    parana_window = f"प्रातः {parana_sr} से {dwadashi_end} तक"

                ekadashis.append({
                    "date": ds,
                    "day_hi": vara_hi,
                    "day_en": vara_en,
                    "name_hi": name_hi,
                    "name_en": name_en,
                    "paksha": p["tithi"]["paksha_hi"],
                    "month": MASA_NAMES[amanta_idx][1],
                    "parana_date": parana_ds,
                    "parana_window": parana_window,
                })

            # 2. Pradosh Detection (Trayodashi: 12 and 27)
            if t_idx in (12, 27):
                p_en, p_hi = PRADOSH_VARA_MAPPING[p["vara"]["index"]]
                puja_window = "सायं प्रदोष काल"
                if sunset != "—":
                    try:
                        sh, sm = map(int, sunset.split(":"))
                        eh = (sh + 2) + ((sm + 24) // 60)
                        em = (sm + 24) % 60
                        puja_window = f"सायं {sunset} से {eh:02d}:{em:02d} तक"
                    except:
                        pass
                pradoshs.append({
                    "date": ds,
                    "day_hi": vara_hi,
                    "day_en": vara_en,
                    "name_hi": p_hi,
                    "name_en": p_en,
                    "paksha": p["tithi"]["paksha_hi"],
                    "puja_window": puja_window,
                })

            # 3. Sankashti Chaturthi (Krishna Chaturthi: 18)
            if t_idx == 18:
                s_name_hi = "संकष्टी चतुर्थी व्रत"
                s_name_en = "Sankashti Chaturthi"
                if p["vara"]["index"] == 2:
                    s_name_hi = "अंगारकी संकष्टी चतुर्थी (अति शुभ)"
                    s_name_en = "Angarki Sankashti Chaturthi"
                if amanta_idx == 10:
                    s_name_hi = "सकट चौथ / तिलकुटा चौथ व्रत"
                    s_name_en = "Sakat Chauth / Tilakuta Chauth"
                sankashtis.append({
                    "date": ds,
                    "day_hi": vara_hi,
                    "day_en": vara_en,
                    "name_hi": s_name_hi,
                    "name_en": s_name_en,
                    "month": MASA_NAMES[amanta_idx][1],
                    "moonrise": moonrise,
                    "arghya_timing": f"रात्रि {moonrise} (चन्द्रोदय समय)" if moonrise != "—" else "रात्रि चन्द्र दर्शन पर",
                })

            # 4. Purnima & Amavasya
            if t_idx == 14:
                purnimas.append({
                    "date": ds,
                    "day_hi": vara_hi,
                    "day_en": vara_en,
                    "name_hi": f"{MASA_NAMES[amanta_idx][1]} पूर्णिमा (सत्यनारायण व्रत)",
                    "name_en": f"{MASA_NAMES[amanta_idx][0]} Purnima",
                    "moonrise": moonrise,
                })
            elif t_idx == 29:
                prefix = ""
                if p["vara"]["index"] == 1:
                    prefix = "सोमवती "
                elif p["vara"]["index"] == 2:
                    prefix = "भौमवती "
                elif p["vara"]["index"] == 6:
                    prefix = "शनिश्चरी "
                amavasyas.append({
                    "date": ds,
                    "day_hi": vara_hi,
                    "day_en": vara_en,
                    "name_hi": f"{prefix}{MASA_NAMES[amanta_idx][1]} अमावस्या (पितृ तर्पण)",
                    "name_en": f"{MASA_NAMES[amanta_idx][0]} Amavasya",
                })

            # 5. Major Festivals
            for f in p["special_days"]:
                if f.get("category") in ("Major", "Festival", "Jayanti") and "एकादशी" not in f["hi"] and "प्रदोष" not in f["hi"]:
                    major_fests.append({
                        "date": ds,
                        "day_hi": vara_hi,
                        "day_en": vara_en,
                        "name_hi": f["hi"],
                        "name_en": f["en"],
                        "icon": f.get("icon", "🌸"),
                        "category": f.get("category", "Festival"),
                    })

    return {
        "ekadashis": ekadashis,
        "pradoshs": pradoshs,
        "sankashtis": sankashtis,
        "purnimas": purnimas,
        "amavasyas": amavasyas,
        "major_festivals": major_fests,
    }


# ---------------------------------------------------------------------------
# 15. YEARLY PANCHANG
# ---------------------------------------------------------------------------

def compute_yearly_panchang(year: int, lat: float, lon: float, tz_name: str) -> dict:
    all_days = []
    for month in range(1, 13):
        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month + 1):
            date_str = f"{year:04d}-{month:02d}-{day:02d}"
            try:
                rec = compute_full_panchang(date_str, lat, lon, tz_name, lite=True)
                all_days.append({
                    "date": date_str,
                    "vara_en": rec["vara"]["en"],
                    "vara_hi": rec["vara"]["hi"],
                    "tithi_index": rec["tithi"]["index"],
                    "tithi_en": rec["tithi"]["en"],
                    "tithi_hi": rec["tithi"]["hi"],
                    "tithi_ends": rec["tithi"]["ends"],
                    "paksha_en": rec["tithi"]["paksha_en"],
                    "paksha_hi": rec["tithi"]["paksha_hi"],
                    "nak_en": rec["nakshatra"]["en"],
                    "nak_hi": rec["nakshatra"]["hi"],
                    "yoga_en": rec["yoga"]["en"],
                    "yoga_hi": rec["yoga"]["hi"],
                    "karana_en": rec["karana"]["en"],
                    "karana_hi": rec["karana"]["hi"],
                    "sunrise": rec["timings"]["sunrise"],
                    "sunset": rec["timings"]["sunset"],
                    "special": rec["special_days"],
                    "disha_shool": rec["disha_shool"]["direction_hi"],
                })
            except Exception as e:
                all_days.append({"date": date_str, "error": str(e)})

    return {"year": year, "days": all_days}


# ---------------------------------------------------------------------------
# 15. FLASK ROUTES
# ---------------------------------------------------------------------------

@app.route("/favicon.ico")
def favicon():
    return send_from_directory("static", "icon-192.png", mimetype="image/png")


@app.route("/manifest.json")
def manifest():
    return send_from_directory("static", "manifest.json", mimetype="application/manifest+json")


@app.route("/sw.js")
def service_worker():
    return send_from_directory("static", "sw.js", mimetype="application/javascript")


@app.route("/static/<path:filename>")
def static_files(filename):
    return send_from_directory("static", filename)


@app.route("/")
def index():
    resp = send_from_directory("templates", "index.html")
    resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp


@app.route("/api/panchang", methods=["POST"])
def api_panchang():
    try:
        data = request.get_json(force=True)
        date_str = data["date"]
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("panchang", date_str, lat, lon, tz_name)
        if ckey in _PANCHANG_CACHE:
            return jsonify({"success": True, "data": _PANCHANG_CACHE[ckey]})
        result = compute_full_panchang(date_str, lat, lon, tz_name)
        if len(_PANCHANG_CACHE) < _MAX_CACHE_SIZE:
            _PANCHANG_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/monthly", methods=["POST"])
def api_monthly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        month = int(data["month"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("monthly", year, month, lat, lon, tz_name)
        if ckey in _MONTHLY_CACHE:
            return jsonify({"success": True, "data": _MONTHLY_CACHE[ckey]})
        result = compute_monthly_panchang(year, month, lat, lon, tz_name)
        if len(_MONTHLY_CACHE) < _MAX_CACHE_SIZE:
            _MONTHLY_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/yearly", methods=["POST"])
def api_yearly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("yearly", year, lat, lon, tz_name)
        if ckey in _YEARLY_CACHE:
            return jsonify({"success": True, "data": _YEARLY_CACHE[ckey]})
        result = compute_yearly_panchang(year, lat, lon, tz_name)
        if len(_YEARLY_CACHE) < _MAX_CACHE_SIZE:
            _YEARLY_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/travel-route", methods=["POST"])
def api_travel_route():
    """
    Computes distance, bearing, travel compass direction, and compares
    against today's 10 Vedic Disha Shool, Yogini Chakra, and Chandra Nivas.
    """
    try:
        data = request.get_json(force=True)
        from_lat = float(data["from_lat"])
        from_lon = float(data["from_lon"])
        to_lat = float(data["to_lat"])
        to_lon = float(data["to_lon"])
        date_str = data.get("date", datetime.now().strftime("%Y-%m-%d"))
        tz_name = data.get("timezone", "Asia/Kolkata")

        p = compute_full_panchang(date_str, from_lat, from_lon, tz_name)
        vara_idx = p["vara"]["index"]
        tithi_idx = p["tithi"]["index"]
        moon_rashi_idx = p["moon"]["rashi_index"]
        nakshatra_idx = p["nakshatra"]["index"]

        route_res = disha_engine.evaluate_full_travel_route(
            from_lat, from_lon, to_lat, to_lon,
            vara_idx, tithi_idx, moon_rashi_idx, nakshatra_idx
        )
        route_res["rahu_kaal"] = p["muhurats"].get("inauspicious", {}).get("rahu", {})
        route_res["today_vara_hi"] = p["vara"]["hi"]
        route_res["today_vara_en"] = p["vara"]["en_weekday"]
        route_res["chandra_nivas_en"] = p["disha_shool"]["chandra_nivas_en"]
        route_res["chandra_nivas_hi"] = p["disha_shool"]["chandra_nivas_hi"]

        return jsonify({"success": True, "data": route_res})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/vrats-calendar", methods=["POST"])
def api_vrats_calendar():
    try:
        data = request.get_json(force=True)
        year = int(data.get("year", datetime.now().year))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("vrats", year, lat, lon, tz_name)
        if ckey in _VRATS_CACHE:
            return jsonify({"success": True, "data": _VRATS_CACHE[ckey]})
        result = compute_vrats_calendar(year, lat, lon, tz_name)
        if len(_VRATS_CACHE) < _MAX_CACHE_SIZE:
            _VRATS_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400



@app.route("/api/pure-rules-master", methods=["GET"])
def api_pure_rules_master():
    try:
        return jsonify({
            "total": len(pure_rules_master.PURE_MASTER_RULES),
            "rules": pure_rules_master.PURE_MASTER_RULES
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/vedic-clock", methods=["GET", "POST"])
def api_vedic_clock():
    """
    Returns live Vedic Clock (60 Ghati, 30 Ghati, Equal Ghati),
    Prahara, 30 Vedic Muhurtas, and Vedic date information.
    """
    try:
        if request.method == "POST":
            data = request.get_json(force=True) if request.data else {}
        else:
            data = request.args

        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        custom_iso = data.get("datetime")
        current_dt = None
        if custom_iso:
            current_dt = datetime.fromisoformat(custom_iso)

        clock_data = vedic_time_engine.compute_vedic_clock(lat, lon, tz_name, current_dt)

        # Attach panchang header info (Masa, Paksha, Tithi, Samvat, Vara)
        date_str = clock_data["gregorian"]["date_str"]
        p = compute_full_panchang(date_str, lat, lon, tz_name)
        tithi_hi = p["tithi"].get("hi", "")
        tithi_en = p["tithi"].get("en", "")
        paksha_hi = p["tithi"].get("paksha_hi", "")
        paksha_en = p["tithi"].get("paksha_en", "")
        masa_purnimanta_hi = p["masa"].get("purnimanta_hi", p["masa"].get("hi", ""))
        masa_purnimanta_en = p["masa"].get("purnimanta_en", p["masa"].get("en", ""))

        clock_data["panchang_summary"] = {
            "masa_hi": p["masa"]["hi"],
            "masa_en": p["masa"]["en"],
            "tithi_hi": tithi_hi,
            "tithi_en": tithi_en,
            "paksha_hi": paksha_hi,
            "paksha_en": paksha_en,
            "samvat_vikram": p["samvat"]["vikram"],
            "samvat_shaka": p["samvat"]["shaka"],
            "vara_hi": p["vara"]["hi"],
            "vara_en": p["vara"]["en"],
            "header_line_hi": f"{masa_purnimanta_hi}, {paksha_hi} {tithi_hi}, {p['samvat']['vikram']} विक्रम संवत्, {p['vara']['hi']}",
            "header_line_en": f"{masa_purnimanta_en}, {paksha_en} {tithi_en}, {p['samvat']['vikram']} Vikrama Samvata, {p['vara']['en']}"
        }

        return jsonify({"success": True, "data": clock_data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/calculate-ishtakala", methods=["POST"])
def api_calculate_ishtakala():
    """
    Calculates Ishtakala for birth time or event.
    """
    try:
        data = request.get_json(force=True)
        date_str = data.get("date", datetime.now().strftime("%Y-%m-%d"))
        time_str = data.get("time", "12:00:00")
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")

        res = vedic_time_engine.calculate_birth_ishtakala(date_str, time_str, lat, lon, tz_name)
        return jsonify({"success": True, "data": res})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/reverse-ishtakala", methods=["POST"])
def api_reverse_ishtakala():
    """
    Converts Ghati-Pal-Vipal back to Gregorian standard clock time.
    """
    try:
        data = request.get_json(force=True)
        date_str = data.get("date", datetime.now().strftime("%Y-%m-%d"))
        ghati = int(data.get("ghati", 0))
        pal = int(data.get("pal", 0))
        vipal = int(data.get("vipal", 0))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        is_scaled = bool(data.get("is_scaled", False))

        res = vedic_time_engine.reverse_convert_ishtakala(date_str, ghati, pal, vipal, lat, lon, tz_name, is_scaled)
        return jsonify({"success": True, "data": res})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/eclipses", methods=["GET", "POST"])
def api_eclipses():
    try:
        import vedic_advanced as va
        if request.method == "POST":
            data = request.get_json(force=True)
        else:
            data = request.args
        year = int(data.get("year", datetime.now().year))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        eclipses = va.compute_year_eclipses(year, lat, lon, tz_name)
        return jsonify({"success": True, "year": year, "eclipses": eclipses})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/tarabala-chandrabala", methods=["POST"])
def api_tarabala_chandrabala():
    try:
        import vedic_advanced as va
        data = request.get_json(force=True)
        birth_nak_idx = int(data["birth_nak_idx"])
        birth_rashi_idx = int(data["birth_rashi_idx"])
        transit_nak_idx = int(data["transit_nak_idx"])
        transit_rashi_idx = int(data["transit_rashi_idx"])
        res = va.compute_tarabala_chandrabala(birth_nak_idx, birth_rashi_idx, transit_nak_idx, transit_rashi_idx)
        return jsonify({"success": True, "data": res})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


# ---------------------------------------------------------------------------
# 14. ADVANCED DRIK PANCHANG JYOTISH & MUHURAT API ENDPOINTS
# ---------------------------------------------------------------------------
@app.route("/api/kundali", methods=["POST"])
def api_kundali():
    """
    Computes Janma Kundali (D1 Lagna & D9 Navamsha) + Vimshottari Dasha
    """
    try:
        import kundali_engine as ke
        import dasha_engine as de
        data = request.get_json(force=True)
        date_str = data.get("date", "1995-01-01")
        time_str = data.get("time", "12:00")
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")

        kundali_data = ke.compute_kundali(date_str, time_str, lat, lon, tz_name)
        moon_planet = next((p for p in kundali_data["planets"] if p["name_en"] == "Moon"), None)
        moon_lon = moon_planet["longitude"] if moon_planet else 0.0
        dasha_data = de.compute_vimshottari_dasha(moon_lon, date_str)

        return jsonify({
            "success": True,
            "data": {
                "kundali": kundali_data,
                "dasha": dasha_data
            }
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/kundali-matching", methods=["POST"])
def api_kundali_matching():
    """
    Computes 36 Guna Ashtakoota Marriage Compatibility & Mangal Dosha
    """
    try:
        import ashtakoota as ak
        import kundali_engine as ke
        data = request.get_json(force=True)
        
        # Support either direct indices or full birth details
        if "boy_birth" in data and "girl_birth" in data:
            bb = data["boy_birth"]
            gb = data["girl_birth"]
            k_boy = ke.compute_kundali(bb["date"], bb["time"], float(bb["lat"]), float(bb["lon"]), bb.get("timezone", "Asia/Kolkata"))
            k_girl = ke.compute_kundali(gb["date"], gb["time"], float(gb["lat"]), float(gb["lon"]), gb.get("timezone", "Asia/Kolkata"))
            
            b_moon = next(p for p in k_boy["planets"] if p["name_en"] == "Moon")
            b_mars = next(p for p in k_boy["planets"] if p["name_en"] == "Mars")
            g_moon = next(p for p in k_girl["planets"] if p["name_en"] == "Moon")
            g_mars = next(p for p in k_girl["planets"] if p["name_en"] == "Mars")
            
            boy_input = {
                "nakshatra_idx": b_moon["nakshatra_hi"], # will translate to index
                "rashi_idx": b_moon["rashi_idx"],
                "pada": b_moon["pada"],
                "mars_house": b_mars["house"]
            }
            # Find nakshatra idx
            boy_input["nakshatra_idx"] = ke.NAKSHATRAS_HI.index(b_moon["nakshatra_hi"]) if b_moon["nakshatra_hi"] in ke.NAKSHATRAS_HI else 0
            girl_input = {
                "nakshatra_idx": ke.NAKSHATRAS_HI.index(g_moon["nakshatra_hi"]) if g_moon["nakshatra_hi"] in ke.NAKSHATRAS_HI else 0,
                "rashi_idx": g_moon["rashi_idx"],
                "pada": g_moon["pada"],
                "mars_house": g_mars["house"]
            }
        else:
            boy_input = data["boy"]
            girl_input = data["girl"]
            
        result = ak.match_horoscopes(boy_input, girl_input)
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/sadesati", methods=["POST"])
def api_sadesati():
    """
    Computes Shani Sade Sati and Dhaiya for given Moon Rashi
    """
    try:
        import sadesati_engine as se
        data = request.get_json(force=True)
        rashi_idx = int(data.get("rashi_idx", 0))
        res = se.compute_sadesati(rashi_idx)
        return jsonify({"success": True, "data": res})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


MASTER_FESTIVALS_INDEX = [
    {"name_hi": "मकर संक्रांति", "name_en": "Makar Sankranti", "icon": "🪁", "dates": {"2026": "2026-01-14", "2027": "2027-01-14"}, "desc_hi": "सूर्य का मकर राशि में प्रवेश, उत्तरायण पुण्यकाल"},
    {"name_hi": "वसंत पंचमी / सरस्वती पूजा", "name_en": "Vasant Panchami", "icon": "🪕", "dates": {"2026": "2026-01-23", "2027": "2027-02-11"}, "desc_hi": "माघ शुक्ल पञ्चमी, ज्ञानदायिनी माँ सरस्वती पूजन"},
    {"name_hi": "महाशिवरात्रि", "name_en": "Maha Shivratri", "icon": "🔱", "dates": {"2026": "2026-02-15", "2027": "2027-03-06"}, "desc_hi": "फाल्गुन कृष्ण चतुर्दशी, देवाधिदेव महादेव की महापर्व रात्रि"},
    {"name_hi": "होलिका दहन", "name_en": "Holika Dahan", "icon": "🔥", "dates": {"2026": "2026-03-03", "2027": "2027-03-22"}, "desc_hi": "फाल्गुन पूर्णिमा, असत्य पर सत्य की विजय"},
    {"name_hi": "होली (धुलेंडी)", "name_en": "Holi (Dhulandi)", "icon": "🎨", "dates": {"2026": "2026-03-04", "2027": "2027-03-23"}, "desc_hi": "चैत्र कृष्ण प्रतिपदा, रंगों का महात्यौहार"},
    {"name_hi": "चैत्र नवरात्रि प्रारम्भ / नव संवत्सर", "name_en": "Chaitra Navratri", "icon": "🌸", "dates": {"2026": "2026-03-19", "2027": "2027-04-07"}, "desc_hi": "चैत्र शुक्ल प्रतिपदा, हिन्दू नववर्ष संवत् प्रारम्भ व घटस्थापना"},
    {"name_hi": "श्री राम नवमी", "name_en": "Sri Rama Navami", "icon": "🏹", "dates": {"2026": "2026-03-27", "2027": "2027-04-15"}, "desc_hi": "चैत्र शुक्ल नवमी, मर्यादा पुरुषोत्तम प्रभु श्री राम का जन्मोत्सव"},
    {"name_hi": "श्री हनुमान जयंती", "name_en": "Hanuman Jayanti", "icon": "🚩", "dates": {"2026": "2026-04-02", "2027": "2027-04-20"}, "desc_hi": "चैत्र पूर्णिमा, संकटमोचन श्री हनुमान प्राकट्योत्सव"},
    {"name_hi": "अक्षय तृतीया (आखा तीज)", "name_en": "Akshaya Tritiya", "icon": "🪙", "dates": {"2026": "2026-04-19", "2027": "2027-05-08"}, "desc_hi": "वैशाख शुक्ल तृतीया, अबूझ सिद्धि मुहूर्त व सुवर्ण क्रय"},
    {"name_hi": "वट सावित्री व्रत", "name_en": "Vat Savitri Vrat", "icon": "🌳", "dates": {"2026": "2026-05-16", "2027": "2027-06-04"}, "desc_hi": "ज्येष्ठ अमावस्या, अखण्ड सौभाग्य प्राप्ति व्रत"},
    {"name_hi": "गंगा दशहरा", "name_en": "Ganga Dussehra", "icon": "🌊", "dates": {"2026": "2026-05-25", "2027": "2027-06-13"}, "desc_hi": "ज्येष्ठ शुक्ल दशमी, माँ गंगा का भूलोक पर अवतरण"},
    {"name_hi": "निर्जला एकादशी (भीमसेनी)", "name_en": "Nirjala Ekadashi", "icon": "💧", "dates": {"2026": "2026-05-26", "2027": "2027-06-15"}, "desc_hi": "ज्येष्ठ शुक्ल एकादशी, वर्ष की सर्वोच्च फलदायी एकादशी"},
    {"name_hi": "देवशयनी एकादशी", "name_en": "Devshayani Ekadashi", "icon": "🛌", "dates": {"2026": "2026-07-25", "2027": "2027-07-14"}, "desc_hi": "आषाढ़ शुक्ल एकादशी, चातुर्मास प्रारम्भ"},
    {"name_hi": "गुरु पूर्णिमा (व्यास पूजा)", "name_en": "Guru Purnima", "icon": "🪷", "dates": {"2026": "2026-07-29", "2027": "2027-07-18"}, "desc_hi": "आषाढ़ पूर्णिमा, गुरु पूजन एवं व्यास जयंती"},
    {"name_hi": "हरियाली तीज", "name_en": "Hariyali Teej", "icon": "🌿", "dates": {"2026": "2026-08-16", "2027": "2027-08-05"}, "desc_hi": "श्रावण शुक्ल तृतीया, शिव-पार्वती पुनर्मिलन पर्व"},
    {"name_hi": "नाग पंचमी", "name_en": "Nag Panchami", "icon": "🐍", "dates": {"2026": "2026-08-18", "2027": "2027-08-07"}, "desc_hi": "श्रावण शुक्ल पञ्चमी, नाग देवता पूजन एवं कालसर्प दोष निवारण"},
    {"name_hi": "रक्षाबंधन (राखी)", "name_en": "Raksha Bandhan", "icon": "🪢", "dates": {"2026": "2026-08-28", "2027": "2027-08-16"}, "desc_hi": "श्रावण पूर्णिमा, भाई-बहन के पवित्र प्रेम का महापर्व"},
    {"name_hi": "कजरी तीज (बड़ी तीज)", "name_en": "Kajari Teej", "icon": "🌱", "dates": {"2026": "2026-08-30", "2027": "2027-08-19"}, "desc_hi": "भाद्रपद कृष्ण तृतीया, सुहागिनों का व्रत"},
    {"name_hi": "श्री कृष्ण जन्माष्टमी", "name_en": "Krishna Janmashtami", "icon": "🦚", "dates": {"2026": "2026-09-04", "2027": "2027-08-25"}, "desc_hi": "भाद्रपद कृष्ण अष्टमी, रोहिणी नक्षत्र व निशीथ काल में कान्हा प्राकट्योत्सव"},
    {"name_hi": "हरतालिका तीज", "name_en": "Hartalika Teej", "icon": "🌸", "dates": {"2026": "2026-09-14", "2027": "2027-09-03"}, "desc_hi": "भाद्रपद शुक्ल तृतीया, हस्त नक्षत्र में शिव-पार्वती पूजन"},
    {"name_hi": "गणेश चतुर्थी (विनायक चतुर्थी)", "name_en": "Ganesh Chaturthi", "icon": "🐘", "dates": {"2026": "2026-09-15", "2027": "2027-09-04"}, "desc_hi": "भाद्रपद शुक्ल चतुर्थी, विघ्नहर्ता भगवान गणेश का जन्मोत्सव"},
    {"name_hi": "अनंत चतुर्दशी (गणेश विसर्जन)", "name_en": "Anant Chaturdashi", "icon": "✨", "dates": {"2026": "2026-09-24", "2027": "2027-09-13"}, "desc_hi": "भाद्रपद शुक्ल चतुर्दशी, श्री हरि अनंत पूजन एवं गणेश विसर्जन"},
    {"name_hi": "पितृपक्ष प्रारम्भ (श्राद्ध)", "name_en": "Pitru Paksha Begins", "icon": "🙏", "dates": {"2026": "2026-09-26", "2027": "2027-09-15"}, "desc_hi": "भाद्रपद पूर्णिमा/आश्विन कृष्ण प्रतिपदा, पितरों का तर्पण एवं श्राद्ध"},
    {"name_hi": "सर्वपितृ अमावस्या (महालया)", "name_en": "Sarva Pitru Amavasya", "icon": "🌑", "dates": {"2026": "2026-10-10", "2027": "2027-09-29"}, "desc_hi": "आश्विन कृष्ण अमावस्या, समस्त पितरों का विसर्जन"},
    {"name_hi": "शारदीय नवरात्रि प्रारम्भ (घटस्थापना)", "name_en": "Sharad Navratri Begins", "icon": "🌺", "dates": {"2026": "2026-10-11", "2027": "2027-09-30"}, "desc_hi": "आश्विन शुक्ल प्रतिपदा, माँ दुर्गा की नौ दिवसीय उपासना प्रारम्भ"},
    {"name_hi": "महा अष्टमी (दुर्गा अष्टमी)", "name_en": "Durga Ashtami", "icon": "⚔️", "dates": {"2026": "2026-10-18", "2027": "2027-10-07"}, "desc_hi": "आश्विन शुक्ल अष्टमी, संधि पूजा एवं कन्या पूजन"},
    {"name_hi": "विजयादशमी / दशहरा", "name_en": "Vijaya Dashami / Dussehra", "icon": "🏹", "dates": {"2026": "2026-10-20", "2027": "2027-10-09"}, "desc_hi": "आश्विन शुक्ल दशमी, रावण दहन व शस्त्र पूजन"},
    {"name_hi": "करवा चौथ", "name_en": "Karwa Chauth", "icon": "🌙", "dates": {"2026": "2026-10-28", "2027": "2027-10-17"}, "desc_hi": "कार्तिक कृष्ण चतुर्थी, पति की दीर्घायु हेतु चन्द्र अर्घ्य व्रत"},
    {"name_hi": "धनतेरस (धनत्रयोदशी)", "name_en": "Dhanteras", "icon": "🪔", "dates": {"2026": "2026-11-06", "2027": "2027-10-26"}, "desc_hi": "कार्तिक कृष्ण त्रयोदशी, भगवान धन्वन्तरि व कुबेर पूजन, यम दीपदान"},
    {"name_hi": "नरक चतुर्दशी (रूप चौदस / छोटी दीवाली)", "name_en": "Narak Chaturdashi", "icon": "✨", "dates": {"2026": "2026-11-07", "2027": "2027-10-27"}, "desc_hi": "कार्तिक कृष्ण चतुर्दशी, यम तर्पण एवं उबटन स्नान"},
    {"name_hi": "दीपावली (लक्ष्मी-गणेश पूजन)", "name_en": "Diwali / Deepawali", "icon": "🪔", "dates": {"2026": "2026-11-08", "2027": "2027-10-28"}, "desc_hi": "कार्तिक कृष्ण अमावस्या, प्रदोष व निशीथ काल में माँ महालक्ष्मी पूजन"},
    {"name_hi": "गोवर्धन पूजा (अन्नकूट)", "name_en": "Govardhan Puja", "icon": "⛰️", "dates": {"2026": "2026-11-09", "2027": "2027-10-29"}, "desc_hi": "कार्तिक शुक्ल प्रतिपदा, गोवर्धन पर्वत एवं गौ माता पूजन"},
    {"name_hi": "भाई दूज (यम द्वितीया)", "name_en": "Bhai Dooj", "icon": "🏵️", "dates": {"2026": "2026-11-10", "2027": "2027-10-30"}, "desc_hi": "कार्तिक शुक्ल द्वितीया, यमराज व यमुना पूजन, भाई को तिलक"},
    {"name_hi": "छठ पूजा (सूर्य षष्ठी अर्घ्य)", "name_en": "Chhath Puja", "icon": "🌅", "dates": {"2026": "2026-11-14", "2027": "2027-11-03"}, "desc_hi": "कार्तिक शुक्ल षष्ठी, भगवान सूर्य व छठी मइया को सांध्य अर्घ्य"},
    {"name_hi": "देवउठनी एकादशी (प्रबोधिनी)", "name_en": "Devutthana Ekadashi", "icon": "🔔", "dates": {"2026": "2026-11-20", "2027": "2027-11-09"}, "desc_hi": "कार्तिक शुक्ल एकादशी, श्री हरि का शयन से जागरण, विवाह प्रारम्भ"},
    {"name_hi": "तुलसी विवाह", "name_en": "Tulsi Vivah", "icon": "🌿", "dates": {"2026": "2026-11-21", "2027": "2027-11-10"}, "desc_hi": "कार्तिक शुक्ल द्वादशी, शालीग्राम जी व माता तुलसी का मंगल विवाह"},
    {"name_hi": "देव दीपावली (कार्तिक पूर्णिमा)", "name_en": "Dev Deepawali", "icon": "🪔", "dates": {"2026": "2026-11-24", "2027": "2027-11-13"}, "desc_hi": "कार्तिक पूर्णिमा, देवताओं की दीवाली व गंगा दीपदान"},
    {"name_hi": "मोक्षदा एकादशी (गीता जयंती)", "name_en": "Mokshada Ekadashi", "icon": "📖", "dates": {"2026": "2026-12-20", "2027": "2027-12-09"}, "desc_hi": "मार्गशीर्ष शुक्ल एकादशी, श्रीमद्भगवद्गीता प्राकट्योत्सव"}
]


@app.route("/api/search-festivals", methods=["GET"])
def api_search_festivals():
    """
    Real-time instant autocomplete search for major Hindu festivals
    """
    try:
        q = request.args.get("q", "").strip().lower()
        year = request.args.get("year", "2026")
        
        matches = []
        for fest in MASTER_FESTIVALS_INDEX:
            name_hi = fest["name_hi"].lower()
            name_en = fest["name_en"].lower()
            desc_hi = fest["desc_hi"].lower()
            
            if not q or (q in name_hi or q in name_en or q in desc_hi):
                date_str = fest["dates"].get(year, fest["dates"].get("2026"))
                matches.append({
                    "name_hi": fest["name_hi"],
                    "name_en": fest["name_en"],
                    "icon": fest["icon"],
                    "date": date_str,
                    "desc_hi": fest["desc_hi"]
                })
        return jsonify({"success": True, "count": len(matches), "festivals": matches})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/calendar.ics", methods=["GET"])
def api_calendar_ics():
    """
    Generates standard RFC 5545 iCalendar (.ics) file for Google / Apple Calendar sync
    """
    try:
        from datetime import datetime, timedelta
        year = request.args.get("year", "2026")
        lines = [
            "BEGIN:VCALENDAR",
            "VERSION:2.0",
            "PRODID:-//Sanatan Drik Panchang//Vedic Calendar Sync//EN",
            "CALSCALE:GREGORIAN",
            "METHOD:PUBLISH",
            f"X-WR-CALNAME:सनातन पञ्चाङ्ग व्रत एवं पर्व {year}",
            "X-WR-TIMEZONE:Asia/Kolkata"
        ]
        
        for idx, fest in enumerate(MASTER_FESTIVALS_INDEX):
            d_str = fest["dates"].get(year)
            if not d_str:
                continue
            clean_d = d_str.replace("-", "")
            try:
                cur_dt = datetime.strptime(d_str, "%Y-%m-%d")
                next_dt = cur_dt + timedelta(days=1)
                clean_next_d = next_dt.strftime("%Y%m%d")
            except Exception:
                clean_next_d = clean_d
                
            summary = f"{fest['icon']} {fest['name_hi']} ({fest['name_en']})"
            desc = f"{fest['desc_hi']} - सनातन दृक पञ्चाङ्ग"
            uid = f"fest-{clean_d}-{idx}@sanatanpanchang.com"
            
            lines.extend([
                "BEGIN:VEVENT",
                f"UID:{uid}",
                f"DTSTAMP:{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",
                f"DTSTART;VALUE=DATE:{clean_d}",
                f"DTEND;VALUE=DATE:{clean_next_d}",
                f"SUMMARY:{summary}",
                f"DESCRIPTION:{desc}",
                "STATUS:CONFIRMED",
                "TRANSP:TRANSPARENT",
                "BEGIN:VALARM",
                "ACTION:DISPLAY",
                f"DESCRIPTION:कल {fest['name_hi']} का पावन पर्व / व्रत है",
                "TRIGGER:-P1D",
                "END:VALARM",
                "END:VEVENT"
            ])
            
        lines.append("END:VCALENDAR")
        ics_data = "\r\n".join(lines)
        return Response(
            ics_data,
            mimetype="text/calendar",
            headers={
                "Content-Disposition": f"attachment; filename=sanatan-panchang-{year}.ics",
                "Cache-Control": "no-cache"
            }
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


HOLY_AND_MAJOR_CITIES = [
    {"name": "New Delhi", "name_hi": "नई दिल्ली", "lat": 28.6139, "lon": 77.2090, "tz": "Asia/Kolkata", "state": "Delhi"},
    {"name": "Ayodhya", "name_hi": "अयोध्या धाम", "lat": 26.7990, "lon": 82.2052, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Varanasi (Kashi)", "name_hi": "काशी / वाराणसी", "lat": 25.3176, "lon": 82.9739, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Ujjain (Mahakal)", "name_hi": "उज्जैन (महाकाल)", "lat": 23.1765, "lon": 75.7885, "tz": "Asia/Kolkata", "state": "Madhya Pradesh"},
    {"name": "Haridwar", "name_hi": "हरिद्वार", "lat": 29.9457, "lon": 78.1642, "tz": "Asia/Kolkata", "state": "Uttarakhand"},
    {"name": "Rishikesh", "name_hi": "ऋषिकेश", "lat": 30.0869, "lon": 78.2676, "tz": "Asia/Kolkata", "state": "Uttarakhand"},
    {"name": "Mathura", "name_hi": "मथुरा", "lat": 27.4924, "lon": 77.6737, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Vrindavan", "name_hi": "वृन्दावन", "lat": 27.5806, "lon": 77.7006, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Prayagraj (Allahabad)", "name_hi": "प्रयागराज (तीर्थराज)", "lat": 25.4358, "lon": 81.8463, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Puri (Jagannath)", "name_hi": "पुरी (जगन्नाथ धाम)", "lat": 19.8135, "lon": 85.8312, "tz": "Asia/Kolkata", "state": "Odisha"},
    {"name": "Tirupati (Balaji)", "name_hi": "तिरुपति (बालाजी)", "lat": 13.6288, "lon": 79.4192, "tz": "Asia/Kolkata", "state": "Andhra Pradesh"},
    {"name": "Dwarka", "name_hi": "द्वारका धाम", "lat": 22.2442, "lon": 68.9685, "tz": "Asia/Kolkata", "state": "Gujarat"},
    {"name": "Somnath", "name_hi": "सोमनाथ ज्योतिर्लिंग", "lat": 20.8880, "lon": 70.4010, "tz": "Asia/Kolkata", "state": "Gujarat"},
    {"name": "Badrinath", "name_hi": "बद्रीनाथ धाम", "lat": 30.7433, "lon": 79.4938, "tz": "Asia/Kolkata", "state": "Uttarakhand"},
    {"name": "Kedarnath", "name_hi": "केदारनाथ ज्योतिर्लिंग", "lat": 30.7352, "lon": 79.0669, "tz": "Asia/Kolkata", "state": "Uttarakhand"},
    {"name": "Rameswaram", "name_hi": "रामेश्वरम धाम", "lat": 9.2876, "lon": 79.3129, "tz": "Asia/Kolkata", "state": "Tamil Nadu"},
    {"name": "Shirdi", "name_hi": "शिरडी धाम", "lat": 19.7667, "lon": 74.4766, "tz": "Asia/Kolkata", "state": "Maharashtra"},
    {"name": "Nashik (Trimbakeshwar)", "name_hi": "नासिक (त्र्यंबकेश्वर)", "lat": 19.9975, "lon": 73.7898, "tz": "Asia/Kolkata", "state": "Maharashtra"},
    {"name": "Chitrakoot", "name_hi": "चित्रकूट धाम", "lat": 25.1833, "lon": 80.8667, "tz": "Asia/Kolkata", "state": "Madhya Pradesh"},
    {"name": "Kurukshetra", "name_hi": "कुरुक्षेत्र", "lat": 29.9695, "lon": 76.8783, "tz": "Asia/Kolkata", "state": "Haryana"},
    {"name": "Gaya", "name_hi": "गया जी (पितृ तीर्थ)", "lat": 24.7914, "lon": 85.0002, "tz": "Asia/Kolkata", "state": "Bihar"},
    {"name": "Pushkar", "name_hi": "पुष्कर (ब्रह्मा मंदिर)", "lat": 26.4899, "lon": 74.5511, "tz": "Asia/Kolkata", "state": "Rajasthan"},
    {"name": "Madurai", "name_hi": "मदुरै (मीनाक्षी अम्मन)", "lat": 9.9252, "lon": 78.1198, "tz": "Asia/Kolkata", "state": "Tamil Nadu"},
    {"name": "Kanchipuram", "name_hi": "कांचीपुरम", "lat": 12.8342, "lon": 79.7036, "tz": "Asia/Kolkata", "state": "Tamil Nadu"},
    {"name": "Amritsar (Golden Temple)", "name_hi": "अमृतसर", "lat": 31.6340, "lon": 74.8723, "tz": "Asia/Kolkata", "state": "Punjab"},
    {"name": "Mumbai", "name_hi": "मुंबई", "lat": 19.0760, "lon": 72.8777, "tz": "Asia/Kolkata", "state": "Maharashtra"},
    {"name": "Kolkata", "name_hi": "कोलकाता", "lat": 22.5726, "lon": 88.3639, "tz": "Asia/Kolkata", "state": "West Bengal"},
    {"name": "Chennai", "name_hi": "चेन्नई", "lat": 13.0827, "lon": 80.2707, "tz": "Asia/Kolkata", "state": "Tamil Nadu"},
    {"name": "Bengaluru", "name_hi": "बेंगलुरु", "lat": 12.9716, "lon": 77.5946, "tz": "Asia/Kolkata", "state": "Karnataka"},
    {"name": "Hyderabad", "name_hi": "हैदराबाद", "lat": 17.3850, "lon": 78.4867, "tz": "Asia/Kolkata", "state": "Telangana"},
    {"name": "Ahmedabad", "name_hi": "अहमदाबाद", "lat": 23.0225, "lon": 72.5714, "tz": "Asia/Kolkata", "state": "Gujarat"},
    {"name": "Pune", "name_hi": "पुणे", "lat": 18.5204, "lon": 73.8567, "tz": "Asia/Kolkata", "state": "Maharashtra"},
    {"name": "Jaipur", "name_hi": "जयपुर", "lat": 26.9124, "lon": 75.7873, "tz": "Asia/Kolkata", "state": "Rajasthan"},
    {"name": "Lucknow", "name_hi": "लखनऊ", "lat": 26.8467, "lon": 80.9462, "tz": "Asia/Kolkata", "state": "Uttar Pradesh"},
    {"name": "Patna", "name_hi": "पटना", "lat": 25.5941, "lon": 85.1376, "tz": "Asia/Kolkata", "state": "Bihar"},
    {"name": "Bhopal", "name_hi": "भोपाल", "lat": 23.2599, "lon": 77.4126, "tz": "Asia/Kolkata", "state": "Madhya Pradesh"},
    {"name": "Indore", "name_hi": "इंदौर", "lat": 22.7196, "lon": 75.8577, "tz": "Asia/Kolkata", "state": "Madhya Pradesh"},
    {"name": "Nagpur", "name_hi": "नागपुर", "lat": 21.1458, "lon": 79.0882, "tz": "Asia/Kolkata", "state": "Maharashtra"}
]


@app.route("/api/geocode", methods=["GET"])
def api_geocode():
    """
    Searches any Indian city, village, town, or sacred pilgrimage place.
    Combines preloaded sacred cities list with live OpenStreetMap Nominatim geocoding.
    """
    try:
        q = request.args.get("q", "").strip()
        if not q:
            return jsonify({"success": True, "results": HOLY_AND_MAJOR_CITIES[:15]})
            
        q_lower = q.lower()
        matched = []
        for c in HOLY_AND_MAJOR_CITIES:
            if q_lower in c["name"].lower() or q_lower in c.get("name_hi", "").lower() or q_lower in c.get("state", "").lower():
                matched.append({
                    "name": f"{c.get('name_hi', c['name'])} ({c['name']})",
                    "lat": c["lat"],
                    "lon": c["lon"],
                    "tz": c["tz"],
                    "state": c.get("state", "")
                })
                
        if len(matched) < 5:
            try:
                import urllib.parse
                import urllib.request
                enc_q = urllib.parse.quote(q)
                osm_url = f"https://nominatim.openstreetmap.org/search?q={enc_q}&format=json&countrycodes=in&limit=8"
                req = urllib.request.Request(osm_url, headers={"User-Agent": "SanatanPanchangApp/1.0"})
                with urllib.request.urlopen(req, timeout=4) as resp:
                    osm_data = json.loads(resp.read().decode("utf-8"))
                    for item in osm_data:
                        disp = item.get("display_name", "")
                        lat_val = float(item.get("lat", 0))
                        lon_val = float(item.get("lon", 0))
                        if not any(abs(m["lat"] - lat_val) < 0.05 and abs(m["lon"] - lon_val) < 0.05 for m in matched):
                            matched.append({
                                "name": disp,
                                "lat": lat_val,
                                "lon": lon_val,
                                "tz": "Asia/Kolkata",
                                "state": "India"
                            })
            except Exception as e_osm:
                print("Nominatim lookup error:", e_osm)
                
        return jsonify({"success": True, "count": len(matched), "results": matched[:12]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/muhurat-finder", methods=["POST"])
def api_muhurat_finder():
    """
    Finds auspicious Muhurats for Vivah, Griha Pravesh, Vehicle & Property
    """
    try:
        import muhurat_finder as mf
        data = request.get_json(force=True)
        category = data.get("category", "vivah")
        year = int(data.get("year", datetime.now().year))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        
        muhurats = mf.find_muhurats(category, year, lat, lon, tz_name)
        return jsonify({"success": True, "category": category, "year": year, "muhurats": muhurats})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400



# Background Cache Pre-warming
import threading
def _prewarm_cache():
    try:
        import time
        time.sleep(1) # wait for server to start
        today_str = datetime.now().strftime("%Y-%m-%d")
        curr_year = datetime.now().year
        curr_month = datetime.now().month
        print("[CACHE-WARMUP] Starting background pre-warming for instant response...")
        # Pre-warm Delhi (default city)
        compute_full_panchang(today_str, 28.6139, 77.2090, "Asia/Kolkata")
        compute_monthly_panchang(curr_year, curr_month, 28.6139, 77.2090, "Asia/Kolkata")
        compute_vrats_calendar(curr_year, 28.6139, 77.2090, "Asia/Kolkata")
        print("[CACHE-WARMUP] Background pre-warming complete! Server is primed for instant response.")
    except Exception as e:
        print("[CACHE-WARMUP] Error pre-warming cache:", e)

threading.Thread(target=_prewarm_cache, daemon=True).start()


@app.route("/api/cabinet-impact", methods=["POST"])
def api_cabinet_impact():
    try:
        data = request.get_json(force=True)
        rashi_idx = data.get("rashi_idx")
        dob = data.get("dob")
        tob = data.get("tob")
        samvat = int(data.get("samvat", 2083))
        
        calculated_from = "rashi"
        lagna_info = None
        
        if dob and tob:
            import kundali_engine
            lat = float(data.get("lat", 28.6139))
            lon = float(data.get("lon", 77.2090))
            tz_name = data.get("timezone", "Asia/Kolkata")
            # Strip seconds if present (HH:MM)
            t_clean = tob.strip()
            if len(t_clean) > 5:
                t_clean = t_clean[:5]
            k_res = kundali_engine.compute_kundali(dob.strip(), t_clean, lat, lon, tz_name)
            lagna_info = k_res.get("lagna")
            for p in k_res.get("planets", []):
                if "Moon" in p.get("name_en", "") or "चन्द्र" in p.get("name_hi", ""):
                    rashi_idx = p.get("rashi_idx", 0)
                    calculated_from = "dob"
                    break

        if rashi_idx is None:
            rashi_idx = 0
            
        import drik_core_engine as dce
        impact = dce.calculate_cabinet_personal_impact(int(rashi_idx), samvat)
        impact["calculated_from"] = calculated_from
        impact["lagna_info"] = lagna_info
        
        return jsonify({"success": True, "data": impact})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
