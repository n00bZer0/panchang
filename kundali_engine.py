"""
Kundali & Natal Astrology Calculation Engine
Calculates:
- D1 Lagna Chart (12 Houses, Ascendant, Planetary degrees, signs, houses)
- D9 Navamsha Chart
- Planetary Dignities (Exalted, Moolatrikona, Own, Friendly, Neutral, Enemy, Debilitated)
- Retrograde (Vakri) and Combustion (Asta)
- North-Indian Diamond Chart format data
"""
import swisseph as swe
from datetime import datetime
import pytz

PLANET_IDS = [
    (swe.SUN, "सूर्य", "Sun", "Su"),
    (swe.MOON, "चन्द्र", "Moon", "Mo"),
    (swe.MARS, "मंगल", "Mars", "Ma"),
    (swe.MERCURY, "बुध", "Mercury", "Me"),
    (swe.JUPITER, "गुरु", "Jupiter", "Ju"),
    (swe.VENUS, "शुक्र", "Venus", "Ve"),
    (swe.SATURN, "शनि", "Saturn", "Sa"),
    (swe.MEAN_NODE, "राहु", "Rahu", "Ra"),
]

RASHI_NAMES_HI = [
    "मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या",
    "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"
]

RASHI_NAMES_EN = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

RASHI_LORDS = [
    "मंगल", "शुक्र", "बुध", "चन्द्र", "सूर्य", "बुध",
    "शुक्र", "मंगल", "गुरु", "शनि", "शनि", "गुरु"
]

# Exaltation signs (0-indexed) & deep exaltation degrees
EXALTATION = {
    "Sun": (0, 10.0),      # Aries 10°
    "Moon": (1, 3.0),      # Taurus 3°
    "Mars": (9, 28.0),     # Capricorn 28°
    "Mercury": (5, 15.0),  # Virgo 15°
    "Jupiter": (3, 5.0),   # Cancer 5°
    "Venus": (11, 27.0),   # Pisces 27°
    "Saturn": (6, 20.0),   # Libra 20°
    "Rahu": (1, 15.0),     # Taurus / Gemini
    "Ketu": (7, 15.0)      # Scorpio / Sagittarius
}

# Debilitation signs (opposite of exaltation: (exalt_sign + 6) % 12)
DEBILITATION = {
    "Sun": 6,      # Libra
    "Moon": 7,     # Scorpio
    "Mars": 3,     # Cancer
    "Mercury": 11, # Pisces
    "Jupiter": 9,  # Capricorn
    "Venus": 5,    # Virgo
    "Saturn": 0,   # Aries
    "Rahu": 7,
    "Ketu": 1
}

OWN_SIGNS = {
    "Sun": [4],
    "Moon": [3],
    "Mars": [0, 7],
    "Mercury": [2, 5],
    "Jupiter": [8, 11],
    "Venus": [1, 6],
    "Saturn": [9, 10],
    "Rahu": [10],
    "Ketu": [7]
}

FRIENDS = {
    "Sun": ["Moon", "Mars", "Jupiter"],
    "Moon": ["Sun", "Mercury"],
    "Mars": ["Sun", "Moon", "Jupiter"],
    "Mercury": ["Sun", "Venus"],
    "Jupiter": ["Sun", "Moon", "Mars"],
    "Venus": ["Mercury", "Saturn"],
    "Saturn": ["Mercury", "Venus"],
    "Rahu": ["Venus", "Saturn", "Mercury"],
    "Ketu": ["Mars", "Venus", "Saturn"]
}

ENEMIES = {
    "Sun": ["Venus", "Saturn"],
    "Moon": [],
    "Mars": ["Mercury"],
    "Mercury": ["Moon"],
    "Jupiter": ["Mercury", "Venus"],
    "Venus": ["Sun", "Moon"],
    "Saturn": ["Sun", "Moon", "Mars"],
    "Rahu": ["Sun", "Moon", "Mars"],
    "Ketu": ["Sun", "Moon"]
}

COMBUSTION_ORB = {
    "Moon": 12.0,
    "Mars": 17.0,
    "Mercury": 14.0,
    "Jupiter": 11.0,
    "Venus": 10.0,
    "Saturn": 15.0
}

NAKSHATRAS_HI = [
    "अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा",
    "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वाफाल्गुनी", "उत्तराफाल्गुनी",
    "हस्त", "चित्रा", "स्वाति", "विशाखा", "अनुराधा", "ज्येष्ठा",
    "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा",
    "पूर्वाभाद्रपद", "उत्तराभाद्रपद", "रेवती"
]


def get_nakshatra_and_pada(deg: float):
    deg = deg % 360.0
    nak_span = 360.0 / 27.0  # 13°20' = 13.3333333°
    pada_span = nak_span / 4.0  # 3°20' = 3.3333333°
    nak_idx = int(deg / nak_span)
    nak_deg = deg - (nak_idx * nak_span)
    pada = int(nak_deg / pada_span) + 1
    return nak_idx, NAKSHATRAS_HI[nak_idx % 27], pada


