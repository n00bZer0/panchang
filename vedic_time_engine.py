"""
vedic_time_engine.py - Complete Vedic Time (वैदिक समय) & Ishtakala (इष्टकाल) Engine.

Classical Sources:
- Surya Siddhanta (सूर्य सिद्धान्त - मानविधान)
- Taittiriya Brahmana (तैत्तिरीय ब्राह्मण - मुहूर्त प्रकरण)
- Brihat Samhita (बृहत्संहिता)
- Muhurta Chintamani (मुहूर्त चिन्तामणि)

Features:
1. Live 60-Ghati Ahoratra Clock (अहोरात्र 60 घटी घड़ी)
2. Live 30-Ghati Day/Night Clock (दिन-रात्रि 30 घटी घड़ी)
3. Standard / Equal Ghati Ishtakala Clock (समान घटी इष्टकाल)
4. Dinamana (दिनमान) & Ratrimana (रात्रिमान) calculations
5. 8 Praharas (अष्ट प्रहर / याम) of Day & Night
6. 30 Classical Vedic Muhurtas (त्रिंशन्मुहूर्त) with Deities & Auspiciousness
7. Birth & Event Ishtakala Calculator (जन्मेष्टकाल साधन)
8. Reverse Ishtakala Converter (इष्टकाल से आधुनिक मानक समय)
9. Vedic Time Hierarchy Reference (त्रुटि से कल्प तक)
"""

import math
from datetime import datetime, date as date_obj, timedelta
from typing import Dict, List, Any, Tuple, Optional
import ephem
import pytz

# ---------------------------------------------------------------------------
# 1. 30 DAILY VEDIC MUHURTAS (त्रिंशन्मुहूर्त)
# ---------------------------------------------------------------------------
DAY_MUHURTAS = [
    {"index": 1, "name_hi": "रुद्र", "name_en": "Rudra", "deity": "भगवान शिव (रुद्र)", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 2, "name_hi": "आहि", "name_en": "Ahi", "deity": "सर्प / भुजंग", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 3, "name_hi": "मित्र", "name_en": "Mitra", "deity": "मित्र देव (सूर्य)", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 4, "name_hi": "पितृ", "name_en": "Pitri", "deity": "अर्यमा / पितृगण", "nature": "inauspicious", "nature_hi": "अशुभ (पितृ कार्य हेतु)"},
    {"index": 5, "name_hi": "वसु", "name_en": "Vasu", "deity": "अष्ट वसु", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 6, "name_hi": "वाराह", "name_en": "Varaha", "deity": "भगवान वराह", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 7, "name_hi": "विश्वेदेवा", "name_en": "Vishvedeva", "deity": "विश्वेदेवगण", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 8, "name_hi": "विधि", "name_en": "Vidhi", "deity": "विधाता / ब्रह्मा", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 9, "name_hi": "सतमुखि", "name_en": "Satamukhi", "deity": "सरस्वती / वाणी", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 10, "name_hi": "पुरुहूत", "name_en": "Puruhuta", "deity": "इन्द्र देव", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 11, "name_hi": "वाहिनी", "name_en": "Vahini", "deity": "अग्नि देव", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 12, "name_hi": "नक्तंचरा", "name_en": "Naktanchara", "deity": "राक्षस / नैऋत", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 13, "name_hi": "वरुण", "name_en": "Varuna", "deity": "वरुण देव (जल)", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 14, "name_hi": "अर्यमा", "name_en": "Aryama", "deity": "अर्यमा (सूर्य)", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 15, "name_hi": "भग", "name_en": "Bhaga", "deity": "भग देव", "nature": "inauspicious", "nature_hi": "अशुभ (संध्या पूर्व)"},
]

