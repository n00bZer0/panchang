"""
Vedic Advanced Module (vedic_advanced.py)
-----------------------------------------
World-class Vedic Astrology & Panchang Calculations:
1. Daily Vedic Sankalpa Generator (दैनिक संकल्प मंत्र)
2. 24-Hour Lagna Udaya Table (लग्न सारणी) using Swiss Ephemeris
3. 24-Hour Hora Table (होरा चक्र)
4. Comprehensive Bhadra Analysis (भद्रा वास - स्वर्ग, पाताल, मृत्युलोक व मुख/पुच्छ)
5. Auspicious Samskara & Action Muhurats (विवाह, गृह प्रवेश, वाहन, संपत्ति)
6. Solar & Lunar Eclipse Engine with Sutak Kaal (सूर्य व चन्द्र ग्रहण)
7. Personalized Tarabala & Chandrabala Calculator (ताराबल व चन्द्रबल)
"""

import math
import datetime
import pytz
import swisseph as swe

swe.set_sid_mode(swe.SIDM_LAHIRI)

RASHIS_HI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"]
RASHIS_EN = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
RASHI_NATURE_HI = ["चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)", "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)",
                   "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)", "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)"]

NAKSHATRAS_HI = [
    "अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा", "पुनर्वसु", "पुष्य", "आश्लेषा",
    "मघा", "पूर्वाफाल्गुनी", "उत्तराफाल्गुनी", "हस्त", "चित्रा", "स्वाती", "विशाखा", "अनुराधा", "ज्येष्ठा",
    "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा", "पूर्वाभाद्रपद", "उत्तराभाद्रपद", "रेवती"
]

HORA_SEQUENCE = [
    {"lord": "Sun", "lord_hi": "सूर्य", "icon": "☀️", "nature": "तेजस्वी / राजकीय", "suitable": "राजकीय कार्य, पद ग्रहण, औषधि सेवन, तांबे/स्वर्ण क्रय, नेत्र परीक्षा"},
    {"lord": "Venus", "lord_hi": "शुक्र", "icon": "⚪", "nature": "सौम्य / विलास", "suitable": "आभूषण, वस्त्र, सौंदर्य प्रसाधन, वाहन क्रय, कला, नवीन संबंध"},
    {"lord": "Mercury", "lord_hi": "बुध", "icon": "🟢", "nature": "बौद्धिक / वाणिज्य", "suitable": "व्यापार, लेखा-जोखा, विद्यारम्भ, लेखन, दस्तखत, कंप्यूटर/संचार कार्य"},
    {"lord": "Moon", "lord_hi": "चन्द्र", "icon": "🌙", "nature": "शीतल / जलीय", "suitable": "जल यात्रा, तरल पदार्थ, कृषि, माता की सेवा, चांदी, शांति कर्म"},
    {"lord": "Saturn", "lord_hi": "शनि", "icon": "🪐", "nature": "स्थिर / मन्द", "suitable": "लोहा, मशीनरी, तेल, भूमि/भवन निर्माण, कृषि कार्य, श्रमदान (शुभ कार्य वर्जित)"},
    {"lord": "Jupiter", "lord_hi": "गुरु", "icon": "🟡", "nature": "शुभ / गुरु", "suitable": "धर्म, पूजा, यज्ञ, विद्या, स्वर्ण क्रय, बैंक कार्य, विवाह वार्ता, गुरु दर्शन"},
    {"lord": "Mars", "lord_hi": "मंगल", "icon": "🔴", "nature": "उग्र / साहसी", "suitable": "भूमि सौदा, शस्त्र, पुलिस/सेना, सर्जरी, वाद-विवाद, भट्ठी/अग्नि कार्य"}
]

WEEKDAY_HORA_START = {
    0: 0, # Sunday: Sun (0)
    1: 3, # Monday: Moon (3)
    2: 6, # Tuesday: Mars (6)
    3: 2, # Wednesday: Mercury (2)
    4: 5, # Thursday: Jupiter (5)
    5: 1, # Friday: Venus (1)
    6: 4  # Saturday: Saturn (4)
}