def get_navamsha_sign(deg: float) -> int:
    """
    Each sign is divided into 9 navamshas of 3°20' (3.3333°).
    Total 108 navamshas in zodiac cycle.
    """
    deg = deg % 360.0
    navamsha_span = 360.0 / 108.0  # 3.3333333°
    total_navamsha_idx = int(deg / navamsha_span)
    return total_navamsha_idx % 12


def determine_dignity(planet_name_en: str, rashi_idx: int) -> tuple:
    if planet_name_en in EXALTATION and EXALTATION[planet_name_en][0] == rashi_idx:
        return "उच्च (Exalted)", "exalted"
    if planet_name_en in DEBILITATION and DEBILITATION[planet_name_en] == rashi_idx:
        return "नीच (Debilitated)", "debilitated"
    if planet_name_en in OWN_SIGNS and rashi_idx in OWN_SIGNS[planet_name_en]:
        return "स्वराशि (Own Sign)", "own"
    
    rashi_lord_en_map = {
        "मंगल": "Mars", "शुक्र": "Venus", "बुध": "Mercury",
        "चन्द्र": "Moon", "सूर्य": "Sun", "गुरु": "Jupiter", "शनि": "Saturn"
    }
    lord_en = rashi_lord_en_map.get(RASHI_LORDS[rashi_idx], "")
    
    friends = FRIENDS.get(planet_name_en, [])
    enemies = ENEMIES.get(planet_name_en, [])
    
    if lord_en in friends:
        return "मित्र राशि (Friendly)", "friendly"
    elif lord_en in enemies:
        return "शत्रु राशि (Enemy)", "enemy"
    else:
        return "सम राशि (Neutral)", "neutral"