NIGHT_MUHURTAS = [
    {"index": 16, "name_hi": "गिरिश", "name_en": "Girisha", "deity": "शिव / भूतनाथ", "nature": "inauspicious", "nature_hi": "अशुभ (प्रदोषारम्भ)"},
    {"index": 17, "name_hi": "अजैकपाद", "name_en": "Ajaikapada", "deity": "अजैकपाद रुद्र", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 18, "name_hi": "अहिर्बुध्न्य", "name_en": "Ahirbudhnya", "deity": "शेषनाग / अहिर्बुध्न्य", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 19, "name_hi": "पूषा", "name_en": "Pusha", "deity": "पूषा देव", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 20, "name_hi": "अश्विनी", "name_en": "Ashvini", "deity": "अश्विनीकुमार (आरोग्य)", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 21, "name_hi": "यम", "name_en": "Yama", "deity": "यमराज", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 22, "name_hi": "अग्नि", "name_en": "Agni", "deity": "वैश्वानर अग्नि", "nature": "inauspicious", "nature_hi": "अशुभ"},
    {"index": 23, "name_hi": "विधाता", "name_en": "Vidhata", "deity": "विधाता / कुबेर", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 24, "name_hi": "कण्ड", "name_en": "Kanda", "deity": "चन्द्रमा (सोम)", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 25, "name_hi": "अदिति", "name_en": "Aditi", "deity": "देवमाता अदिति", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 26, "name_hi": "जीव / अमृत", "name_en": "Jiva / Amrita", "deity": "बृहस्पति (गुरु)", "nature": "auspicious", "nature_hi": "अति शुभ (अमृत)"},
    {"index": 27, "name_hi": "विष्णु", "name_en": "Vishnu", "deity": "भगवान नारायण", "nature": "auspicious", "nature_hi": "परम शुभ"},
    {"index": 28, "name_hi": "द्युमद्गद्युति", "name_en": "Dyumadgyuti", "deity": "उषा / प्रभा", "nature": "auspicious", "nature_hi": "शुभ"},
    {"index": 29, "name_hi": "ब्रह्मा (ब्रह्ममुहूर्त)", "name_en": "Brahma", "deity": "परब्रह्म परमात्मा", "nature": "auspicious", "nature_hi": "सर्वश्रेष्ठ (ब्रह्ममुहूर्त)"},
    {"index": 30, "name_hi": "समुद्र", "name_en": "Samudra", "deity": "समुद्र / जलनिधि", "nature": "auspicious", "nature_hi": "शुभ (सूर्योदय पूर्व)"},
]

# ---------------------------------------------------------------------------
# 2. 8 PRAHARAS OF DAY AND NIGHT (अष्ट प्रहर / याम)
# ---------------------------------------------------------------------------
PRAHARA_NAMES = [
    # Day Praharas
    {"index": 1, "is_day": True, "name_hi": "प्रथम प्रहर (पूर्वान्ह)", "name_en": "1st Prahara (Purvahna)", "ghati_range": "0 – 7.5 घटी", "desc_hi": "प्रातः काल, देव पूजन व अध्ययन हेतु श्रेष्ठ"},
    {"index": 2, "is_day": True, "name_hi": "द्वितीय प्रहर (मध्याह्न)", "name_en": "2nd Prahara (Madhyahna)", "ghati_range": "7.5 – 15 घटी", "desc_hi": "सूर्य का पूर्ण तेज, भोजन व दैनिक कर्म"},
    {"index": 3, "is_day": True, "name_hi": "तृतीय प्रहर (अपरान्ह)", "name_en": "3rd Prahara (Aparahna)", "ghati_range": "15 – 22.5 घटी", "desc_hi": "अपराह्न काल, पितृ तर्पण व विश्राम"},
    {"index": 4, "is_day": True, "name_hi": "चतुर्थ प्रहर (सायान्ह)", "name_en": "4th Prahara (Sayanha)", "ghati_range": "22.5 – 30 घटी", "desc_hi": "संध्या वंदन, गोधूलि वेला"},
    # Night Praharas
    {"index": 5, "is_day": False, "name_hi": "पंचम प्रहर (प्रदोष)", "name_en": "5th Prahara (Pradosha)", "ghati_range": "30 – 37.5 घटी (0 – 7.5 रात्रि)", "desc_hi": "प्रदोष काल, शिव आराधना व दीपदान"},
    {"index": 6, "is_day": False, "name_hi": "षष्ठ प्रहर (द्विप्रहर)", "name_en": "6th Prahara (Dviprahara)", "ghati_range": "37.5 – 45 घटी (7.5 – 15 रात्रि)", "desc_hi": "मध्य रात्रि पूर्व, स्वाध्याय व शयन"},
    {"index": 7, "is_day": False, "name_hi": "सप्तम प्रहर (त्रियामा / निशीथ)", "name_en": "7th Prahara (Nishitha)", "ghati_range": "45 – 52.5 घटी (15 – 22.5 रात्रि)", "desc_hi": "निशीथ काल, तांत्रिक व गुप्त साधना"},
    {"index": 8, "is_day": False, "name_hi": "अष्टम प्रहर (उषा काल)", "name_en": "8th Prahara (Usha / Brahma)", "ghati_range": "52.5 – 60 घटी (22.5 – 30 रात्रि)", "desc_hi": "ब्रह्ममुहूर्त व उषा काल, ध्यान-योग का सर्वश्रेष्ठ समय"},
]