TARABALA_TYPES = [
    {"id": 1, "name_hi": "जन्म तारा", "name_en": "Janma", "nature": "मध्यम / सतर्क", "desc": "शारीरिक स्वास्थ्य का ध्यान रखें, नवीन शुरुआत में सावधानी बरतें।", "score": 2, "badge": "bg-yellow-100 text-yellow-800"},
    {"id": 2, "name_hi": "सम्पत् तारा", "name_en": "Sampat", "nature": "अत्यंत शुभ (धन लाभ)", "desc": "धन आगमन, व्यापार विस्तार, निवेश व भौतिक समृद्धि हेतु सर्वश्रेष्ठ।", "score": 3, "badge": "bg-green-100 text-green-800"},
    {"id": 3, "name_hi": "विपत् तारा", "name_en": "Vipat", "nature": "अशुभ (कष्ट / बाधा)", "desc": "विपत्ति व असफलता की सम्भावना। महत्वपूर्ण कार्य आज टालें।", "score": 0, "badge": "bg-red-100 text-red-800"},
    {"id": 4, "name_hi": "क्षेम तारा", "name_en": "Kshema", "nature": "शुभ (कल्याणकारी)", "desc": "कार्य सिद्धि, सुख-शांति व पारिवारिक सौहार्द हेतु उत्तम समय।", "score": 3, "badge": "bg-green-100 text-green-800"},
    {"id": 5, "name_hi": "प्रत्यरि तारा", "name_en": "Pratyari", "nature": "अशुभ (शत्रु / विवाद)", "desc": "वाद-विवाद व विरोध की सम्भावना। संयम रखें व कलह से बचें।", "score": 0, "badge": "bg-red-100 text-red-800"},
    {"id": 6, "name_hi": "साधक तारा", "name_en": "Sadhaka", "nature": "सर्वश्रेष्ठ (कार्य सिद्धि)", "desc": "कठिन कार्य, परीक्षा, साक्षात्कार व महत्त्वाकांक्षी योजनाओं में विजय।", "score": 3, "badge": "bg-emerald-100 text-emerald-900"},
    {"id": 7, "name_hi": "वध / निधन तारा", "name_en": "Vadha / Naidhana", "nature": "अत्यंत त्याज्य (वर्जित)", "desc": "सर्वथा अशुभ। यात्रा, शल्यक्रिया व नवीन अनुबंध पूर्णतः टालें।", "score": 0, "badge": "bg-red-200 text-red-950 font-bold"},
    {"id": 8, "name_hi": "मित्र तारा", "name_en": "Mitra", "nature": "शुभ (सहयोग / मैत्री)", "desc": "मित्रों का सहयोग, सामाजिक संबंध व सामान्य कार्य हेतु अनुकूल।", "score": 3, "badge": "bg-green-100 text-green-800"},
    {"id": 9, "name_hi": "अतिमित्र तारा", "name_en": "Ati-Mitra", "nature": "परम शुभ (अनुकूल)", "desc": "अत्यंत प्रिय व्यक्ति से मिलन, स्थायी मित्रता व हर्षदायक समाचार।", "score": 3, "badge": "bg-emerald-100 text-emerald-900"}
]