def compute_kundali(date_str: str, time_str: str, lat: float, lon: float, tz_name: str = "Asia/Kolkata") -> dict:
    """
    Computes complete Janma Kundali for given date & time at lat, lon.
    Returns:
    - lagna_sign, lagna_deg
    - D1 chart (houses 1-12 with sign numbers and planets in each)
    - D9 Navamsha chart (houses 1-12 with navamsha signs and planets)
    - planets: list of all 9 planets with full details
    """
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    
    tz = pytz.timezone(tz_name)
    dt_naive = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
    dt_local = tz.localize(dt_naive)
    dt_utc = dt_local.astimezone(pytz.utc)
    
    hour_utc = dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0
    jd = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day, hour_utc)
    
    ayanamsha = swe.get_ayanamsa_ut(jd)
    
    # Calculate Ascendant (Lagna)
    cusps, ascmc = swe.houses_ex(jd, lat, lon, b'W', swe.FLG_SIDEREAL)
    asc_deg = ascmc[0] % 360.0
    lagna_rashi_idx = int(asc_deg / 30.0)
    lagna_deg_in_rashi = asc_deg % 30.0
    lagna_nak_idx, lagna_nak_name, lagna_pada = get_nakshatra_and_pada(asc_deg)
    lagna_navamsha_sign = get_navamsha_sign(asc_deg)
    
    # Compute Sun position first (for combustion check)
    sun_res, _ = swe.calc_ut(jd, swe.SUN, swe.FLG_SIDEREAL)
    sun_lon = sun_res[0] % 360.0
    
    planets_data = []
    
    # Compute 7 Grahas + Rahu
    for pid, name_hi, name_en, code in PLANET_IDS:
        res, _ = swe.calc_ut(jd, pid, swe.FLG_SIDEREAL | swe.FLG_SPEED)
        lon_deg = res[0] % 360.0
        speed = res[3]
        
        rashi_idx = int(lon_deg / 30.0)
        deg_in_rashi = lon_deg % 30.0
        nak_idx, nak_name, pada = get_nakshatra_and_pada(lon_deg)
        navamsha_sign = get_navamsha_sign(lon_deg)
        
        # House calculation from Lagna (1 to 12)
        house = ((rashi_idx - lagna_rashi_idx) % 12) + 1
        # Navamsha House calculation from Navamsha Lagna
        navamsha_house = ((navamsha_sign - lagna_navamsha_sign) % 12) + 1
        
        # Retrograde status
        is_retrograde = speed < 0 if name_en not in ["Sun", "Moon", "Rahu"] else (name_en == "Rahu")
        
        # Combustion (Asta)
        is_combust = False
        if name_en not in ["Sun", "Rahu"]:
            angular_dist = abs((lon_deg - sun_lon + 180) % 360 - 180)
            if angular_dist < COMBUSTION_ORB.get(name_en, 10.0):
                is_combust = True
                
        dignity_hi, dignity_key = determine_dignity(name_en, rashi_idx)
        
        planets_data.append({
            "name_hi": name_hi,
            "name_en": name_en,
            "code": code,
            "longitude": round(lon_deg, 4),
            "rashi_idx": rashi_idx,
            "rashi_hi": RASHI_NAMES_HI[rashi_idx],
            "rashi_en": RASHI_NAMES_EN[rashi_idx],
            "degree_str": f"{int(deg_in_rashi)}° {int((deg_in_rashi%1)*60):02d}'",
            "nakshatra_hi": nak_name,
            "pada": pada,
            "house": house,
            "navamsha_rashi_idx": navamsha_sign,
            "navamsha_rashi_hi": RASHI_NAMES_HI[navamsha_sign],
            "navamsha_house": navamsha_house,
            "is_retrograde": is_retrograde,
            "is_combust": is_combust,
            "dignity_hi": dignity_hi,
            "dignity_key": dignity_key
        })
    
    # Ketu is exactly 180° opposite Rahu
    rahu_data = next(p for p in planets_data if p["name_en"] == "Rahu")
    ketu_lon = (rahu_data["longitude"] + 180.0) % 360.0
    ketu_rashi_idx = int(ketu_lon / 30.0)
    ketu_deg_in_rashi = ketu_lon % 30.0
    ketu_nak_idx, ketu_nak_name, ketu_pada = get_nakshatra_and_pada(ketu_lon)
    ketu_navamsha_sign = get_navamsha_sign(ketu_lon)
    ketu_house = ((ketu_rashi_idx - lagna_rashi_idx) % 12) + 1
    ketu_navamsha_house = ((ketu_navamsha_sign - lagna_navamsha_sign) % 12) + 1
    ketu_dignity_hi, ketu_dignity_key = determine_dignity("Ketu", ketu_rashi_idx)
    
    planets_data.append({
        "name_hi": "केतु",
        "name_en": "Ketu",
        "code": "Ke",
        "longitude": round(ketu_lon, 4),
        "rashi_idx": ketu_rashi_idx,
        "rashi_hi": RASHI_NAMES_HI[ketu_rashi_idx],
        "rashi_en": RASHI_NAMES_EN[ketu_rashi_idx],
        "degree_str": f"{int(ketu_deg_in_rashi)}° {int((ketu_deg_in_rashi%1)*60):02d}'",
        "nakshatra_hi": ketu_nak_name,
        "pada": ketu_pada,
        "house": ketu_house,
        "navamsha_rashi_idx": ketu_navamsha_sign,
        "navamsha_rashi_hi": RASHI_NAMES_HI[ketu_navamsha_sign],
        "navamsha_house": ketu_navamsha_house,
        "is_retrograde": True,
        "is_combust": False,
        "dignity_hi": ketu_dignity_hi,
        "dignity_key": ketu_dignity_key
    })
    
    # Format D1 Lagna Chart Houses (1 to 12)
    d1_houses = {}
    for h in range(1, 13):
        sign_idx = (lagna_rashi_idx + (h - 1)) % 12
        planets_in_h = [p for p in planets_data if p["house"] == h]
        d1_houses[h] = {
            "house": h,
            "sign_idx": sign_idx,
            "sign_hi": RASHI_NAMES_HI[sign_idx],
            "sign_en": RASHI_NAMES_EN[sign_idx],
            "lord_hi": RASHI_LORDS[sign_idx],
            "planets": planets_in_h
        }
        
    # Format D9 Navamsha Chart Houses (1 to 12)
    d9_houses = {}
    for h in range(1, 13):
        sign_idx = (lagna_navamsha_sign + (h - 1)) % 12
        planets_in_h = [p for p in planets_data if p["navamsha_house"] == h]
        d9_houses[h] = {
            "house": h,
            "sign_idx": sign_idx,
            "sign_hi": RASHI_NAMES_HI[sign_idx],
            "sign_en": RASHI_NAMES_EN[sign_idx],
            "planets": planets_in_h
        }

    return {
        "birth_details": {
            "date": date_str,
            "time": time_str,
            "lat": lat,
            "lon": lon,
            "timezone": tz_name,
            "ayanamsha": round(ayanamsha, 4)
        },
        "lagna": {
            "longitude": round(asc_deg, 4),
            "rashi_idx": lagna_rashi_idx,
            "rashi_hi": RASHI_NAMES_HI[lagna_rashi_idx],
            "rashi_en": RASHI_NAMES_EN[lagna_rashi_idx],
            "degree_str": f"{int(lagna_deg_in_rashi)}° {int((lagna_deg_in_rashi%1)*60):02d}'",
            "nakshatra_hi": lagna_nak_name,
            "pada": lagna_pada,
            "navamsha_rashi_idx": lagna_navamsha_sign,
            "navamsha_rashi_hi": RASHI_NAMES_HI[lagna_navamsha_sign]
        },
        "planets": planets_data,
        "d1_chart": d1_houses,
        "d9_chart": d9_houses
    }