# ---------------------------------------------------------------------------
# 3. VEDIC TIME HIERARCHY TABLE (त्रुटि से कल्प तक)
# ---------------------------------------------------------------------------
VEDIC_TIME_UNITS = [
    {"unit_hi": "त्रुटि (Truti)", "unit_en": "Truti", "equivalent": "0.0000324 सेकंड (32.4 µs)", "definition": "कमल की पंखुड़ी में सुई चुभाने का समय"},
    {"unit_hi": "वेध (Vedha)", "unit_en": "Vedha", "equivalent": "100 त्रुटि (~3.24 मिलीसेकंड)", "definition": "100 त्रुटि = 1 वेध"},
    {"unit_hi": "लव (Lava)", "unit_en": "Lava", "equivalent": "3 वेध (~9.72 मिलीसेकंड)", "definition": "3 वेध = 1 लव"},
    {"unit_hi": "निमेष (Nimesha)", "unit_en": "Nimesha", "equivalent": "3 लव (~0.029 सेकंड)", "definition": "आँख की पलक झपकने का समय"},
    {"unit_hi": "काष्ठा (Kashtha)", "unit_en": "Kashtha", "equivalent": "15 निमेष (~0.437 सेकंड)", "definition": "15 निमेष = 1 काष्ठा"},
    {"unit_hi": "विपल (Vipal)", "unit_en": "Vipal", "equivalent": "0.4 सेकंड (400 मिलीसेकंड)", "definition": "1/60 पल = 0.4 सेकंड"},
    {"unit_hi": "प्राण (Prana)", "unit_en": "Prana", "equivalent": "10 विपल (4 सेकंड)", "definition": "स्वस्थ मनुष्य के 1 श्वास-प्रश्वास का समय"},
    {"unit_hi": "पल / विनाड़ी (Pal)", "unit_en": "Pal / Vinadi", "equivalent": "6 प्राण = 60 विपल = 24 सेकंड", "definition": "1/60 घटी = 24 सेकंड"},
    {"unit_hi": "घटी / नाड़ी / दण्ड", "unit_en": "Ghati / Nadi / Danda", "equivalent": "60 पल = 1440 सेकंड = 24 मिनट", "definition": "वैदिक काल गणना की मुख्य इकाई"},
    {"unit_hi": "मुहूर्त (Muhurta)", "unit_en": "Muhurta", "equivalent": "2 घटी = 120 पल = 48 मिनट", "definition": "1 अहोरात्र में 30 मुहूर्त होते हैं"},
    {"unit_hi": "प्रहर / याम (Prahara)", "unit_en": "Prahara / Yama", "equivalent": "7.5 घटी = 3 घंटे", "definition": "1 दिन में 4 प्रहर व 1 रात में 4 प्रहर (कुल 8)"},
    {"unit_hi": "अहोरात्र (Ahoratra)", "unit_en": "Ahoratra (Day & Night)", "equivalent": "60 घटी = 30 मुहूर्त = 8 प्रहर = 24 घंटे", "definition": "सूर्योदय से अगले सूर्योदय तक का पूर्ण सौर दिवस"},
    {"unit_hi": "पक्ष (Paksha)", "unit_en": "Paksha", "equivalent": "15 अहोरात्र (15 तिथियाँ)", "definition": "शुक्ल पक्ष व कृष्ण पक्ष"},
    {"unit_hi": "मास (Masa)", "unit_en": "Masa (Lunar Month)", "equivalent": "2 पक्ष (30 तिथियाँ, ~29.53 दिन)", "definition": "चैत्र से फाल्गुन तक 12 चांद्र मास"},
    {"unit_hi": "ऋतु (Ritu)", "unit_en": "Ritu (Season)", "equivalent": "2 मास (लगभग 60 दिन)", "definition": "वसन्त, ग्रीष्म, वर्षा, शरद्, हेमन्त, शिशिर"},
    {"unit_hi": "अयन (Ayana)", "unit_en": "Ayana", "equivalent": "3 ऋतुएँ = 6 मास", "definition": "उत्तरायण (देवताओं का दिन), दक्षिणायन (देवताओं की रात)"},
    {"unit_hi": "वर्ष (Varsha)", "unit_en": "Solar Year", "equivalent": "2 अयन = 12 मास = 365.25 दिन", "definition": "मनुष्यों का 1 वर्ष = देवताओं का 1 अहोरात्र"},
]