# ==============================================================================
# 1. DAILY VEDIC SANKALPA GENERATOR (दैनिक संकल्प मंत्र)
# ==============================================================================
def generate_vedic_sankalpa(panchang_data, city_name="वाराणसी"):
    """
    Generates authentic, traditional Vedic Sankalpa Mantra in Sanskrit with Hindi translation.
    """
    samvat = panchang_data.get("samvat", {})
    vikram = samvat.get("vikram", 2083)
    shaka = samvat.get("shaka", 1948)
    
    # 60 Jovian Samvatsara names (Prabhava to Kshaya)
    SAMVATSARA_NAMES = [
        "प्रभव", "विभव", "शुक्ल", "प्रमोद", "प्रजापति", "अङ्गिरा", "श्रीमुख", "भाव", "युवा", "धाता",
        "ईश्वर", "बहुधान्य", "प्रमाथी", "विक्रम", "वृषप्रजा", "चित्रभानु", "सुभानु", "तारण", "पार्थिव", "व्यय",
        "सर्वजित्", "सर्वधारी", "विरोधी", "विकृति", "खर", "नन्दन", "विजय", "जय", "मन्मथ", "दुर्मुख",
        "हेमलम्ब", "विलम्ब", "विकारी", "शार्वरी", "प्लव", "शुभकृत", "शोभन", "क्रोधी", "विश्वावसु", "पराभव",
        "प्लवङ्ग", "कीलक", "सौम्य", "साधारण", "विरोधकृत", "परिधावी", "प्रमादी", "आनन्द", "राक्षस", "नल",
        "पिङ्गल", "कालयुक्त", "सिद्धार्थ", "रौद्र", "दुर्मति", "दुन्दुभि", "रुधिरोद्गारी", "रक्ताक्ष", "क्रोधन", "क्षय"
    ]
    # Standard North Indian Samvatsara calculation
    samvat_idx = (vikram + 9) % 60
    samvatsara_name = SAMVATSARA_NAMES[samvat_idx]
    
    ayana_obj = panchang_data.get("ayana", "उत्तरायण")
    ayana = ayana_obj.get("hi", "उत्तरायण") if isinstance(ayana_obj, dict) else ayana_obj
    
    ritu_obj = panchang_data.get("ritu", "वसंत")
    ritu = ritu_obj.get("hi", "वसंत") if isinstance(ritu_obj, dict) else ritu_obj
    masa_info = panchang_data.get("masa", {})
    masa_name = masa_info.get("purnimanta_hi", "चैत्र")
    
    tithi_info = panchang_data.get("tithi", {})
    tithi_name = tithi_info.get("hi", "प्रतिपदा")
    paksha_name = tithi_info.get("paksha_hi", "शुक्ल")
    
    vara_info = panchang_data.get("vara", {})
    vara_name = vara_info.get("hi", "रविवार")
    
    # Sanskrit weekday replacement
    vara_sanskrit_map = {
        "रविवार": "भानुवासरे", "सोमवार": "इन्दुवासरे", "मंगलवार": "भौमवासरे",
        "बुधवार": "सौम्यवासरे", "गुरुवार": "बृहस्पतिवासरे", "शुक्रवार": "भृगुवासरे", "शनिवार": "स्थिरवासरे"
    }
    vara_sanskrit = vara_sanskrit_map.get(vara_name, f"{vara_name} वासरे")
    
    nak_info = panchang_data.get("nakshatra", {})
    nak_name = nak_info.get("hi", "अश्विनी")
    
    yoga_info = panchang_data.get("yoga", {})
    yoga_name = yoga_info.get("hi", "विष्कुम्भ")
    
    karana_info = panchang_data.get("karana", {})
    karana_name = karana_info.get("hi", "बव")

    # Ayana Sanskrit and Hindi formatting
    ayana_sans = "उत्तरायणे" if "उत्तर" in ayana else "दक्षिणायने"
    ayana_hi_str = ayana if "अयन" in ayana else f"{ayana}ायन"

    sanskrit_text = (
        f"ॐ विष्णुर्विष्णुर्विष्णुः श्रीमद्भगवतो महापुरुषस्य विष्णोराज्ञया प्रवर्त्तमानस्य "
        f"अद्य श्रीब्रह्मणोऽह्नि द्वितीयपरार्धे श्रीश्वेतवाराहकल्पे वैवस्वतमन्वन्तरे "
        f"अष्टाविंशतितमे युगे कलियुगे कलिप्रथमचरणे जम्बूद्वीपे भारतवर्षे भरतखण्डे आर्यावर्तैकदेशान्तर्गते "
        f"{city_name} नगरे, भास्वति श्रीसूर्ये {ayana_sans}, {ritu} ऋतौ, महामाङ्गल्यप्रदे मासोत्तमे "
        f"{masa_name} मासे, {paksha_name} पक्षे, {tithi_name} तिथौ, {vara_sanskrit}, "
        f"{nak_name} नक्षत्रे, {yoga_name} योगे, {karana_name} करणे, "
        f"श्रीविक्रमसंवत्सरे {vikram} '{samvatsara_name}' नाम्नि संवत्सरे, श्रीशालिवाहनशाके {shaka}, "
        f"मम आत्मनः श्रुतिस्मृतिपुराणोक्त-फलप्राप्त्यर्थं, सकलपापक्षयपूर्वकं धर्मार्थकाममोक्षफलावाप्तये, "
        f"श्रीपरमेश्वरप्रीत्यर्थं देव-ऋषि-पितृ-पूजनं / व्रत-अनुष्ठानं करिष्ये।"
    )

    hindi_meaning = (
        f"भगवान विष्णु का तीन बार स्मरण कर देश और काल का उच्चारण: आज ब्रह्माजी के दूसरे परार्ध में, श्वेतवाराह कल्प में, "
        f"वैवस्वत मन्वन्तर में, कलियुग के प्रथम चरण में, जम्बूद्वीप (भारतवर्ष) के अन्तर्गत {city_name} नगर में, "
        f"सूर्य के {ayana_hi_str}, {ritu} ऋतु, {masa_name} मास, {paksha_name} पक्ष, {tithi_name} तिथि, {vara_name}, "
        f"{nak_name} नक्षत्र, {yoga_name} योग, {karana_name} करण, विक्रम संवत् {vikram} ('{samvatsara_name}' संवत्सर), "
        f"शाके {shaka} में—मैं अपने सभी पापों के क्षय तथा धर्म, अर्थ, काम व मोक्ष की प्राप्ति एवं भगवान की प्रसन्नता हेतु "
        f"आज का पूजन, व्रत व नित्यकर्म का संकल्प लेता हूँ।"
    )

    return {
        "sanskrit": sanskrit_text,
        "hindi": hindi_meaning,
        "elements": {
            "samvat": f"{vikram} ({samvatsara_name})",
            "shaka": str(shaka),
            "ayana": ayana,
            "ritu": ritu,
            "masa": masa_name,
            "paksha": paksha_name,
            "tithi": tithi_name,
            "vara": vara_name,
            "nakshatra": nak_name,
            "yoga": yoga_name,
            "karana": karana_name,
            "city": city_name
        }
    }