# ---------------------------------------------------------------------------
# 4. ASTRONOMICAL HELPER FUNCTIONS (EPHEM)
# ---------------------------------------------------------------------------
def get_astronomical_sun_times(target_date: date_obj, lat: float, lon: float, tz: pytz.BaseTzInfo) -> Dict[str, datetime]:
    """
    Computes precise local Sunrise and Sunset for target_date,
    as well as next day Sunrise and previous day Sunrise/Sunset.
    """
    obs = ephem.Observer()
    obs.lat = str(lat)
    obs.lon = str(lon)
    obs.elev = 0
    obs.pressure = 0
    obs.horizon = '-0:50'

    # Midnight UTC for target date
    mid_local = tz.localize(datetime(target_date.year, target_date.month, target_date.day, 0, 0, 0))
    mid_utc = mid_local.astimezone(pytz.utc)

    obs.date = ephem.Date(mid_utc)
    sun = ephem.Sun()

    sr_today_ephem = obs.next_rising(sun)
    obs.date = sr_today_ephem
    ss_today_ephem = obs.next_setting(sun)
    obs.date = ss_today_ephem
    sr_tomorrow_ephem = obs.next_rising(sun)

    # Previous day sunrise / sunset
    prev_mid_local = mid_local - timedelta(days=1)
    obs.date = ephem.Date(prev_mid_local.astimezone(pytz.utc))
    sr_yesterday_ephem = obs.next_rising(sun)
    obs.date = sr_yesterday_ephem
    ss_yesterday_ephem = obs.next_setting(sun)

    sr_today = ephem.Date(sr_today_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    ss_today = ephem.Date(ss_today_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    sr_tomorrow = ephem.Date(sr_tomorrow_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    sr_yesterday = ephem.Date(sr_yesterday_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    ss_yesterday = ephem.Date(ss_yesterday_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)

    return {
        "sunrise_today": sr_today,
        "sunset_today": ss_today,
        "sunrise_tomorrow": sr_tomorrow,
        "sunrise_yesterday": sr_yesterday,
        "sunset_yesterday": ss_yesterday
    }


def to_ghati_pal_vipal(decimal_ghatis: float) -> Tuple[int, int, int]:
    """Converts decimal ghatis (e.g. 39.835) into integer (ghati, pal, vipal)."""
    if decimal_ghatis < 0:
        decimal_ghatis = 0.0

    g = int(decimal_ghatis)
    rem_p = (decimal_ghatis - g) * 60.0
    p = int(rem_p)
    rem_v = (rem_p - p) * 60.0
    v = int(round(rem_v))

    if v >= 60:
        v -= 60
        p += 1
    if p >= 60:
        p -= 60
        g += 1

    return g, p, v


def format_ghati_str(g: int, p: int, v: int) -> str:
    """Formats ghati, pal, vipal into standard clock string HH:MM:SS."""
    return f"{g:02d}:{p:02d}:{v:02d}"


def format_ghati_hi(g: int, p: int, v: int) -> str:
    """Formats ghati, pal, vipal into Hindi text."""
    return f"{g} घटी {p} पल {v} विपल"


def seconds_to_hms_str(total_seconds: float) -> str:
    """Formats seconds into HH:MM:SS."""
    s = int(round(total_seconds))
    h = s // 3600
    m = (s % 3600) // 60
    sec = s % 60
    return f"{h:02d}:{m:02d}:{sec:02d}"


# ---------------------------------------------------------------------------
# 5. CORE VEDIC CLOCK STATE EVALUATOR
# ---------------------------------------------------------------------------
def compute_vedic_clock(
    lat: float = 28.6139,
    lon: float = 77.2090,
    tz_name: str = "Asia/Kolkata",
    current_dt: Optional[datetime] = None
) -> Dict[str, Any]:
    """
    Computes complete real-time Vedic Clock and Ishtakala state
    for the exact current moment or any given datetime.
    """
    tz = pytz.timezone(tz_name)
    if current_dt is None:
        current_dt = datetime.now(tz)
    elif current_dt.tzinfo is None:
        current_dt = tz.localize(current_dt)
    else:
        current_dt = current_dt.astimezone(tz)

    local_date = current_dt.date()
    sun_times = get_astronomical_sun_times(local_date, lat, lon, tz)

    sr_today = sun_times["sunrise_today"]
    ss_today = sun_times["sunset_today"]
    sr_tomorrow = sun_times["sunrise_tomorrow"]

    # Check if current time is before today's sunrise (Brahma Muhurta / late night)
    # In Vedic reckoning, the day starts strictly at Sunrise.
    if current_dt < sr_today:
        vedic_date = local_date - timedelta(days=1)
        sr_effective = sun_times["sunrise_yesterday"]
        ss_effective = sun_times["sunset_yesterday"]
        sr_next_effective = sr_today
        is_daytime = False
    else:
        vedic_date = local_date
        sr_effective = sr_today
        ss_effective = ss_today
        sr_next_effective = sr_tomorrow
        is_daytime = (current_dt <= ss_effective)

    dinamana_sec = (ss_effective - sr_effective).total_seconds()
    ratrimana_sec = (sr_next_effective - ss_effective).total_seconds()
    total_ahoratra_sec = dinamana_sec + ratrimana_sec

    # 1. 60 Ghati Clock (Sunrise = 00:00:00, Sunset = 30:00:00, Next Sunrise = 60:00:00)
    if is_daytime:
        day_elapsed_sec = (current_dt - sr_effective).total_seconds()
        day_frac = max(0.0, min(1.0, day_elapsed_sec / dinamana_sec))
        clock_60_val = day_frac * 30.0
        phase_str = "day"
        phase_hi = "दिन (अहः)"
        phase_en = "Daytime (Ahar)"
        phase_progress = round(day_frac * 100, 1)
    else:
        night_elapsed_sec = (current_dt - ss_effective).total_seconds()
        night_frac = max(0.0, min(1.0, night_elapsed_sec / ratrimana_sec))
        clock_60_val = 30.0 + (night_frac * 30.0)
        phase_str = "night"
        phase_hi = "रात्रि"
        phase_en = "Nighttime (Ratri)"
        phase_progress = round(night_frac * 100, 1)

    g60, p60, v60 = to_ghati_pal_vipal(clock_60_val)

    # 2. 30 Ghati Clock (Day = 0 to 30, Night = 0 to 30)
    if is_daytime:
        clock_30_val = day_frac * 30.0
    else:
        clock_30_val = night_frac * 30.0

    g30, p30, v30 = to_ghati_pal_vipal(clock_30_val)

    # 3. Standard / Equal Ghati Clock (1 Ghati = 24 minutes = 1440 sec from Sunrise)
    total_elapsed_since_sr = (current_dt - sr_effective).total_seconds()
    equal_ghatis_val = total_elapsed_since_sr / 1440.0
    geq, peq, veq = to_ghati_pal_vipal(equal_ghatis_val)
    prana_val = int(round(veq / 10.0))

    # Dinamana and Ratrimana formatted
    dg, dp, dv = to_ghati_pal_vipal(dinamana_sec / 1440.0)
    rg, rp, rv = to_ghati_pal_vipal(ratrimana_sec / 1440.0)

    # 4. Current Prahara (8 Praharas of 24h)
    if is_daytime:
        prahara_len_sec = dinamana_sec / 4.0
        prahara_idx = int(day_elapsed_sec / prahara_len_sec)
        prahara_idx = min(3, max(0, prahara_idx))
        prahara_start = sr_effective + timedelta(seconds=prahara_idx * prahara_len_sec)
        prahara_end = sr_effective + timedelta(seconds=(prahara_idx + 1) * prahara_len_sec)
    else:
        prahara_len_sec = ratrimana_sec / 4.0
        prahara_idx = 4 + int(night_elapsed_sec / prahara_len_sec)
        prahara_idx = min(7, max(4, prahara_idx))
        prahara_start = ss_effective + timedelta(seconds=(prahara_idx - 4) * prahara_len_sec)
        prahara_end = ss_effective + timedelta(seconds=(prahara_idx - 3) * prahara_len_sec)

    active_prahara = PRAHARA_NAMES[prahara_idx].copy()
    active_prahara["start"] = prahara_start.strftime("%H:%M:%S")
    active_prahara["end"] = prahara_end.strftime("%H:%M:%S")

    # 5. Current 30 Vedic Muhurtas
    if is_daytime:
        muhurta_len_sec = dinamana_sec / 15.0
        m_idx = int(day_elapsed_sec / muhurta_len_sec)
        m_idx = min(14, max(0, m_idx))
        active_muhurta = DAY_MUHURTAS[m_idx].copy()
        m_start = sr_effective + timedelta(seconds=m_idx * muhurta_len_sec)
        m_end = sr_effective + timedelta(seconds=(m_idx + 1) * muhurta_len_sec)
        m_rem_sec = (m_end - current_dt).total_seconds()
    else:
        muhurta_len_sec = ratrimana_sec / 15.0
        m_idx = int(night_elapsed_sec / muhurta_len_sec)
        m_idx = min(14, max(0, m_idx))
        active_muhurta = NIGHT_MUHURTAS[m_idx].copy()
        m_start = ss_effective + timedelta(seconds=m_idx * muhurta_len_sec)
        m_end = ss_effective + timedelta(seconds=(m_idx + 1) * muhurta_len_sec)
        m_rem_sec = (m_end - current_dt).total_seconds()

    active_muhurta["start"] = m_start.strftime("%H:%M:%S")
    active_muhurta["end"] = m_end.strftime("%H:%M:%S")
    active_muhurta["remaining_minutes"] = max(0, int(round(m_rem_sec / 60.0)))
    active_muhurta["duration_minutes"] = round(muhurta_len_sec / 60.0, 1)

    return {
        "success": True,
        "gregorian": {
            "timestamp_iso": current_dt.isoformat(),
            "time_str": current_dt.strftime("%H:%M:%S"),
            "hours": current_dt.strftime("%H"),
            "minutes": current_dt.strftime("%M"),
            "seconds": current_dt.strftime("%S"),
            "date_str": current_dt.strftime("%Y-%m-%d"),
            "date_display": current_dt.strftime("%A, %B %d, %Y"),
            "date_display_hi": f"{current_dt.strftime('%d-%m-%Y')}",
            "timezone": tz_name,
        },
        "astronomical": {
            "sunrise": sr_effective.strftime("%H:%M:%S"),
            "sunset": ss_effective.strftime("%H:%M:%S"),
            "next_sunrise": sr_next_effective.strftime("%H:%M:%S"),
            "sunrise_short": sr_effective.strftime("%H:%M"),
            "sunset_short": ss_effective.strftime("%H:%M"),
            "dinamana_seconds": dinamana_sec,
            "ratrimana_seconds": ratrimana_sec,
            "dinamana_hms": seconds_to_hms_str(dinamana_sec),
            "ratrimana_hms": seconds_to_hms_str(ratrimana_sec),
            "dinamana_ghati": format_ghati_str(dg, dp, dv),
            "ratrimana_ghati": format_ghati_str(rg, rp, rv),
            "dinamana_ghati_hi": format_ghati_hi(dg, dp, dv),
            "ratrimana_ghati_hi": format_ghati_hi(rg, rp, rv),
            "is_daytime": is_daytime,
            "phase": phase_str,
            "phase_hi": phase_hi,
            "phase_en": phase_en,
            "phase_progress_pct": phase_progress,
        },
        "vedic_clock_60": {
            "clock_type": "60_ghati",
            "title_hi": "60 घटी अहोरात्र घड़ी",
            "title_en": "60 Ghati Ahoratra Clock",
            "ghati": g60,
            "pal": p60,
            "vipal": v60,
            "formatted": format_ghati_str(g60, p60, v60),
            "formatted_hi": format_ghati_hi(g60, p60, v60),
            "decimal_ghati": round(clock_60_val, 4),
            "sunrise_marker": "00:00:00",
            "sunset_marker": "30:00:00",
        },
        "vedic_clock_30": {
            "clock_type": "30_ghati",
            "title_hi": "30 घटी दिन/रात्रि घड़ी",
            "title_en": "30 Ghati Day/Night Clock",
            "ghati": g30,
            "pal": p30,
            "vipal": v30,
            "formatted": format_ghati_str(g30, p30, v30),
            "formatted_hi": format_ghati_hi(g30, p30, v30),
            "decimal_ghati": round(clock_30_val, 4),
            "phase_hi": phase_hi,
        },
        "ishtakala_equal": {
            "clock_type": "equal_ghati",
            "title_hi": "समान घटी इष्टकाल (24m = 1 घटी)",
            "title_en": "Standard Ishtakala (Horoscopy)",
            "ghati": geq,
            "pal": peq,
            "vipal": veq,
            "prana": prana_val,
            "formatted": format_ghati_str(geq, peq, veq),
            "formatted_hi": format_ghati_hi(geq, peq, veq),
            "decimal_ghati": round(equal_ghatis_val, 4),
            "elapsed_seconds": total_elapsed_since_sr,
            "elapsed_hms": seconds_to_hms_str(total_elapsed_since_sr),
        },
        "active_prahara": active_prahara,
        "active_muhurta": active_muhurta,
        "units_reference": VEDIC_TIME_UNITS,
        "all_praharas": PRAHARA_NAMES,
    }


# ---------------------------------------------------------------------------
# 6. BIRTH / EVENT ISHTAKALA CALCULATOR (जन्मेष्टकाल साधन)
# ---------------------------------------------------------------------------
def calculate_birth_ishtakala(
    date_str: str,
    time_str: str,
    lat: float,
    lon: float,
    tz_name: str = "Asia/Kolkata"
) -> Dict[str, Any]:
    """
    Calculates exact Ishtakala (इष्टकाल साधन) for birth time or event.
    Formula:
        If birth is after Sunrise:
            Ishtakala (Ghati-Pal) = (Birth Time - Sunrise Time in hours) * 2.5
        If birth is before Sunrise (Ratri Sesha / Brahma Muhurta):
            Ishtakala counts from previous day's Sunrise:
            Ishtakala = (24 + Birth Time - Previous Sunrise in hours) * 2.5
    """
    tz = pytz.timezone(tz_name)
    parts = [int(p) for p in time_str.split(":")]
    h = parts[0]
    m = parts[1] if len(parts) > 1 else 0
    s = parts[2] if len(parts) > 2 else 0

    target_d = datetime.strptime(date_str, "%Y-%m-%d").date()
    target_dt = tz.localize(datetime(target_d.year, target_d.month, target_d.day, h, m, s))

    sun_times = get_astronomical_sun_times(target_d, lat, lon, tz)
    sr_today = sun_times["sunrise_today"]
    ss_today = sun_times["sunset_today"]
    sr_tomorrow = sun_times["sunrise_tomorrow"]

    is_before_sunrise = (target_dt < sr_today)
    if is_before_sunrise:
        sr_effective = sun_times["sunrise_yesterday"]
        ss_effective = sun_times["sunset_yesterday"]
        sr_next_effective = sr_today
        vedic_date = target_d - timedelta(days=1)
        birth_phase = "night"
        birth_phase_hi = "रात्रि शेष (सूर्योदय पूर्व)"
    else:
        sr_effective = sr_today
        ss_effective = ss_today
        sr_next_effective = sr_tomorrow
        vedic_date = target_d
        birth_phase = "day" if target_dt <= ss_today else "night"
        birth_phase_hi = "दिन (अहः)" if target_dt <= ss_today else "रात्रि"

    dinamana_sec = (ss_effective - sr_effective).total_seconds()
    ratrimana_sec = (sr_next_effective - ss_effective).total_seconds()

    # Elapsed from Sunrise
    elapsed_sec = (target_dt - sr_effective).total_seconds()
    elapsed_hours = elapsed_sec / 3600.0

    # 1. Standard Horoscopic Ishtakala (1h = 2.5 Ghatis)
    equal_ghatis = elapsed_hours * 2.5
    eg_g, eg_p, eg_v = to_ghati_pal_vipal(equal_ghatis)
    prana = int(round(eg_v / 10.0))

    # 2. Savana / Dinamana-scaled Ishtakala
    if target_dt <= ss_effective:
        scaled_ghatis = (elapsed_sec / dinamana_sec) * 30.0
    else:
        night_sec = (target_dt - ss_effective).total_seconds()
        scaled_ghatis = 30.0 + (night_sec / ratrimana_sec) * 30.0
    sg_g, sg_p, sg_v = to_ghati_pal_vipal(scaled_ghatis)

    # Dinamana & Ratrimana
    dg, dp, dv = to_ghati_pal_vipal(dinamana_sec / 1440.0)
    rg, rp, rv = to_ghati_pal_vipal(ratrimana_sec / 1440.0)

    # Prahara
    if target_dt <= ss_effective:
        p_len = dinamana_sec / 4.0
        p_idx = min(3, max(0, int(elapsed_sec / p_len)))
    else:
        p_len = ratrimana_sec / 4.0
        night_sec = (target_dt - ss_effective).total_seconds()
        p_idx = min(7, max(4, 4 + int(night_sec / p_len)))

    prahara_info = PRAHARA_NAMES[p_idx]

    # Astrological Janma Guidance
    guidance_hi = (
        f"यह जन्म {birth_phase_hi} में हुआ है। सूर्योदय से जन्म काल का शुद्ध अन्तर {seconds_to_hms_str(elapsed_sec)} है। "
        f"ज्योतिषीय गणना (लग्नानयन, दशा साधन) हेतु मानक इष्टकाल {eg_g} घटी {eg_p} पल {eg_v} विपल उपयोग में लिया जाता है।"
    )

    return {
        "success": True,
        "input": {
            "date": date_str,
            "time": time_str,
            "lat": lat,
            "lon": lon,
            "timezone": tz_name
        },
        "vedic_date": vedic_date.strftime("%Y-%m-%d"),
        "is_before_sunrise": is_before_sunrise,
        "birth_phase": birth_phase,
        "birth_phase_hi": birth_phase_hi,
        "sunrise": sr_effective.strftime("%H:%M:%S"),
        "sunset": ss_effective.strftime("%H:%M:%S"),
        "next_sunrise": sr_next_effective.strftime("%H:%M:%S"),
        "elapsed_hms": seconds_to_hms_str(elapsed_sec),
        "elapsed_hours": round(elapsed_hours, 4),
        "standard_ishtakala": {
            "ghati": eg_g,
            "pal": eg_p,
            "vipal": eg_v,
            "prana": prana,
            "formatted": format_ghati_str(eg_g, eg_p, eg_v),
            "formatted_hi": format_ghati_hi(eg_g, eg_p, eg_v),
            "decimal_ghati": round(equal_ghatis, 4),
        },
        "scaled_ishtakala": {
            "ghati": sg_g,
            "pal": sg_p,
            "vipal": sg_v,
            "formatted": format_ghati_str(sg_g, sg_p, sg_v),
            "formatted_hi": format_ghati_hi(sg_g, sg_p, sg_v),
            "decimal_ghati": round(scaled_ghatis, 4),
        },
        "dinamana": {
            "seconds": dinamana_sec,
            "hms": seconds_to_hms_str(dinamana_sec),
            "ghati_str": format_ghati_str(dg, dp, dv),
            "ghati_hi": format_ghati_hi(dg, dp, dv),
            "decimal": round(dinamana_sec / 1440.0, 4)
        },
        "ratrimana": {
            "seconds": ratrimana_sec,
            "hms": seconds_to_hms_str(ratrimana_sec),
            "ghati_str": format_ghati_str(rg, rp, rv),
            "ghati_hi": format_ghati_hi(rg, rp, rv),
            "decimal": round(ratrimana_sec / 1440.0, 4)
        },
        "prahara": prahara_info,
        "guidance_hi": guidance_hi
    }


# ---------------------------------------------------------------------------
# 7. REVERSE ISHTAKALA CONVERTER (इष्टकाल से आधुनिक समय)
# ---------------------------------------------------------------------------
def reverse_convert_ishtakala(
    date_str: str,
    ghati: int,
    pal: int,
    vipal: int,
    lat: float,
    lon: float,
    tz_name: str = "Asia/Kolkata",
    is_scaled: bool = False
) -> Dict[str, Any]:
    """
    Converts traditional Ishtakala (Ghati, Pal, Vipal) into exact
    standard Gregorian Clock Time (HH:MM:SS) for any given date & location.
    """
    tz = pytz.timezone(tz_name)
    target_d = datetime.strptime(date_str, "%Y-%m-%d").date()
    sun_times = get_astronomical_sun_times(target_d, lat, lon, tz)

    sr_today = sun_times["sunrise_today"]
    ss_today = sun_times["sunset_today"]
    sr_tomorrow = sun_times["sunrise_tomorrow"]

    total_ghatis = ghati + (pal / 60.0) + (vipal / 3600.0)

    if not is_scaled:
        # Standard: 1 Ghati = 24 minutes = 1440 seconds
        elapsed_seconds = total_ghatis * 1440.0
        resulting_dt = sr_today + timedelta(seconds=elapsed_seconds)
    else:
        # Scaled clock (0-30 day, 30-60 night)
        dinamana_sec = (ss_today - sr_today).total_seconds()
        ratrimana_sec = (sr_tomorrow - ss_today).total_seconds()
        if total_ghatis <= 30.0:
            frac = total_ghatis / 30.0
            elapsed_seconds = frac * dinamana_sec
            resulting_dt = sr_today + timedelta(seconds=elapsed_seconds)
        else:
            frac = (total_ghatis - 30.0) / 30.0
            elapsed_seconds = frac * ratrimana_sec
            resulting_dt = ss_today + timedelta(seconds=elapsed_seconds)

    return {
        "success": True,
        "input_ishtakala": {
            "ghati": ghati,
            "pal": pal,
            "vipal": vipal,
            "formatted": format_ghati_str(ghati, pal, vipal),
            "formatted_hi": format_ghati_hi(ghati, pal, vipal),
            "decimal_ghati": round(total_ghatis, 4),
            "is_scaled": is_scaled
        },
        "sunrise": sr_today.strftime("%H:%M:%S"),
        "sunset": ss_today.strftime("%H:%M:%S"),
        "resulting_time": resulting_dt.strftime("%H:%M:%S"),
        "resulting_date": resulting_dt.strftime("%Y-%m-%d"),
        "resulting_display": resulting_dt.strftime("%A, %d %B %Y - %I:%M:%S %p"),
        "is_next_day": resulting_dt.date() > target_d
    }