# ==============================================================================
# 2. 24-HOUR LAGNA TRANSITIONS TABLE (लग्न सारणी)
# ==============================================================================
def compute_24_lagna_table(sr_local_dt, lat, lon, tz_str):
    """
    Computes all 12 Lagna (Ascendant) transitions from today's sunrise to next sunrise
    using Swiss Ephemeris Lahiri Sidereal houses.
    """
    dt_sr = sr_local_dt
    dt_end = dt_sr + datetime.timedelta(hours=24)
    
    def get_lagna_at(dt):
        dt_utc = dt.astimezone(pytz.utc)
        hour_decimal = dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0
        jd = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day, hour_decimal)
        res, ascmc = swe.houses_ex(jd, lat, lon, b'P', swe.FLG_SIDEREAL)
        asc = ascmc[0] % 360.0
        rashi_idx = int(asc // 30)
        deg_in_rashi = asc % 30
        return rashi_idx, deg_in_rashi, asc

    transitions = []
    prev_rashi, _, _ = get_lagna_at(dt_sr)
    cur_start_dt = dt_sr
    
    step_minutes = 2
    steps = int((24 * 60) / step_minutes) + 5
    
    for i in range(1, steps):
        t = dt_sr + datetime.timedelta(minutes=i * step_minutes)
        if t > dt_end:
            break
        r_idx, _, _ = get_lagna_at(t)
        if r_idx != prev_rashi:
            # Binary search to within 10 seconds
            t_low = t - datetime.timedelta(minutes=step_minutes)
            t_high = t
            for _ in range(7):
                t_mid = t_low + (t_high - t_low) / 2
                mid_r, _, _ = get_lagna_at(t_mid)
                if mid_r == prev_rashi:
                    t_low = t_mid
                else:
                    t_high = t_mid
            trans_dt = t_high
            dur = int((trans_dt - cur_start_dt).total_seconds() / 60)
            transitions.append({
                "rashi_idx": prev_rashi,
                "rashi_hi": RASHIS_HI[prev_rashi],
                "rashi_en": RASHIS_EN[prev_rashi],
                "nature_hi": RASHI_NATURE_HI[prev_rashi],
                "start": cur_start_dt.strftime("%H:%M"),
                "end": trans_dt.strftime("%H:%M"),
                "duration_min": dur,
                "is_sthira": prev_rashi in (1, 4, 7, 10), # Vrishabha, Simha, Vrischika, Kumbha
                "is_chara": prev_rashi in (0, 3, 6, 9)     # Mesha, Karka, Tula, Makara
            })
            prev_rashi = r_idx
            cur_start_dt = trans_dt
            
    # Final slice until sunrise
    dur = int((dt_end - cur_start_dt).total_seconds() / 60)
    transitions.append({
        "rashi_idx": prev_rashi,
        "rashi_hi": RASHIS_HI[prev_rashi],
        "rashi_en": RASHIS_EN[prev_rashi],
        "nature_hi": RASHI_NATURE_HI[prev_rashi],
        "start": cur_start_dt.strftime("%H:%M"),
        "end": dt_end.strftime("%H:%M"),
        "duration_min": dur,
        "is_sthira": prev_rashi in (1, 4, 7, 10),
        "is_chara": prev_rashi in (0, 3, 6, 9)
    })
    return transitions


# ==============================================================================
# 3. 24-HOUR HORA TABLE (होरा चक्र)
# ==============================================================================
def compute_24_hora_table(sr_dt, ss_dt, sr_next_dt, weekday_idx):
    """
    Computes 12 Day Horas and 12 Night Horas.
    First hora is ruled by Day Lord. Subsequent horas follow Chaldean order.
    """
    day_duration_sec = (ss_dt - sr_dt).total_seconds()
    night_duration_sec = (sr_next_dt - ss_dt).total_seconds()
    
    day_hora_sec = day_duration_sec / 12.0
    night_hora_sec = night_duration_sec / 12.0
    
    first_hora_idx = WEEKDAY_HORA_START.get(weekday_idx, 0)
    
    horas = []
    
    # 12 Day Horas
    for i in range(12):
        h_start = sr_dt + datetime.timedelta(seconds=i * day_hora_sec)
        h_end = sr_dt + datetime.timedelta(seconds=(i + 1) * day_hora_sec)
        hora_obj = HORA_SEQUENCE[(first_hora_idx + i) % 7]
        horas.append({
            "num": i + 1,
            "period": "day",
            "period_hi": "दिन की होरा",
            "lord": hora_obj["lord"],
            "lord_hi": hora_obj["lord_hi"],
            "icon": hora_obj["icon"],
            "nature": hora_obj["nature"],
            "suitable": hora_obj["suitable"],
            "start": h_start.strftime("%H:%M"),
            "end": h_end.strftime("%H:%M"),
            "is_shubh": hora_obj["lord"] in ("Jupiter", "Venus", "Mercury", "Moon")
        })
        
    # 12 Night Horas
    for i in range(12):
        h_start = ss_dt + datetime.timedelta(seconds=i * night_hora_sec)
        h_end = ss_dt + datetime.timedelta(seconds=(i + 1) * night_hora_sec)
        hora_obj = HORA_SEQUENCE[(first_hora_idx + 12 + i) % 7]
        horas.append({
            "num": 13 + i,
            "period": "night",
            "period_hi": "रात्रि की होरा",
            "lord": hora_obj["lord"],
            "lord_hi": hora_obj["lord_hi"],
            "icon": hora_obj["icon"],
            "nature": hora_obj["nature"],
            "suitable": hora_obj["suitable"],
            "start": h_start.strftime("%H:%M"),
            "end": h_end.strftime("%H:%M"),
            "is_shubh": hora_obj["lord"] in ("Jupiter", "Venus", "Mercury", "Moon")
        })
        
    return horas


# ==============================================================================
# 4. COMPREHENSIVE BHADRA ANALYSIS (भद्रा वास एवं मुख/पुच्छ विचार)
# ==============================================================================
def compute_detailed_bhadra(karana_info, moon_rashi_idx, sr_dt, ss_dt):
    """
    Bhadra is Vishti Karana (7th movable karana).
    Analyzes:
    1. Active status and timings.
    2. Bhadra Nivasa (स्वर्ग, पाताल, मृत्युलोक) based on Moon Rashi:
       - कर्क, सिंह, कुंभ, मीन -> स्वर्ग लोक (शुभफलदायी)
       - मेष, वृषभ, मिथुन, वृश्चिक -> पाताल लोक (धन लाभ)
       - कन्या, तुला, धनु, मकर -> मृत्यु लोक (पृथ्वी) (अत्यंत कष्टकारी, त्याज्य)
    3. Bhadra Mukha & Puchha timings.
    """
    karana_name_en = karana_info.get("en", "")
    karana_name_hi = karana_info.get("hi", "")
    is_active = (karana_name_en == "Vishti" or "विष्टि" in karana_name_hi or "भद्रा" in karana_name_hi)

    # Moon rashi determines Bhadra Nivasa
    # 0: Mesha, 1: Vrishabha, 2: Mithuna, 3: Karka, 4: Simha, 5: Kanya,
    # 6: Tula, 7: Vrischika, 8: Dhanu, 9: Makara, 10: Kumbha, 11: Meena
    if moon_rashi_idx in (3, 4, 10, 11):
        nivasa_loka = "स्वर्ग लोक"
        nivasa_desc = "चन्द्रमा कर्क, सिंह, कुंभ या मीन में होने से भद्रा का वास 'स्वर्ग लोक' में है। शास्त्रानुसार स्वर्ग की भद्रा शुभ फल देती है तथा पृथ्वी वासियों पर इसका कोई अनिष्ट प्रभाव नहीं होता।"
        is_inauspicious_on_earth = False
        loka_badge = "bg-green-100 text-green-800 border-green-300"
    elif moon_rashi_idx in (0, 1, 2, 7):
        nivasa_loka = "पाताल लोक"
        nivasa_desc = "चन्द्रमा मेष, वृषभ, मिथुन या वृश्चिक में होने से भद्रा का वास 'पाताल लोक' में है। पाताल की भद्रा धन-धान्य प्रदायक मानी गई है और पृथ्वी पर दोषरहित है।"
        is_inauspicious_on_earth = False
        loka_badge = "bg-blue-100 text-blue-800 border-blue-300"
    else: # 5: Kanya, 6: Tula, 8: Dhanu, 9: Makara
        nivasa_loka = "मृत्यु लोक (पृथ्वी)"
        nivasa_desc = "चन्द्रमा कन्या, तुला, धनु या मकर में होने से भद्रा का वास 'मृत्यु लोक' (पृथ्वी) पर है। शास्त्रानुसार मृत्युलोक की भद्रा में कोई भी शुभ कार्य (विवाह, मुंडन, गृह प्रवेश, रक्षाबंधन आदि) सर्वथा त्याज्य है।"
        is_inauspicious_on_earth = True
        loka_badge = "bg-red-100 text-red-800 border-red-300"

    ends_str = karana_info.get("ends", "")

    return {
        "is_active": is_active,
        "nivasa_loka": nivasa_loka,
        "nivasa_desc": nivasa_desc,
        "is_inauspicious_on_earth": is_inauspicious_on_earth if is_active else False,
        "loka_badge": loka_badge,
        "ends": ends_str,
        "mukha_desc": "भद्रा का मुख काल (प्रथम 5 घटी / ~2 घंटे) पूर्णतः त्याज्य है।",
        "puchha_desc": "भद्रा का पुच्छ काल (अंतिम 3 घटी / ~1 घंटा 12 मिनट) में आपातकाल में शुभ कार्य सिद्ध हो सकते हैं।",
        "general_advice": (
            "⚠️ मृत्युलोक की भद्रा में कोई भी नया कार्य, विवाह, मुंडन, गृह प्रवेश, रक्षाबंधन न करें।"
            if (is_active and is_inauspicious_on_earth) else
            ("✨ आज भद्रा स्वर्ग/पाताल लोक में होने के कारण पृथ्वी पर निर्दोष व शुभफलदायी है।" if is_active else "🛡️ आज भद्रा का कोई दोष नहीं है (सर्वथा शुभ)।")
        )
    }


# ==============================================================================
# 5. AUSPICIOUS MUHURATS (विवाह, गृह प्रवेश, वाहन, संपत्ति)
# ==============================================================================
def compute_auspicious_muhurats(panchang_data, lagna_table):
    """
    Evaluates suitability for major Samskaras and actions:
    1. Vivah (विवाह)
    2. Griha Pravesh (गृह प्रवेश)
    3. Vahan Kray (वाहन क्रय)
    4. Sampatti Kray / Registry (संपत्ति क्रय)
    """
    tithi_info = panchang_data.get("tithi", {})
    t_num = tithi_info.get("index", 0) + 1
    t_paksha = tithi_info.get("paksha_en", "Shukla")
    
    nak_info = panchang_data.get("nakshatra", {})
    nak_name = nak_info.get("en", "")
    nak_name_hi = nak_info.get("hi", "")
    
    vara_info = panchang_data.get("vara", {})
    vara_name = vara_info.get("en_weekday", "")
    
    # Check Kharmas (Sun in Dhanu 240-270 or Meena 330-360)
    sun_deg = panchang_data.get("patra", {}).get("sun_nirayana", 0.0)
    is_kharmas = (240.0 <= sun_deg < 270.0) or (330.0 <= sun_deg < 360.0)
    
    # Find Sthira and Chara lagnas in today's table
    sthira_lagnas = [l for l in lagna_table if l.get("is_sthira")]
    chara_lagnas = [l for l in lagna_table if l.get("is_chara")]

    # 1. Vivah Suitability
    # Tithis: Dwitiya, Tritiya, Panchami, Saptami, Dashami, Ekadashi, Trayodashi
    # Nakshatras: Rohini, Mrigashira, Magha, U-Phalguni, Hasta, Swati, Anuradha, Mula, U-Ashadha, U-Bhadrapada, Revati
    vivah_nakshatras = ["Rohini", "Mrigashirsha", "Magha", "Uttara Phalguni", "Hasta", "Swati", "Anuradha", "Mula", "Uttara Ashadha", "Uttara Bhadrapada", "Revati"]
    vivah_tithis = [2, 3, 5, 7, 10, 11, 13]
    
    vivah_ok = (not is_kharmas) and (t_num in vivah_tithis) and any(vn in nak_name for vn in vivah_nakshatras) and (vara_name not in ("Tuesday", "Saturday"))
    
    # 2. Griha Pravesh Suitability
    # Prefers Sthira Lagna, Shukla Paksha or early Krishna, Nakshatras: Rohini, U-Phalguni, U-Ashadha, U-Bhadrapada, Anuradha, Revati
    gp_nakshatras = ["Rohini", "Uttara Phalguni", "Uttara Ashadha", "Uttara Bhadrapada", "Anuradha", "Revati", "Mrigashirsha"]
    gp_ok = (not is_kharmas) and any(gn in nak_name for gn in gp_nakshatras) and (t_num in [2, 3, 5, 7, 10, 11, 12, 13]) and (vara_name in ("Monday", "Wednesday", "Thursday", "Friday"))

    # 3. Vehicle Purchase (वाहन क्रय)
    # Prefers Chara Lagna, Nakshatras: Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, Ashwini, Hasta
    vahan_nakshatras = ["Swati", "Punarvasu", "Shravana", "Dhanishta", "Shatabhisha", "Ashwini", "Hasta", "Rohini"]
    vahan_ok = any(vn in nak_name for vn in vahan_nakshatras) and (vara_name not in ("Tuesday", "Saturday")) and (t_num not in (4, 9, 14, 30))

    # 4. Property Purchase (भूमि / भवन क्रय)
    # Nakshatras: Mrigashira, Magha, Visakha, Anuradha, Mula, Revati, Purva Bhadrapada
    prop_nakshatras = ["Mrigashirsha", "Magha", "Vishakha", "Anuradha", "Mula", "Revati", "Purva Bhadrapada"]
    prop_ok = any(pn in nak_name for pn in prop_nakshatras) and (vara_name in ("Thursday", "Friday", "Monday", "Wednesday")) and (t_num not in (4, 9, 14, 30))

    return {
        "is_kharmas": is_kharmas,
        "kharmas_desc": "सूर्य देव धनु या मीन राशि में होने से खरमास (मलमास) जारी है, जिसमें शुभ विवाह व गृह प्रवेश वर्जित होते हैं।" if is_kharmas else "खरमास नहीं है (शुभ कार्य हेतु अनुकूल)।",
        "vivah": {
            "is_favorable": vivah_ok,
            "status_hi": "विवाह हेतु शुभ मुहूर्त उपलब्ध" if vivah_ok else "आज विवाह हेतु सामान्य अथवा परिहार्य दिन",
            "best_lagna": sthira_lagnas[0]["rashi_hi"] + " लग्न (" + sthira_lagnas[0]["start"] + " - " + sthira_lagnas[0]["end"] + ")" if sthira_lagnas else "स्थिर लग्न",
            "reason": "शुभ तिथि, नक्षत्र एवं वार का योग" if vivah_ok else ("खरमास जारी है" if is_kharmas else "विवाह हेतु विशेष नक्षत्र संयोग नहीं")
        },
        "griha_pravesh": {
            "is_favorable": gp_ok,
            "status_hi": "गृह प्रवेश हेतु अति शुभ दिन" if gp_ok else "गृह प्रवेश हेतु सामान्य दिन",
            "best_lagna": sthira_lagnas[0]["rashi_hi"] + " लग्न (" + sthira_lagnas[0]["start"] + " - " + sthira_lagnas[0]["end"] + ")" if sthira_lagnas else "स्थिर लग्न",
            "reason": "स्थिर लग्न व अनुकूल नक्षत्र" if gp_ok else "गृह प्रवेश हेतु शास्त्रोक्त प्रमुख नक्षत्र अनुपलब्ध"
        },
        "vahan": {
            "is_favorable": vahan_ok,
            "status_hi": "वाहन क्रय व डिलीवरी हेतु शुभ" if vahan_ok else "वाहन क्रय हेतु सामान्य दिन",
            "best_lagna": chara_lagnas[0]["rashi_hi"] + " लग्न (" + chara_lagnas[0]["start"] + " - " + chara_lagnas[0]["end"] + ")" if chara_lagnas else "चर लग्न",
            "reason": "चर लग्न एवं गतिमान नक्षत्र योग" if vahan_ok else "रिक्ता तिथि अथवा वर्जित वार"
        },
        "property": {
            "is_favorable": prop_ok,
            "status_hi": "भूमि / संपत्ति रजिस्ट्री हेतु शुभ" if prop_ok else "संपत्ति क्रय हेतु सामान्य दिन",
            "best_lagna": sthira_lagnas[0]["rashi_hi"] + " लग्न (" + sthira_lagnas[0]["start"] + " - " + sthira_lagnas[0]["end"] + ")" if sthira_lagnas else "स्थिर लग्न",
            "reason": "स्थिर भूमि नक्षत्र संयोग" if prop_ok else "स्थिर योग का अभाव"
        }
    }


# ==============================================================================
# 6. SOLAR & LUNAR ECLIPSE ENGINE WITH SUTAK (ग्रहण इंजन)
# ==============================================================================
def compute_year_eclipses(year, lat, lon, tz_str):
    """
    Computes all Solar and Lunar Eclipses for the given year using Swiss Ephemeris.
    Includes local visibility in city and Sutak Kaal timings.
    """
    tz = pytz.timezone(tz_str)
    jd_start = swe.julday(year, 1, 1, 0.0)
    jd_end = swe.julday(year + 1, 1, 1, 0.0)
    
    eclipses = []
    
    # 1. Solar Eclipses
    jd = jd_start
    while jd < jd_end:
        ret, tret = swe.sol_eclipse_when_glob(jd, 0, 0)
        t_max = tret[0]
        if t_max >= jd_end:
            break
            
        y, m, d, h_dec = swe.revjul(t_max)
        dt_utc = pytz.utc.localize(datetime.datetime(y, m, d, int(h_dec), int((h_dec % 1) * 60)))
        dt_local = dt_utc.astimezone(tz)
        
        # Check local visibility
        try:
            ret_loc, tret_loc, attr_loc = swe.sol_eclipse_when_loc(t_max - 0.5, (lon, lat, 0.0), 0)
            is_visible_locally = (attr_loc[0] > 0.01) # Fraction covered > 1%
            frac_cov = round(attr_loc[0] * 100, 1)
        except Exception:
            is_visible_locally = False
            frac_cov = 0.0
            
        ecl_type_hi = "खग्रास (पूर्ण सूर्य ग्रहण)" if (ret & swe.ECL_TOTAL) else ("कंकणाकृति (सूर्य ग्रहण)" if (ret & swe.ECL_ANNULAR) else "खण्डग्रास (आंशिक सूर्य ग्रहण)")
        
        # Sutak: 12 hours before start of eclipse (4 Prahars)
        sutak_start = dt_local - datetime.timedelta(hours=12)
        sutak_end = dt_local + datetime.timedelta(hours=2)
        
        eclipses.append({
            "type": "solar",
            "type_hi": "सूर्य ग्रहण",
            "category_hi": ecl_type_hi,
            "icon": "☀️🌑",
            "date": dt_local.strftime("%Y-%m-%d"),
            "date_display": dt_local.strftime("%d %b %Y"),
            "time_max": dt_local.strftime("%H:%M"),
            "is_visible_locally": is_visible_locally,
            "visibility_desc": f"आपके स्थान पर दृश्यमान ({frac_cov}% ग्रास)" if is_visible_locally else "भारत / आपके स्थान पर दृश्य नहीं है (सूतक मान्य नहीं)",
            "sutak_start": sutak_start.strftime("%H:%M (%d %b)"),
            "sutak_end": sutak_end.strftime("%H:%M"),
            "sutak_applicable": is_visible_locally,
            "rules": "सूतक काल में मन्दिर कपाट बंद, भोजन त्याग, मूर्ति स्पर्श निषेध। बाल, वृद्ध व रोगियों को छूट।"
        })
        jd = t_max + 25.0

    # 2. Lunar Eclipses
    jd = jd_start
    while jd < jd_end:
        ret, tret = swe.lun_eclipse_when(jd, 0, 0)
        t_max = tret[0]
        if t_max >= jd_end:
            break
            
        y, m, d, h_dec = swe.revjul(t_max)
        dt_utc = pytz.utc.localize(datetime.datetime(y, m, d, int(h_dec), int((h_dec % 1) * 60)))
        dt_local = dt_utc.astimezone(tz)
        
        try:
            ret_loc, tret_loc, attr_loc = swe.lun_eclipse_when_loc(t_max - 0.5, (lon, lat, 0.0), 0)
            is_visible_locally = (attr_loc[0] > 0.01)
            frac_cov = round(attr_loc[0] * 100, 1)
        except Exception:
            is_visible_locally = False
            frac_cov = 0.0

        ecl_type_hi = "खग्रास (पूर्ण चन्द्र ग्रहण)" if (ret & swe.ECL_TOTAL) else ("खण्डग्रास (आंशिक चन्द्र ग्रहण)" if (ret & swe.ECL_PARTIAL) else "उपच्छाया (मांद्य चन्द्र ग्रहण)")

        # Sutak: 9 hours before start of lunar eclipse (3 Prahars)
        sutak_start = dt_local - datetime.timedelta(hours=9)
        sutak_end = dt_local + datetime.timedelta(hours=1, minutes=30)

        eclipses.append({
            "type": "lunar",
            "type_hi": "चन्द्र ग्रहण",
            "category_hi": ecl_type_hi,
            "icon": "🌕🌑",
            "date": dt_local.strftime("%Y-%m-%d"),
            "date_display": dt_local.strftime("%d %b %Y"),
            "time_max": dt_local.strftime("%H:%M"),
            "is_visible_locally": is_visible_locally,
            "visibility_desc": f"आपके स्थान पर दृश्यमान ({frac_cov}% ग्रास)" if is_visible_locally else "भारत / आपके स्थान पर दृश्य नहीं है (सूतक मान्य नहीं)",
            "sutak_start": sutak_start.strftime("%H:%M (%d %b)"),
            "sutak_end": sutak_end.strftime("%H:%M"),
            "sutak_applicable": is_visible_locally,
            "rules": "सूतक काल चन्द्र ग्रहण से 9 घंटे पूर्व प्रारम्भ। गर्भवती स्त्रियां विशेष सावधानी रखें। ग्रहण मोक्ष पश्चात स्नान व दान अनिवार्य।"
        })
        jd = t_max + 25.0

    eclipses.sort(key=lambda x: x["date"])
    return eclipses


# ==============================================================================
# 7. PERSONALIZED TARABALA & CHANDRABALA (ताराबल व चन्द्रबल)
# ==============================================================================
def compute_tarabala_chandrabala(birth_nak_idx, birth_rashi_idx, transit_nak_idx, transit_rashi_idx):
    """
    Computes personalized Tarabala (from Birth Nakshatra to Transit Nakshatra)
    and Chandrabala (from Birth Rashi to Transit Moon Rashi).
    """
    # Tarabala: count from birth nakshatra to transit nakshatra
    diff_nak = (transit_nak_idx - birth_nak_idx) % 27 + 1
    tara_rem = diff_nak % 9
    if tara_rem == 0:
        tara_rem = 9
        
    tara_obj = TARABALA_TYPES[tara_rem - 1]
    
    # Chandrabala: count from birth rashi to transit moon rashi
    # 1, 3, 6, 7, 10, 11 are Auspicious (शुभ)
    # 2, 5, 9 are Medium (मध्यम)
    # 4, 8, 12 are Inauspicious (अनिष्ट - 4: कष्ट, 8: संकट, 12: हानि)
    diff_rashi = (transit_rashi_idx - birth_rashi_idx) % 12 + 1
    
    if diff_rashi in (1, 3, 6, 7, 10, 11):
        chandra_status = "शुभ चन्द्रबल (उत्तम)"
        chandra_desc = f"चन्द्रमा आपकी जन्म राशि से {diff_rashi}वें भाव में गोचर कर रहे हैं। मानसिक प्रसन्नता, विजय, सम्मान एवं कार्य सिद्धि होगी।"
        chandra_score = 3
        chandra_badge = "bg-green-100 text-green-800 border-green-300"
    elif diff_rashi in (2, 5, 9):
        chandra_status = "मध्यम चन्द्रबल"
        chandra_desc = f"चन्द्रमा आपकी जन्म राशि से {diff_rashi}वें भाव में हैं। दिन सामान्य रूप से अनुकूल रहेगा, विवेक से निर्णय लें।"
        chandra_score = 2
        chandra_badge = "bg-yellow-100 text-yellow-800 border-yellow-300"
    else: # 4, 8, 12
        chandra_status = "अनिष्ट चन्द्रबल (सावधानी रखें)"
        chandra_desc = f"चन्द्रमा आपकी जन्म राशि से {diff_rashi}वें भाव में हैं। व्यय, मानसिक तनाव अथवा विवाद की सम्भावना है। आज कोई जोखिम भरा निर्णय न लें।"
        chandra_score = 0
        chandra_badge = "bg-red-100 text-red-800 border-red-300"

    total_score = tara_obj["score"] + chandra_score
    if total_score >= 5:
        overall_verdict = "अत्यंत श्रेष्ठ दिन (सर्वकार्य सिद्धि)"
        overall_badge = "bg-emerald-600 text-white font-bold"
    elif total_score >= 3:
        overall_verdict = "सामान्य शुभ दिन (अनुकूल)"
        overall_badge = "bg-blue-600 text-white font-bold"
    else:
        overall_verdict = "सावधानीपूर्वक कार्य करने का दिन"
        overall_badge = "bg-amber-600 text-white font-bold"

    remedy = ""
    if tara_obj["score"] == 0 or chandra_score == 0:
        remedy = "💡 परिहार / उपाय: आज घर से निकलने से पूर्व भगवान शिव को जल अर्पित करें अथवा सफेद चन्दन लगाकर 'ॐ नमः शिवाय' का 11 बार जप करें। खीर या दूध का दान करें।"

    return {
        "tarabala": {
            "num": tara_rem,
            "name_hi": tara_obj["name_hi"],
            "name_en": tara_obj["name_en"],
            "nature": tara_obj["nature"],
            "desc": tara_obj["desc"],
            "badge": tara_obj["badge"],
            "is_shubh": tara_obj["score"] > 0
        },
        "chandrabala": {
            "house_num": diff_rashi,
            "status_hi": chandra_status,
            "desc": chandra_desc,
            "badge": chandra_badge,
            "is_shubh": chandra_score > 0
        },
        "overall_verdict": overall_verdict,
        "overall_badge": overall_badge,
        "remedy": remedy
    }
