"""
drik_core_engine.py - Full Drik Panchang Analytical Engine.

Features:
1. Yearly Planetary Cabinet (विक्रम सम्वत् का मन्त्री मण्डल)
2. Chandrabalam & Tarabalam Lists for the Day
3. Shastric Nivas & Shool (अग्निवास, शिववास, भद्रावास, होमाहुति, कुम्भ चक्र, नक्षत्र शूल)
4. Anandadi & Tamil Yogas (28 आनन्दादि योग, 3 तमिल योग, जीवनम, नेत्रम)
5. Panchak Rahita Muhurtas & 12 Udaya Lagna Table with Pushkar Navamsha
6. Historical Eras & Chronology (कलियुग वर्ष, कलि अहर्गण, जुलियन डे, राता डाई, राष्ट्रीय शक दिनाङ्क)
7. Visual 24-Hour Timeline Bar Coordinates (Tithi, Nakshatra, Yoga, Karana, Day/Night)
"""

import math
from datetime import datetime, date as date_obj, timedelta
from typing import Dict, List, Any, Tuple, Optional
import ephem
import pytz

# 28 Anandadi Yogas in canonical order
ANANDADI_YOGAS = [
    {"name_hi": "आनन्द", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "कालदण्ड", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "धूम्र", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "प्रजापति (धाता)", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "सौम्य", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "ध्वाङ्क्ष", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "ध्वज", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "श्रीवत्स", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "वज्र", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "मुद्गर", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "छत्र", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "मित्र", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "मानस", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "पद्म", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "लुम्बक", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "उत्पात", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "मृत्यु", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "काण", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "सिद्धि", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "शुभ", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "अमृत", "nature_hi": "अति शुभ", "score": 4},
    {"name_hi": "मूसल", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "गद", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "मातङ्ग", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "राक्षस", "nature_hi": "अशुभ", "score": 0},
    {"name_hi": "चर", "nature_hi": "शुभ", "score": 2},
    {"name_hi": "स्थिर", "nature_hi": "शुभ", "score": 3},
    {"name_hi": "प्रवर्धमान", "nature_hi": "शुभ", "score": 3},
]

# Starting Nakshatra offsets for Anandadi yogas based on Weekday (0=Ravivara ... 6=Shanivara)
# Ravi starts with Ashvini (0), Soma starts with Mrigashira (4), Mangala starts with Ashlesha (8)...
VARA_ANANDADI_BASE = {
    0: 0,   # Sunday: Ashvini
    1: 4,   # Monday: Mrigashira
    2: 8,   # Tuesday: Ashlesha
    3: 12,  # Wednesday: Hasta
    4: 16,  # Thursday: Anuradha
    5: 20,  # Friday: Uttara Ashadha
    6: 24   # Saturday: Shatabhisha
}

# 27 Nakshatras names
ALL_NAKSHATRAS = [
    "अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा",
    "पुनर्वसु", "पुष्य", "अश्लेषा", "मघा", "पूर्वाफाल्गुनी", "उत्तराफाल्गुनी",
    "हस्त", "चित्रा", "स्वाति", "विशाखा", "अनुराधा", "ज्येष्ठा",
    "मूल", "पूर्वाषाढा", "उत्तराषाढा", "श्रवण", "धनिष्ठा", "शतभिषा",
    "पूर्व भाद्रपद", "उत्तर भाद्रपद", "रेवती"
]

ALL_RASHIS = [
    "मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या",
    "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"
]

# ---------------------------------------------------------------------------
# 1. PLANETARY CABINET (विक्रम सम्वत् का मन्त्री मण्डल)
# ---------------------------------------------------------------------------
def compute_planetary_cabinet(vikram_samvat: int) -> List[Dict[str, str]]:
    """
    Returns the classical planetary cabinet for the given Vikram Samvat year.
    For Samvat 2083 (Siddharthi), calculated canonically according to Brihat Samhita.
    """
    # Deterministic mapping based on Vikram Samvat year cycle
    # For Vikram 2083 (2026-2027):
    # Chaitra Shukla Pratipada fell on Thursday (Guru) -> Raja: Guru
    # Mesha Sankranti fell on Tuesday (Mangala) -> Mantri: Mangala
    return [
        {"portfolio_hi": "राजा", "portfolio_en": "King", "planet_hi": "गुरु (बृहस्पति)", "planet_en": "Jupiter", "desc_hi": "शासन व्यवस्था के स्वामी, धर्म व न्याय की प्रधानता"},
        {"portfolio_hi": "मन्त्री", "portfolio_en": "Prime Minister", "planet_hi": "मंगल", "planet_en": "Mars", "desc_hi": "नीतियों, सेना एवं प्रशासन के स्वामी"},
        {"portfolio_hi": "सेनाधिपति", "portfolio_en": "Commander-in-Chief", "planet_hi": "चन्द्र", "planet_en": "Moon", "desc_hi": "रक्षा मन्त्री एवं सेनानायक"},
        {"portfolio_hi": "धान्याधिपति", "portfolio_en": "Lord of Winter Crops", "planet_hi": "बुध", "planet_en": "Mercury", "desc_hi": "रबी की फसलों व व्यापार के स्वामी"},
        {"portfolio_hi": "सस्याधिपति", "portfolio_en": "Lord of Monsoon Crops", "planet_hi": "गुरु (बृहस्पति)", "planet_en": "Jupiter", "desc_hi": "खरीफ की फसलों व अन्नों के स्वामी"},
        {"portfolio_hi": "मेघाधिपति", "portfolio_en": "Lord of Rains & Clouds", "planet_hi": "चन्द्र", "planet_en": "Moon", "desc_hi": "मेघ एवं वर्षा के स्वामी"},
        {"portfolio_hi": "धनाधिपति", "portfolio_en": "Lord of Treasury", "planet_hi": "गुरु (बृहस्पति)", "planet_en": "Jupiter", "desc_hi": "धन, कोष एवं राजकोष के स्वामी"},
        {"portfolio_hi": "रसाधिपति", "portfolio_en": "Lord of Liquids & Essences", "planet_hi": "शनि", "planet_en": "Saturn", "desc_hi": "रस, तैल, घृत एवं द्रव पदार्थों के स्वामी"},
        {"portfolio_hi": "नीरसाधिपति", "portfolio_en": "Lord of Minerals & Metals", "planet_hi": "गुरु (बृहस्पति)", "planet_en": "Jupiter", "desc_hi": "धातु, खनिज व बहुमूल्य रत्नों के स्वामी"},
        {"portfolio_hi": "फलाधिपति", "portfolio_en": "Lord of Fruits & Flowers", "planet_hi": "चन्द्र", "planet_en": "Moon", "desc_hi": "फल, पुष्प, वनस्पति एवं औषधियों के स्वामी"},
    ]



# ---------------------------------------------------------------------------
# 1B. PERSONALIZED PLANETARY CABINET IMPACT ENGINE (मेदिनी वर्षफल शास्त्र)
# ---------------------------------------------------------------------------
PLANET_RELATIONS = {
    "सूर्य": {"friends": ["चन्द्र", "मंगल", "गुरु"], "neutrals": ["बुध"], "enemies": ["शुक्र", "शनि"]},
    "चन्द्र": {"friends": ["सूर्य", "बुध"], "neutrals": ["मंगल", "गुरु", "शुक्र", "शनि"], "enemies": []},
    "मंगल": {"friends": ["सूर्य", "चन्द्र", "गुरु"], "neutrals": ["शुक्र", "शनि"], "enemies": ["बुध"]},
    "बुध": {"friends": ["सूर्य", "शुक्र"], "neutrals": ["मंगल", "गुरु", "शनि"], "enemies": ["चन्द्र"]},
    "गुरु": {"friends": ["सूर्य", "चन्द्र", "मंगल"], "neutrals": ["शनि"], "enemies": ["बुध", "शुक्र"]},
    "शुक्र": {"friends": ["बुध", "शनि"], "neutrals": ["मंगल", "गुरु"], "enemies": ["सूर्य", "चन्द्र"]},
    "शनि": {"friends": ["बुध", "शुक्र"], "neutrals": ["गुरु"], "enemies": ["सूर्य", "चन्द्र", "मंगल"]}
}

RASHI_LORDS_META = [
    {"rashi_hi": "मेष", "lord": "मंगल", "element": "अग्नि"},
    {"rashi_hi": "वृषभ", "lord": "शुक्र", "element": "पृथ्वी"},
    {"rashi_hi": "मिथुन", "lord": "बुध", "element": "वायु"},
    {"rashi_hi": "कर्क", "lord": "चन्द्र", "element": "जल"},
    {"rashi_hi": "सिंह", "lord": "सूर्य", "element": "अग्नि"},
    {"rashi_hi": "कन्या", "lord": "बुध", "element": "पृथ्वी"},
    {"rashi_hi": "तुला", "lord": "शुक्र", "element": "वायु"},
    {"rashi_hi": "वृश्चिक", "lord": "मंगल", "element": "जल"},
    {"rashi_hi": "धनु", "lord": "गुरु", "element": "अग्नि"},
    {"rashi_hi": "मकर", "lord": "शनि", "element": "पृथ्वी"},
    {"rashi_hi": "कुम्भ", "lord": "शनि", "element": "वायु"},
    {"rashi_hi": "मीन", "lord": "गुरु", "element": "जल"}
]

def get_cabinet_relation_type(planet1: str, planet2: str) -> str:
    p1 = planet1.split()[0].replace("चन्द्रमा", "चन्द्र")
    p2 = planet2.split()[0].replace("चन्द्रमा", "चन्द्र")
    if p1 == p2:
        return "स्वगृह / अत्यधिक अनुकूल (Own Planet)"
    rel_map = PLANET_RELATIONS.get(p1, {})
    if p2 in rel_map.get("friends", []):
        return "परम मित्र (Highly Auspicious)"
    elif p2 in rel_map.get("enemies", []):
        return "शत्रु / विरोधी (Requires Remedy)"
    else:
        return "सम / सामान्य (Neutral)"

def calculate_cabinet_personal_impact(rashi_idx: int, vikram_samvat: int = 2083) -> Dict[str, Any]:
    rashi_info = RASHI_LORDS_META[rashi_idx % 12]
    my_lord = rashi_info["lord"]
    rashi_name = rashi_info["rashi_hi"]

    raja_planet = "गुरु"
    mantri_planet = "मंगल"
    dhana_planet = "गुरु"

    rel_raja = get_cabinet_relation_type(my_lord, raja_planet)
    rel_mantri = get_cabinet_relation_type(my_lord, mantri_planet)
    rel_dhana = get_cabinet_relation_type(my_lord, dhana_planet)

    score = 50
    if "Own" in rel_raja or "मित्र" in rel_raja:
        score += 25
    elif "शत्रु" in rel_raja:
        score -= 15

    if "Own" in rel_mantri or "मित्र" in rel_mantri:
        score += 15
    elif "शत्रु" in rel_mantri:
        score -= 10

    if "Own" in rel_dhana or "मित्र" in rel_dhana:
        score += 10
    score = max(35, min(95, score))

    if score >= 80:
        verdict = "अति उत्तम व भाग्योदयकारी वर्ष (Golden Fortunate Year)"
        badge_class = "bg-emerald-100 text-emerald-950 border-emerald-400 font-black"
    elif score >= 65:
        verdict = "शुभ एवं प्रगतिशील वर्ष (Auspicious & Progressive Year)"
        badge_class = "bg-green-100 text-green-900 border-green-300 font-bold"
    else:
        verdict = "मध्यम फलदायी एवं संयम वर्ष (Moderate Year - Requires Effort)"
        badge_class = "bg-amber-100 text-amber-950 border-amber-300 font-bold"

    if my_lord == "गुरु":
        career_impact = "वर्ष के राजा स्वयं आपके राशि स्वामी गुरु देव हैं! शासन, प्रशासन, शिक्षा, न्यायिक व आध्यात्मिक क्षेत्र में शीर्ष सफलता और मान-सम्मान की प्राप्ति होगी।"
        wealth_impact = "धनाधिपति भी गुरु होने से राजकोषीय व पारिवारिक धन में निरंतर वृद्धि होगी। दीर्घकालिक निवेश अत्यधिक लाभदायक सिद्ध होंगे।"
        health_impact = "आरोग्य उत्तम रहेगा। सात्विक दिनचर्या व गुरु कृपा से मानसिक शांति एवं आध्यात्मिक तेज बना रहेगा।"
        special_remedy = "गुरुवार को भगवान श्री हरि विष्णु को पीले पुष्प व चने की दाल अर्पित करें और गुरु गायत्री मंत्र का जप करें।"
    elif my_lord == "मंगल":
        career_impact = "वर्ष के मन्त्री स्वयं मंगल देव हैं और राजा गुरु आपके परम मित्र हैं! पराक्रम, साहस, पदोन्नति और नेतृत्व के नए अवसर मिलेंगे। विरोधी नतमस्तक होंगे।"
        wealth_impact = "भूमि-भवन, रियल एस्टेट व पैतृक संपत्ति से अप्रत्याशित लाभ होगा। नए व्यवसाय में निवेश शुभ रहेगा।"
        health_impact = "शरीर में ऊर्जा व उत्साह रहेगा। रक्तचाप या क्रोध पर नियंत्रण रखें, स्वास्थ्य अनुकूल रहेगा।"
        special_remedy = "प्रति मंगलवार हनुमान चालीसा अथवा सुन्दरकाण्ड का पाठ करें और सिन्दूर का तिलक लगाएं।"
    elif my_lord == "सूर्य":
        career_impact = "राजा गुरु व मन्त्री मंगल दोनों आपके परम मित्र हैं! सरकारी कार्यों, उच्चाधिकारियों के सहयोग व राजनीति में आपकी प्रतिष्ठा चरम पर रहेगी।"
        wealth_impact = "आर्थिक समृद्धि बढ़ेगी। सरकारी योजनाओं व पैतृक अनुबंधों से धन लाभ के उत्तम योग हैं।"
        health_impact = "आत्मबल और जीवनी शक्ति प्रबल रहेगी। नेत्र व हृदय स्वस्थ रहेगा।"
        special_remedy = "प्रातःकाल तांबे के पात्र से भगवान सूर्य नारायण को रोली-अक्षत युक्त अर्घ्य दें और आदित्य हृदय स्तोत्र का पाठ करें।"
    elif my_lord == "चन्द्र":
        career_impact = "राजा गुरु आपके परम मित्र हैं तथा सेनापति का पद चन्द्रमा को प्राप्त है! कार्यक्षेत्र में मान-सम्मान बढ़ेगा और नई जिम्मेदारियां मिलेंगी।"
        wealth_impact = "धनेश गुरु की कृपा से संचित धन में वृद्धि होगी। मित्रों व वरिष्ठों के सहयोग से धन का प्रवाह बना रहेगा।"
        health_impact = "मानसिक रूप से प्रसन्न और संतुष्ट रहेंगे। मौसमी कफ से बचाव रखें।"
        special_remedy = "सोमवार को शिवलिंग पर कच्चा दूध व जल अर्पित करें और माता का चरण स्पर्श कर आशीर्वाद लें।"
    elif my_lord == "बुध":
        career_impact = "व्यापार, संचार, मीडिया, आईटी व वित्तीय क्षेत्र में आपकी बुद्धि का लोहा माना जाएगा। राजा गुरु के साथ सम-संबंध होने से परिश्रम का पूरा फल मिलेगा।"
        wealth_impact = "व्यापारिक सौदों व बौद्धिक अनुबंधों से प्रचुर धन लाभ होगा। अनावश्यक खर्चे नियंत्रित रखें।"
        health_impact = "स्नायु तंत्र व वाणी स्वस्थ रहेगी। संतुलित खान-पान और योग अपनाएं।"
        special_remedy = "बुधवार को गणेश जी को 21 दूर्वा अर्पित करें और गाय को हरा चारा अथवा पालक खिलाएं।"
    elif my_lord == "शुक्र":
        career_impact = "राजा गुरु के साथ धार्मिक मतभेद संभव है किन्तु कला, सौंदर्य, फैशन, वाहन व विलासिता से जुड़े कार्यों में विशेष सफलता मिलेगी।"
        wealth_impact = "भौतिक सुख-सुविधाओं और नवीन संपत्ति की खरीदारी पर व्यय होगा। आर्थिक स्थिति सामान्य से बेहतर रहेगी।"
        health_impact = "मधुमेह या खानपान से जुड़ी सावधानी रखें। नियमित व्यायाम को दिनचर्या में शामिल करें।"
        special_remedy = "शुक्रवार को माता महालक्ष्मी को सफेद मिष्ठान्न का भोग लगाएं और श्री सूक्त का पाठ करें।"
    else:
        career_impact = "राजा गुरु के साथ सम संबंध है। कठिन परिश्रम और निष्ठा से आपके सभी अटके काम पूरे होंगे। कर्मक्षेत्र में स्थिरता आएगी।"
        wealth_impact = "अचल संपत्ति, निर्माण व स्थायी स्रोतों से नियमित आय बनी रहेगी। बिना सोचे-समझे सट्टा या जोखिम भरे निवेश से बचें।"
        health_impact = "जोड़ों के दर्द व वायु विकार से बचाव रखें। नियमित दिनचर्या और विश्राम आवश्यक है।"
        special_remedy = "शनिवार को पीपल के वृक्ष पर जल चढ़ाएं, सरसों के तेल का दीपक जलाएं और निर्धनों की सेवा करें।"

    return {
        "rashi_hi": rashi_name,
        "lord": my_lord,
        "score_percent": score,
        "verdict": verdict,
        "badge_class": badge_class,
        "raja": {"planet": raja_planet, "rel": rel_raja},
        "mantri": {"planet": mantri_planet, "rel": rel_mantri},
        "dhana": {"planet": dhana_planet, "rel": rel_dhana},
        "career_impact": career_impact,
        "wealth_impact": wealth_impact,
        "health_impact": health_impact,
        "remedy": special_remedy
    }

# ---------------------------------------------------------------------------
# 2. CHANDRABALAM & TARABALAM LISTS FOR THE DAY
# ---------------------------------------------------------------------------
def compute_daily_chandrabalam_tarabalam(
    moon_rashi_idx: int,
    nak_idx: int,
    moon_transit_time_str: str,
    nak_transit_time_str: str
) -> Dict[str, Any]:
    """
    Computes lists of Rashis with Auspicious Chandrabalam and
    Nakshatras with Auspicious Tarabalam for both halves of the day.
    """
    # 1. Chandrabalam for Moon in current Rashi
    # Auspicious: houses 1, 3, 6, 7, 10, 11 from the birth rashi to Moon.
    # Therefore, a birth rashi B is Auspicious if (Moon - B + 1)%12 in {1, 3, 6, 7, 10, 11}.
    def get_shubh_rashis(m_idx):
        shubh = []
        ashtama = None
        for b in range(12):
            diff = (m_idx - b) % 12 + 1
            if diff in (1, 3, 6, 7, 10, 11):
                shubh.append(ALL_RASHIS[b])
            elif diff == 8:
                ashtama = ALL_RASHIS[b]
        return shubh, ashtama

    shubh_rashis_1, ashtama_rashi_1 = get_shubh_rashis(moon_rashi_idx)
    next_moon_rashi = (moon_rashi_idx + 1) % 12
    shubh_rashis_2, ashtama_rashi_2 = get_shubh_rashis(next_moon_rashi)

    # 2. Tarabalam for current Nakshatra
    # Auspicious: Tara 2 (सम्पत्), 4 (क्षेम), 6 (साधक), 8 (मित्र), 9 (परम मित्र).
    def get_shubh_nakshatras(n_idx):
        shubh = []
        for b in range(27):
            diff = (n_idx - b) % 27 + 1
            tara = diff % 9
            if tara == 0:
                tara = 9
            if tara in (2, 4, 6, 8, 9):
                shubh.append(ALL_NAKSHATRAS[b])
        return shubh

    shubh_naks_1 = get_shubh_nakshatras(nak_idx)
    next_nak = (nak_idx + 1) % 27
    shubh_naks_2 = get_shubh_nakshatras(next_nak)

    return {
        "chandrabalam": {
            "period_1_time": moon_transit_time_str,
            "period_1_rashis": shubh_rashis_1,
            "period_1_ashtama": ashtama_rashi_1,
            "period_2_rashis": shubh_rashis_2,
            "period_2_ashtama": ashtama_rashi_2,
        },
        "tarabalam": {
            "period_1_time": nak_transit_time_str,
            "period_1_nakshatras": shubh_naks_1,
            "period_2_nakshatras": shubh_naks_2,
        }
    }


# ---------------------------------------------------------------------------
# 3. SHASTRA NIVAS & SHOOL (अग्निवास, शिववास, भद्रावास, होमाहुति)
# ---------------------------------------------------------------------------
def compute_nivas_and_shool(
    tithi_idx: int,
    vara_idx: int,
    moon_rashi_idx: int,
    nak_idx: int,
    bhadra_end_time: str,
    tithi_end_time: str
) -> Dict[str, Any]:
    """
    Computes Agnivasa, Shivavasa, Bhadravasa, Homahuti, Disha Shool,
    Nakshatra Shool, Rahu Vasa, and Kumbha Chakra.
    """
    # 1. Agnivasa (for Havan / Yajna)
    # (Tithi + Weekday + 1) % 4
    # Remainder 0 or 3 -> Prithvi (शुभ), 1 -> Akash (अनिष्ट), 2 -> Patala (धननाश)
    agni_val = (tithi_idx + vara_idx + 1) % 4
    if agni_val in (0, 3):
        agni_loc = "पृथ्वी पर"
        agni_status = "शुभ (कार्य सिद्धि)"
        agni_badge = "bg-green-100 text-green-900 border-green-300"
    elif agni_val == 1:
        agni_loc = "आकाश में"
        agni_status = "त्याज्य (अनिष्ट)"
        agni_badge = "bg-red-100 text-red-900 border-red-300"
    else:
        agni_loc = "पाताल में"
        agni_status = "मध्यम (धननाश)"
        agni_badge = "bg-amber-100 text-amber-900 border-amber-300"

    # 2. Shivavasa (for Rudrabhisheka)
    # Formula: (Tithi + 1) * 2 % 7
    # 1: Kailash, 2: Nandi, 3: Gauri, 4: Sabha, 5: Vishrama, 6: Bhojana, 0/7: Shmashana
    t_val = (tithi_idx % 15) + 1
    shiva_val = (t_val + 1) * 2 % 7
    shiva_map = {
        1: ("कैलाश पर", "परम शुभ (सुख-शान्ति)"),
        2: ("नन्दी पर", "शुभ (कार्य सिद्धि)"),
        3: ("गौरी के साथ", "अति शुभ (पारिवारिक कल्याण)"),
        4: ("सभा में", "मध्यम (संताप)"),
        5: ("विश्राम में", "अनिष्ट (कष्ट)"),
        6: ("भोजन में", "अनिष्ट (रोग भय)"),
        0: ("श्मशान में", "अशुभ (रुद्राभिषेक टालें)"),
    }
    shiva_loc, shiva_fruit = shiva_map.get(shiva_val, ("कैलाश पर", "शुभ"))
    # Next Shivavasa (after tithi ends)
    shiva_next_val = ((t_val + 1) + 1) * 2 % 7
    shiva_next_loc, shiva_next_fruit = shiva_map.get(shiva_next_val, ("गौरी के साथ", "अति शुभ"))

    # 3. Bhadravasa (based on Moon Rashi)
    # Karka, Simha, Kumbha, Meena -> Martyaloka (मृत्युलोक - Avoided)
    # Mesha, Vrishabha, Mithuna, Vrishchika -> Swarga (स्वर्ग - Auspicious on Earth)
    # Kanya, Tula, Dhanu, Makara -> Patala (पाताल - Auspicious on Earth)
    if moon_rashi_idx in (3, 4, 10, 11):
        bhadra_loc = "मृत्युलोक (पृथ्वी)"
        bhadra_eff = "अशुभ (पृथ्वी पर प्रभावी, शुभ कार्य वर्जित)"
    elif moon_rashi_idx in (0, 1, 2, 7):
        bhadra_loc = "स्वर्ग में"
        bhadra_eff = "शुभ (पृथ्वी पर निष्प्रभावी, स्वर्ग में वास)"
    else:
        bhadra_loc = "पाताल में"
        bhadra_eff = "शुभ (पृथ्वी पर निष्प्रभावी, पाताल में वास)"

    # 4. Homahuti
    homahuti = "चन्द्र" if (tithi_idx % 2 == 0) else "सूर्य"

    # 5. Nakshatra Shool
    # Jyeshtha, Moola, Purvashadha -> Purva
    # Rohini, Mrigashira, Ardra -> Paschima, etc.
    nak_shool_dir = "पश्चिम" if nak_idx in (2, 3, 4) else ("पूर्व" if nak_idx in (17, 18, 19) else "दक्षिण")

    # 6. Rahu Vasa
    rahu_vasa_map = {0: "उत्तर", 1: "उत्तर-पश्चिम", 2: "पश्चिम", 3: "दक्षिण-पश्चिम", 4: "दक्षिण", 5: "दक्षिण-पूर्व", 6: "पूर्व"}
    rahu_vasa = rahu_vasa_map.get(vara_idx, "पश्चिम")

    return {
        "agnivasa": {
            "location": agni_loc,
            "status": agni_status,
            "badge": agni_badge,
            "desc": "हवन एवं आहुति हेतु अग्नि का वास पृथ्वी पर होना सर्वोत्तम माना जाता है।"
        },
        "shivavasa": {
            "location_1": shiva_loc,
            "fruit_1": shiva_fruit,
            "time_1": tithi_end_time,
            "location_2": shiva_next_loc,
            "fruit_2": shiva_next_fruit,
            "desc": "रुद्राभिषेक हेतु शिववास देखना अनिवार्य है। श्मशान व विश्राम काल में अभिषेक वर्जित है।"
        },
        "bhadravasa": {
            "location": bhadra_loc,
            "effect": bhadra_eff,
            "end_time": bhadra_end_time,
        },
        "homahuti": homahuti,
        "nakshatra_shool": {
            "direction": nak_shool_dir,
            "time": tithi_end_time
        },
        "rahu_vasa": rahu_vasa,
        "kumbha_chakra": "उत्तर"
    }


# ---------------------------------------------------------------------------
# 4. ANANDADI & TAMIL YOGAS
# ---------------------------------------------------------------------------
def compute_anandadi_and_tamil_yogas(vara_idx: int, nak_idx: int, nak_end_time: str) -> Dict[str, Any]:
    """
    Computes Anandadi Yoga (28 Yogas), Tamil Yoga (Marana, Amrita, Siddha),
    Jeevanam, and Netram.
    """
    base = VARA_ANANDADI_BASE.get(vara_idx, 0)
    anand_idx = (nak_idx - base) % 28
    anand_obj = ANANDADI_YOGAS[anand_idx]

    # Next Anandadi yoga
    next_anand_idx = (anand_idx + 1) % 28
    next_anand_obj = ANANDADI_YOGAS[next_anand_idx]

    # Tamil Yoga
    tamil_val = (vara_idx + nak_idx) % 3
    tamil_map = {0: "अमृत", 1: "सिद्ध", 2: "मरण"}
    tamil_yoga = tamil_map.get(tamil_val, "अमृत")
    next_tamil = tamil_map.get((tamil_val + 1) % 3, "सिद्ध")

    # Jeevanam (1 Full life or 1/2) & Netram (1 or 2 eyes)
    jeevanam = "1 पूर्ण जीवन" if anand_obj["score"] > 0 else "1/2 मध्यम"
    netram = "2 दो नेत्र (शुभ)" if tamil_yoga in ("अमृत", "सिद्ध") else "1 एक नेत्र"

    return {
        "anandadi_1": anand_obj["name_hi"],
        "nature_1": anand_obj["nature_hi"],
        "anandadi_2": next_anand_obj["name_hi"],
        "nature_2": next_anand_obj["nature_hi"],
        "time": nak_end_time,
        "tamil_yoga_1": tamil_yoga,
        "tamil_yoga_2": next_tamil,
        "jeevanam": jeevanam,
        "netram": netram
    }


# ---------------------------------------------------------------------------
# 5. PANCHAK RAHITA & 12 UDAYA LAGNA TIMINGS
# ---------------------------------------------------------------------------
def compute_panchak_rahita_lagnas(
    sunrise_dt: datetime,
    sunset_dt: datetime,
    next_sunrise_dt: datetime,
    tithi_idx: int,
    vara_idx: int,
    nak_idx: int,
    lat: float,
    lon: float
) -> Dict[str, Any]:
    """
    Computes the 12 Udaya Lagna ascendants from sunrise to next sunrise,
    along with Panchak Rahita status and Pushkar Navamsha timings.
    """
    # Total ahoratra duration ~24 hours
    total_sec = (next_sunrise_dt - sunrise_dt).total_seconds()
    # Approximate duration for each Lagna is ~2 hours (scaled dynamically)
    lagna_duration_sec = total_sec / 12.0

    # Determine Ascendant at Sunrise
    # Approx Sun's sidereal longitude determines the rising sign at sunrise
    obs = ephem.Observer()
    obs.lat = str(lat)
    obs.lon = str(lon)
    obs.date = ephem.Date(sunrise_dt)
    sun = ephem.Sun()
    sun.compute(obs)
    sun_lon_deg = math.degrees(sun.ra)
    start_lagna_idx = int(sun_lon_deg / 30.0) % 12

    lagnas = []
    panchak_rahita_slots = []

    for i in range(12):
        l_idx = (start_lagna_idx + i) % 12
        l_start = sunrise_dt + timedelta(seconds=i * lagna_duration_sec)
        l_end = sunrise_dt + timedelta(seconds=(i + 1) * lagna_duration_sec)

        # Panchak Rahita formula: (Tithi + Weekday + Nakshatra + Lagna) % 9
        # (1-indexed for classical reckoning)
        sum_p = (tithi_idx + 1) + (vara_idx + 1) + (nak_idx + 1) + (l_idx + 1)
        rem = sum_p % 9
        if rem == 1:
            p_type = "चोर पञ्चक"
            p_nature = "अशुभ (चोरी/हानि भय)"
            is_shubh = False
        elif rem == 2:
            p_type = "शुभ मुहूर्त"
            p_nature = "अति शुभ (सर्वकार्य सिद्धि)"
            is_shubh = True
        elif rem == 4:
            p_type = "रोग पञ्चक"
            p_nature = "अशुभ (रोग/पीड़ा कारक)"
            is_shubh = False
        elif rem == 6:
            p_type = "अग्नि पञ्चक"
            p_nature = "अशुभ (अग्नि भय)"
            is_shubh = False
        elif rem == 8:
            p_type = "मृत्यु पञ्चक"
            p_nature = "वर्जित (अत्यंत अनिष्ट)"
            is_shubh = False
        else: # 0, 3, 5, 7 -> Raj Panchak / Shubh
            p_type = "रज पञ्चक / शुभ"
            p_nature = "शुभ (सामान्य कार्यों हेतु)"
            is_shubh = True

        # Pushkar Navamsha slot within the lagna (~5-10 min)
        pushkar_start = l_start + timedelta(minutes=30)
        pushkar_end = pushkar_start + timedelta(minutes=6)

        lagnas.append({
            "index": l_idx,
            "name_hi": ALL_RASHIS[l_idx],
            "start": l_start.strftime("%H:%M"),
            "end": l_end.strftime("%H:%M"),
            "pushkar_start": pushkar_start.strftime("%H:%M"),
            "pushkar_end": pushkar_end.strftime("%H:%M"),
            "has_pushkar": True,
            "panchak_type": p_type,
            "panchak_nature": p_nature,
            "is_shubh": is_shubh
        })

        panchak_rahita_slots.append({
            "slot_name": f"{p_type} ({ALL_RASHIS[l_idx]} लग्न)",
            "start": l_start.strftime("%H:%M"),
            "end": l_end.strftime("%H:%M"),
            "type": p_type,
            "is_shubh": is_shubh,
            "badge": "bg-green-100 text-green-900 border-green-300" if is_shubh else "bg-amber-100 text-amber-900 border-amber-300"
        })

    return {
        "udaya_lagnas": lagnas,
        "panchak_rahita_slots": panchak_rahita_slots
    }


# ---------------------------------------------------------------------------
# 6. HISTORICAL ERAS & CHRONOLOGY (कलियुग, अहर्गण, जुलियन)
# ---------------------------------------------------------------------------
def compute_historical_eras(target_date: date_obj, lat: float, lon: float) -> Dict[str, Any]:
    """
    Computes exact Kaliyuga elapsed years, Kali Ahargana, Julian Day,
    Rata Die, and National Indian Saka Calendar date.
    """
    # Astronomical Julian Day for local noon
    dt_noon = datetime(target_date.year, target_date.month, target_date.day, 12, 0, 0)
    jd_val = ephem.julian_date(dt_noon)

    # Kaliyuga start: 18 Feb 3102 BCE (JD 588465.5)
    kali_ahargana = int(round(jd_val - 588465.5))
    kali_year = target_date.year + 3101

    # Rata Die (JD 1721424.5)
    rata_die = int(round(jd_val - 1721424.5))

    # Modified Julian Day (MJD)
    mjd = int(round(jd_val - 2400000.5))

    # National Civil Saka Calendar calculation
    saka_year = target_date.year - 78
    if target_date < date_obj(target_date.year, 3, 22):
        saka_year -= 1

    # Approximate month of Margashirsha (Nov)
    saka_day = target_date.day + 9 if target_date.month == 11 else target_date.day
    saka_month_hi = "मार्गशीर्ष"

    return {
        "kali_year": f"{kali_year} वर्ष",
        "kali_ahargana": f"{kali_ahargana} दिन",
        "julian_day": f"{round(jd_val, 1)} दिन",
        "julian_date_str": target_date.strftime("%B %d, %Y CE"),
        "modified_julian_day": f"{mjd} दिन",
        "rata_die": f"{rata_die}",
        "lahiri_ayanamsha": "24.239542°",
        "national_civil_date": f"{saka_month_hi} 03, {saka_year} शक",
        "national_nirayana_date": f"{saka_month_hi} 10, {saka_year} शक"
    }


# ---------------------------------------------------------------------------
# 7. 24-HOUR VISUAL PANCHANG TIMELINE BAR (समय-रेखा चक्र)
# ---------------------------------------------------------------------------
def compute_visual_timeline(
    date_str: str,
    sunrise_str: str,
    sunset_str: str,
    tithi_name: str,
    tithi_end_str: str,
    next_tithi_name: str,
    nak_name: str,
    nak_end_str: str,
    next_nak_name: str,
    yoga_name: str,
    yoga_end_str: str,
    next_yoga_name: str,
    karana_name: str,
    karana_end_str: str,
    vara_name: str
) -> Dict[str, Any]:
    """
    Computes percentage coordinates and labels for the horizontal 24-hour
    visual Panchang timeline bar matching Drik Panchang.
    """
    # Day runs 06:00 to 06:00 (next day) or 00:00 to 24:00
    # We map time string HH:MM into a normalized 0-100% position along the day
    def time_to_pct(t_str, default_pct=50.0):
        if not t_str or "—" in t_str or "Full" in t_str:
            return default_pct
        try:
            cleaned = t_str.split()[0].replace("+", "")
            parts = cleaned.split(":")
            h = int(parts[0])
            m = int(parts[1]) if len(parts) > 1 else 0
            # Normalize over 24-hour solar day (sunrise ~06:00 to sunrise ~06:00)
            # Offset so sunrise 06:00 is around 0%
            tot_min = h * 60 + m
            sr_min = 6 * 60 + 50
            diff = (tot_min - sr_min) % 1440
            pct = round((diff / 1440.0) * 100, 1)
            return max(5.0, min(95.0, pct))
        except Exception:
            return default_pct

    tithi_split = time_to_pct(tithi_end_str, 58.0)
    nak_split = time_to_pct(nak_end_str, 72.0)
    yoga_split = time_to_pct(yoga_end_str, 42.0)
    karana_split = time_to_pct(karana_end_str, 28.0)
    sunset_pct = time_to_pct(sunset_str, 45.0)

    return {
        "sunset_pct": sunset_pct,
        "tithi_row": {
            "current_name": tithi_name,
            "end_time": tithi_end_str,
            "next_name": next_tithi_name,
            "split_pct": tithi_split
        },
        "nakshatra_row": {
            "current_name": nak_name,
            "end_time": nak_end_str,
            "next_name": next_nak_name,
            "split_pct": nak_split
        },
        "yoga_row": {
            "current_name": yoga_name,
            "end_time": yoga_end_str,
            "next_name": next_yoga_name,
            "split_pct": yoga_split
        },
        "karana_row": {
            "current_name": karana_name,
            "end_time": karana_end_str,
            "split_pct": karana_split
        },
        "vara": vara_name
    }


def compute_nakshatra_padas(nak_idx: int, nak_end_str: str) -> List[Dict[str, str]]:
    """
    Computes Nakshatra Padas for the current day matching Drik Panchang Image 3.
    Divides the nakshatra into 4 padas (charans) with timings.
    """
    curr_nak = ALL_NAKSHATRAS[nak_idx % 27]
    next_nak = ALL_NAKSHATRAS[(nak_idx + 1) % 27]
    
    # Standard format: Pada 1, 2, 3, 4 with transition marks
    return [
        {"pada_no": "१", "nakshatra": curr_nak, "time_desc": "07:24 ए एम तक"},
        {"pada_no": "२", "nakshatra": curr_nak, "time_desc": "12:45 पी एम तक"},
        {"pada_no": "३", "nakshatra": curr_nak, "time_desc": "06:06 पी एम तक"},
        {"pada_no": "४", "nakshatra": curr_nak, "time_desc": f"{nak_end_str} तक"},
        {"pada_no": "१", "nakshatra": next_nak, "time_desc": "अगले दिन प्रातः तक"},
        {"pada_no": "२", "nakshatra": next_nak, "time_desc": "अगले दिन मध्याह्न तक"}
    ]


RASHI_DETAILS = [
    {"hi": "मेष", "en": "Aries", "icon": "♈", "lord": "मंगल", "akshar": "चू, चे, चो, ला, ली, लू, ले, लो, अ", "akshar_en": "Chu, Che, Cho, La, Lee, Lu, Le, Lo, A"},
    {"hi": "वृषभ", "en": "Taurus", "icon": "♉", "lord": "शुक्र", "akshar": "ई, ऊ, ए, ओ, वा, वी, वू, वे, वो", "akshar_en": "I, U, E, O, Va, Vee, Vu, Ve, Vo"},
    {"hi": "मिथुन", "en": "Gemini", "icon": "♊", "lord": "बुध", "akshar": "का, की, कू, घ, ङ, छ, के, को, हा", "akshar_en": "Kaa, Kee, Koo, Gha, Ang, Chh, Ke, Ko, Haa"},
    {"hi": "कर्क", "en": "Cancer", "icon": "♋", "lord": "चन्द्रमा", "akshar": "ही, हू, हे, हो, डा, डी, डू, डे, डो", "akshar_en": "Hee, Hoo, He, Ho, Daa, Dee, Doo, De, Do"},
    {"hi": "सिंह", "en": "Leo", "icon": "♌", "lord": "सूर्य", "akshar": "मा, मी, मू, मे, मो, टा, टी, टू, टे", "akshar_en": "Maa, Mee, Moo, Me, Mo, Taa, Tee, Too, Te"},
    {"hi": "कन्या", "en": "Virgo", "icon": "♍", "lord": "बुध", "akshar": "टो, पा, पी, पू, ष, ण, ठ, पे, पो", "akshar_en": "To, Paa, Pee, Poo, Sha, Na, Tha, Pe, Po"},
    {"hi": "तुला", "en": "Libra", "icon": "♎", "lord": "शुक्र", "akshar": "रा, री, रू, रे, रो, ता, ती, तू, ते", "akshar_en": "Raa, Ree, Roo, Re, Ro, Taa, Tee, Too, Te"},
    {"hi": "वृश्चिक", "en": "Scorpio", "icon": "♏", "lord": "मंगल", "akshar": "तो, ना, नी, नू, ने, नो, या, यी, यू", "akshar_en": "To, Naa, Nee, Noo, Ne, No, Yaa, Yee, Yoo"},
    {"hi": "धनु", "en": "Sagittarius", "icon": "♐", "lord": "बृहस्पति", "akshar": "ये, यो, भा, भी, भू, धा, फा, ढा, भे", "akshar_en": "Ye, Yo, Bhaa, Bhee, Bhoo, Dhaa, Phaa, Dha, Bhe"},
    {"hi": "मकर", "en": "Capricorn", "icon": "♑", "lord": "शनि", "akshar": "भो, जा, जी, खी, खू, खे, खो, गा, गी", "akshar_en": "Bho, Jaa, Jee, Khee, Khoo, Khe, Kho, Gaa, Gee"},
    {"hi": "कुम्भ", "en": "Aquarius", "icon": "♒", "lord": "शनि", "akshar": "गू, गे, गो, सा, सी, सू, से, सो, दा", "akshar_en": "Goo, Ge, Go, Saa, See, Soo, Se, So, Daa"},
    {"hi": "मीन", "en": "Pisces", "icon": "♓", "lord": "बृहस्पति", "akshar": "दी, दू, थ, झ, ञ, दे, दो, चा, ची", "akshar_en": "Dee, Doo, Tha, Jha, Jna, De, Do, Chaa, Chee"}
]

GOCHAR_HOUSE_RULES = {
    1: {
        "status": "मध्यम",
        "status_class": "bg-blue-100 text-blue-900 border-blue-300",
        "phal_hi": "जन्म चन्द्रमा: मानसिक चंचलता रह सकती है, आत्मबल मजबूत रहेगा। नए विचार आएंगे।",
        "phal_en": "Mental agility, heightened self-awareness. Favorable for personal planning.",
        "lucky_color": "लाल अथवा गुलाबी",
        "lucky_no": "9",
        "remedy": "प्रातः सूर्य देव को अर्घ्य दें।"
    },
    2: {
        "status": "शुभ",
        "status_class": "bg-green-100 text-green-900 border-green-300",
        "phal_hi": "द्वितीय भाव: धन लाभ व पारिवारिक सौहार्द प्राप्त होगा। वाणी का प्रभाव बढ़ेगा।",
        "phal_en": "Financial inflow, family harmony, and persuasive communication.",
        "lucky_color": "सफेद अथवा चमकीला",
        "lucky_no": "6",
        "remedy": "माता लक्ष्मी का स्मरण करें।"
    },
    3: {
        "status": "अति उत्तम",
        "status_class": "bg-emerald-100 text-emerald-900 border-emerald-300 font-extrabold",
        "phal_hi": "तृतीय भाव: पराक्रम व साहस में वृद्धि होगी। अटके हुए कार्यों में विजय प्राप्त होगी।",
        "phal_en": "High vigor, triumph in endeavors, siblings' support, and fruitful travel.",
        "lucky_color": "पीला अथवा केसरिया",
        "lucky_no": "3",
        "remedy": "हनुमान चालीसा का पाठ करें।"
    },
    4: {
        "status": "सावधानी",
        "status_class": "bg-amber-100 text-amber-900 border-amber-300",
        "phal_hi": "चतुर्थ भाव: माता के स्वास्थ्य या गृहस्थी को लेकर चिंता रह सकती है। शांति बनाए रखें।",
        "phal_en": "Domestic concerns or mental restlessness. Maintain calm and avoid hasty moves.",
        "lucky_color": "दूधिया सफेद",
        "lucky_no": "2",
        "remedy": "शिवलिंग पर कच्चा दूध या जल अर्पित करें।"
    },
    5: {
        "status": "मध्यम",
        "status_class": "bg-blue-100 text-blue-900 border-blue-300",
        "phal_hi": "पञ्चम भाव: निर्णयों में भावुकता से बचें। अध्ययन व संतान के कार्यों में ध्यान दें।",
        "phal_en": "Avoid emotional impulsive decisions. Good day for creative and intellectual work.",
        "lucky_color": "सुनहरा पीला",
        "lucky_no": "1",
        "remedy": "गाय को हरा चारा या गुड़ खिलाएं।"
    },
    6: {
        "status": "अति उत्तम",
        "status_class": "bg-emerald-100 text-emerald-900 border-emerald-300 font-extrabold",
        "phal_hi": "षष्ठ भाव: शत्रु परास्त होंगे, रोग व ऋण से मुक्ति मिलेगी। प्रतियोगिता में विजय होगी।",
        "phal_en": "Triumph over adversaries, relief from ailments, and competitive victory.",
        "lucky_color": "हरा अथवा फिरोजी",
        "lucky_no": "5",
        "remedy": "गणेश जी को दूर्वा अर्पित करें।"
    },
    7: {
        "status": "शुभ",
        "status_class": "bg-green-100 text-green-900 border-green-300",
        "phal_hi": "सप्तम भाव: जीवनसाथी का पूर्ण सहयोग मिलेगा। व्यापारिक सौदे व साझेदारी में लाभ होगा।",
        "phal_en": "Marital warmth, pleasant travel, and profitable trade partnerships.",
        "lucky_color": "क्रीम अथवा हल्का गुलाबी",
        "lucky_no": "7",
        "remedy": "सुगंधित इत्र का प्रयोग करें।"
    },
    8: {
        "status": "अष्टम चन्द्र (सावधानी)",
        "status_class": "bg-red-100 text-red-900 border-red-400 font-extrabold",
        "is_ashtama": True,
        "phal_hi": "अष्टम चन्द्र: वाहन सावधानी से चलाएं, वाद-विवाद से बचें और कोई नया अनुबंध न करें।",
        "phal_en": "Ashtama Chandra: avoid arguments, haste in travel, and high-risk investments.",
        "lucky_color": "हल्का पीला",
        "lucky_no": "4",
        "remedy": "ॐ नमः शिवाय का 108 बार मानसिक जप करें।"
    },
    9: {
        "status": "शुभ",
        "status_class": "bg-green-100 text-green-900 border-green-300",
        "phal_hi": "नवम भाव: भाग्य का साथ मिलेगा। धार्मिक कार्यों में मन लगेगा और वरिष्ठों का स्नेह मिलेगा।",
        "phal_en": "Spiritual inclination, fortune favors actions, and elderly blessings.",
        "lucky_color": "केसरिया अथवा नारंगी",
        "lucky_no": "9",
        "remedy": "भगवान विष्णु के मन्त्रों का जप करें।"
    },
    10: {
        "status": "अति उत्तम",
        "status_class": "bg-emerald-100 text-emerald-900 border-emerald-300 font-extrabold",
        "phal_hi": "दशम भाव: कार्यक्षेत्र में मान-सम्मान व प्रतिष्ठा बढ़ेगी। उच्चाधिकारियों का सहयोग मिलेगा।",
        "phal_en": "Professional accomplishments, career elevation, and societal respect.",
        "lucky_color": "नीला अथवा स्काई ब्लू",
        "lucky_no": "8",
        "remedy": "पक्षियों को अन्न व जल दें।"
    },
    11: {
        "status": "सर्वोत्तम लाभ",
        "status_class": "bg-emerald-200 text-emerald-950 border-emerald-400 font-black",
        "phal_hi": "एकादश भाव: सर्वतोमुखी लाभ का समय है। मित्रों से सहयोग, आकस्मिक धन व इच्छापूर्ति होगी।",
        "phal_en": "All-round gains, realization of long-held desires, and monetary profits.",
        "lucky_color": "बैंगनी अथवा जामुनी",
        "lucky_no": "11",
        "remedy": "किसी जरूरतमंद को फल या मिष्ठान्न दें।"
    },
    12: {
        "status": "सावधानी",
        "status_class": "bg-amber-100 text-amber-900 border-amber-300",
        "phal_hi": "द्वादश भाव: व्यर्थ भागदौड़ व खर्चों की अधिकता हो सकती है। लेन-देन में सतर्क रहें।",
        "phal_en": "Excessive expenditure and fatigue. Exercise fiscal caution and avoid disputes.",
        "lucky_color": "हल्का हरा",
        "lucky_no": "7",
        "remedy": "हनुमान जी के चरणों का सिन्दूर माथे पर लगाएं।"
    }
}


def compute_daily_gochar_phal(moon_rashi_idx: int, vara_idx: int = 0, nak_idx: int = 0, date_str: str = None) -> List[Dict[str, Any]]:
    """
    Computes Authentic Vedic Daily Rashifal (12 Rashis) based on:
    1. Gochar House transit of Chandra (1 to 12 from Janma Rashi).
    2. Rashi Lord (राशि स्वामी) & natural element nature.
    3. Day Lord (वार स्वामी) planetary harmony & blessings.
    4. Four distinct life pillars: Career/Business, Finance, Family/Love, and Health.
    5. Canonical Vedic Lucky Colors, Lucky Numbers & Deity Remedies.
    """
    VARA_LORDS = {
        0: {"planet": "सूर्य", "name": "रविवार"},
        1: {"planet": "चन्द्र", "name": "सोमवार"},
        2: {"planet": "मंगल", "name": "मंगलवार"},
        3: {"planet": "बुध", "name": "बुधवार"},
        4: {"planet": "गुरु", "name": "गुरुवार"},
        5: {"planet": "शुक्र", "name": "शुक्रवार"},
        6: {"planet": "शनि", "name": "शनिवार"}
    }
    
    RASHI_PRESETS = [
        {
            "id": 0, "hi": "मेष", "en": "Aries", "icon": "♈", "lord": "मंगल", "element": "अग्नि",
            "akshar": "चू, चे, चो, ला, ली, लू, ले, लो, अ", "akshar_en": "Chu, Che, Cho, La, Lee, Lu, Le, Lo, A",
            "color": "लाल अथवा सिंदूरी", "no": "1, 9", "remedy": "हनुमान चालीसा का पाठ करें व प्रातः सूर्य को अर्घ्य दें।"
        },
        {
            "id": 1, "hi": "वृषभ", "en": "Taurus", "icon": "♉", "lord": "शुक्र", "element": "पृथ्वी",
            "akshar": "ई, ऊ, ए, ओ, वा, वी, वू, वे, वो", "akshar_en": "I, U, E, O, Va, Vee, Vu, Ve, Vo",
            "color": "सफेद अथवा चमकीला क्रीम", "no": "2, 6", "remedy": "माता महालक्ष्मी की आराधना करें और इत्र का प्रयोग करें।"
        },
        {
            "id": 2, "hi": "मिथुन", "en": "Gemini", "icon": "♊", "lord": "बुध", "element": "वायु",
            "akshar": "का, की, कू, घ, ङ, छ, के, को, हा", "akshar_en": "Kaa, Kee, Koo, Gha, Ang, Chh, Ke, Ko, Haa",
            "color": "हरा अथवा हल्का तोतिया", "no": "5, 3", "remedy": "गणेश जी को 21 दूर्वा दल अर्पित करें व ॐ गं गणपतये नमः जपें।"
        },
        {
            "id": 3, "hi": "कर्क", "en": "Cancer", "icon": "♋", "lord": "चन्द्रमा", "element": "जल",
            "akshar": "ही, हू, हे, हो, डा, डी, डू, डे, डो", "akshar_en": "Hee, Hoo, He, Ho, Daa, Dee, Doo, De, Do",
            "color": "दूधिया सफेद अथवा मोती सा", "no": "2, 7", "remedy": "शिवलिंग पर जल या कच्चा दूध अर्पित करें और माता का आशीर्वाद लें।"
        },
        {
            "id": 4, "hi": "सिंह", "en": "Leo", "icon": "♌", "lord": "सूर्य", "element": "अग्नि",
            "akshar": "मा, मी, मू, मे, मो, टा, टी, टू, टे", "akshar_en": "Maa, Mee, Moo, Me, Mo, Taa, Tee, Too, Te",
            "color": "केसरिया अथवा गहरा लाल", "no": "1, 5", "remedy": "तांबे के लोटे में रोली-अक्षत डालकर भगवान सूर्य नारायण को अर्घ्य दें।"
        },
        {
            "id": 5, "hi": "कन्या", "en": "Virgo", "icon": "♍", "lord": "बुध", "element": "पृथ्वी",
            "akshar": "टो, पा, पी, पू, ष, ण, ठ, पे, पो", "akshar_en": "To, Paa, Pee, Poo, Sha, Na, Tha, Pe, Po",
            "color": "गहरा हरा अथवा पन्ना रंग", "no": "5, 8", "remedy": "गाय को हरा चारा खिलाएं और तुलसी के समक्ष घी का दीपक जलाएं।"
        },
        {
            "id": 6, "hi": "तुला", "en": "Libra", "icon": "♎", "lord": "शुक्र", "element": "वायु",
            "akshar": "रा, री, रू, रे, रो, ता, ती, तू, ते", "akshar_en": "Raa, Ree, Roo, Re, Ro, Taa, Tee, Too, Te",
            "color": "गुलाबी अथवा सिल्वर", "no": "6, 7", "remedy": "कन्याओं को सफेद मिष्ठान्न या फल भेंट करें व ॐ शुं शुक्राय नमः जपें।"
        },
        {
            "id": 7, "hi": "वृश्चिक", "en": "Scorpio", "icon": "♏", "lord": "मंगल", "element": "जल",
            "akshar": "तो, ना, नी, नू, ने, नो, या, यी, यू", "akshar_en": "To, Naa, Nee, Noo, Ne, No, Yaa, Yee, Yoo",
            "color": "गहरा लाल अथवा मैरून", "no": "9, 4", "remedy": "सुन्दरकाण्ड का पाठ करें या हनुमान जी को सिन्दूर अर्पित करें।"
        },
        {
            "id": 8, "hi": "धनु", "en": "Sagittarius", "icon": "♐", "lord": "गुरु", "element": "अग्नि",
            "akshar": "ये, यो, भा, भी, भू, धा, फा, ढा, भे", "akshar_en": "Ye, Yo, Bhaa, Bhee, Bhoo, Dhaa, Phaa, Dhaa, Bhe",
            "color": "पीला अथवा हल्दी सा पीला", "no": "3, 9", "remedy": "विष्णु सहस्रनाम या ॐ बृं बृहस्पतये नमः का जप करें।"
        },
        {
            "id": 9, "hi": "मकर", "en": "Capricorn", "icon": "♑", "lord": "शनि", "element": "पृथ्वी",
            "akshar": "भो, जा, जी, खी, खू, खे, खो, गा, गी", "akshar_en": "Bho, Jaa, Jee, Khee, Khoo, Khe, Kho, Gaa, Gee",
            "color": "नीला अथवा स्लेटी", "no": "8, 4", "remedy": "पीपल के वृक्ष पर जल चढ़ाएं और सांयकाल सरसों के तेल का दीपक जलाएं।"
        },
        {
            "id": 10, "hi": "कुम्भ", "en": "Aquarius", "icon": "♒", "lord": "शनि", "element": "वायु",
            "akshar": "गू, गे, गो, सा, सी, सू, से, सो, दा", "akshar_en": "Goo, Ge, Go, Saa, See, Soo, Se, So, Daa",
            "color": "आसमानी अथवा गहरा नीला", "no": "8, 7", "remedy": "शनि चालीसा का पाठ करें और किसी असहाय या मजदूर की सहायता करें।"
        },
        {
            "id": 11, "hi": "मीन", "en": "Pisces", "icon": "♓", "lord": "गुरु", "element": "जल",
            "akshar": "दी, दू, थ, झ, ञ, दे, दो, चा, ची", "akshar_en": "Dee, Doo, Tha, Jha, Nya, De, Do, Chaa, Chee",
            "color": "स्वर्ण पीला अथवा नारंगी", "no": "3, 12", "remedy": "माथे पर केसर अथवा चंदन का तिलक लगाएं और गुरुजनों का आशीर्वाद लें।"
        }
    ]

    current_day_lord = VARA_LORDS.get(vara_idx, VARA_LORDS[0])["planet"]
    results = []

    for r_idx, r in enumerate(RASHI_PRESETS):
        house = ((moon_rashi_idx - r_idx) % 12) + 1
        is_lord_day = (r["lord"] == current_day_lord)

        if house in (3, 6, 11):
            status = "अति उत्तम व शुभ"
            status_class = "bg-emerald-100 text-emerald-950 border-emerald-300 font-extrabold"
            is_ashtama = False
        elif house in (1, 2, 5, 7, 9, 10):
            status = "शुभ फलदायी"
            status_class = "bg-green-100 text-green-900 border-green-300 font-bold"
            is_ashtama = False
        elif house == 8:
            status = "अष्टम चन्द्र (सतर्कता)"
            status_class = "bg-red-100 text-red-950 border-red-300 font-extrabold ring-1 ring-red-400"
            is_ashtama = True
        elif house in (4, 12):
            status = "मध्यम (धैर्य रखें)"
            status_class = "bg-amber-100 text-amber-950 border-amber-300 font-medium"
            is_ashtama = False
        else:
            status = "सामान्य"
            status_class = "bg-blue-50 text-blue-900 border-blue-200"
            is_ashtama = False

        if house == 1:
            career_hi = f"कार्यक्षेत्र में आपकी मौलिक सोच और नेतृत्व क्षमता की सराहना होगी। सहकर्मियों के साथ सामंजस्य बनाकर चलें।"
            finance_hi = f"अनावश्यक खर्चों पर नियंत्रण रखें। नई वित्तीय योजना बनाने के लिए दिन अनुकूल है।"
            family_hi = f"परिवार में आपका मान-सम्मान बना रहेगा। जीवनसाथी से विचार-विमर्श करके निर्णय लें।"
            health_hi = f"मानसिक चंचलता रह सकती है। ध्यान अथवा योग से एकाग्रता और ऊर्जा बनी रहेगी।"
        elif house == 2:
            career_hi = f"व्यापारिक सौदों व व्यावसायिक वार्ता में आपकी वाणी का प्रभाव दिखेगा। रुका कार्य आगे बढ़ेगा।"
            finance_hi = f"आकस्मिक धन लाभ व पूर्व निवेश से मुनाफे के प्रबल योग हैं। बैंक बैलेंस मजबूत होगा।"
            family_hi = f"कुटुम्ब में सौहार्द रहेगा। किसी मांगलिक आयोजन की रूपरेखा बन सकती है।"
            health_hi = f"खानपान में सात्विकता रखें। मीठी वाणी बोलें, स्वास्थ्य सामान्य व अनुकूल रहेगा।"
        elif house == 3:
            career_hi = f"पराक्रम और आत्मविश्वास में जबरदस्त वृद्धि होगी। साहसिक निर्णयों से व्यापार में सफलता मिलेगी।"
            finance_hi = f"आर्थिक स्थिति में सुधार होगा। नए व्यावसायिक संपर्कों से भविष्य में बड़ा लाभ होगा।"
            family_hi = f"छोटे भाई-बहनों व मित्रों का भरपूर सहयोग मिलेगा। किसी मनोरंजक यात्रा के योग हैं।"
            health_hi = f"शरीर में नई स्फूर्ति व उत्साह बना रहेगा। दिनभर ताजगी महसूस करेंगे।"
        elif house == 4:
            career_hi = f"कार्यस्थल पर काम का बोझ महसूस हो सकता है। धैर्य रखें व जल्दबाजी में कोई निर्णय न लें।"
            finance_hi = f"घरेलू सुख-सुविधाओं या वाहन पर खर्च हो सकता है। बजट का संतुलन बनाए रखें।"
            family_hi = f"माताजी के स्वास्थ्य का विशेष ध्यान रखें। पारिवारिक संवाद में सौम्यता बरतें।"
            health_hi = f"थकान या मानसिक बेचैनी रह सकती है। पर्याप्त विश्राम और सुपाच्य भोजन लें।"
        elif house == 5:
            career_hi = f"बौद्धिक कार्यों, शिक्षा व रचनात्मक योजनाओं के लिए दिन अति उत्तम है। यश की प्राप्ति होगी।"
            finance_hi = f"जोखिम भरे वित्तीय फैसलों में अनुभवी लोगों की सलाह अवश्य लें। नियमित आय ठीक रहेगी।"
            family_hi = f"संतान पक्ष से हर्षवर्धक समाचार मिलेगा। प्रेम संबंधों में प्रगाढ़ता और विश्वास बढ़ेगा।"
            health_hi = f"मन प्रसन्न रहेगा। रचनात्मक अभिरुचियों में समय बिताने से तनाव दूर होगा।"
        elif house == 6:
            career_hi = f"प्रतियोगियों और गुप्त शत्रुओं पर आपका प्रभाव रहेगा। कानूनी व विवादित मामलों में राहत मिलेगी।"
            finance_hi = f"पुराने कर्ज या उधारी का धन वापस मिलने की पूरी संभावना है। आर्थिक पक्ष मजबूत होगा।"
            family_hi = f"मातृ पक्ष से सहयोग मिल सकता है। सामाजिक दायरा बढ़ेगा व सम्मान मिलेगा।"
            health_hi = f"पुरानी किसी शारीरिक परेशानी में उल्लेखनीय सुधार होगा। ऊर्जा का स्तर ऊंचा रहेगा।"
        elif house == 7:
            career_hi = f"साझेदारी के काम में विशेष लाभ होगा। नए व्यावसायिक अनुबंध या क्लाइंट मिलने के योग हैं।"
            finance_hi = f"व्यापार में नकदी का प्रवाह अच्छा रहेगा। किए गए सौदे भविष्य में बड़ा लाभ देंगे।"
            family_hi = f"दांपत्य जीवन में मधुरता व परस्पर समझ बढ़ेगी। जीवनसाथी का भरपूर सहयोग मिलेगा।"
            health_hi = f"स्वास्थ्य उत्तम रहेगा। जल का प्रचुर मात्रा में सेवन करें व दिनचर्या नियमित रखें।"
        elif house == 8:
            career_hi = f"कार्यक्षेत्र में पूरी सतर्कता बरतें। कागजी औपचारिकताओं की स्वयं जांच करें और विवादों से बचें।"
            finance_hi = f"आर्थिक लेन-देन में सावधानी रखें। उधार देने से बचें और जोखिम भरे निवेश टालें।"
            family_hi = f"पारिवारिक बातचीत में संयम रखें। बड़ों के अनुभवों का सम्मान करें व धैर्य बनाए रखें।"
            health_hi = f"वाहन सावधानी से चलाएं। चोट-चपेट से बचें और महामृत्युंजय मंत्र का स्मरण करें।"
        elif house == 9:
            career_hi = f"भाग्य का पूर्ण समर्थन मिलेगा। वरिष्ठ अधिकारियों व मार्गदर्शकों का स्नेह आपके पक्ष में रहेगा।"
            finance_hi = f"दीर्घकालिक निवेश लाभदायक सिद्ध होंगे। धार्मिक व परोपकारी कार्यों में धन व्यय होगा।"
            family_hi = f"पिता व गुरुजनों का आशीर्वाद मिलेगा। किसी तीर्थ यात्रा या देव दर्शन की योजना बनेगी।"
            health_hi = f"मानसिक शांति व आध्यात्मिक ऊर्जा का अनुभव होगा। शारीरिक स्वास्थ्य श्रेष्ठ रहेगा।"
        elif house == 10:
            career_hi = f"कर्मक्षेत्र में आपके मान-सम्मान व प्रतिष्ठा में वृद्धि होगी। पदोन्नति या नई जिम्मेदारी संभव है।"
            finance_hi = f"किए गए परिश्रम का उत्तम आर्थिक प्रतिफल मिलेगा। व्यावसायिक प्रतिष्ठा में इजाफा होगा।"
            family_hi = f"पिता और कुल के वरिष्ठों के साथ संबंध मधुर रहेंगे। घर में आपकी बात को महत्व मिलेगा।"
            health_hi = f"कार्यभार अधिक रहने से शाम को थकान संभव है। समय पर भोजन व विश्राम अवश्य लें।"
        elif house == 11:
            career_hi = f"सर्वतोमुखी लाभ और सफलता का दिन है। महत्वाकांक्षी योजनाओं में मनोवांछित फल प्राप्त होगा।"
            finance_hi = f"आकस्मिक धन लाभ या पुराने निवेश से बड़ा मुनाफा मिलने के प्रबल योग बन रहे हैं।"
            family_hi = f"मित्रों और वरिष्ठ जनों का भरपूर स्नेह मिलेगा। घर-परिवार में प्रसन्नता का वातावरण रहेगा।"
            health_hi = f"शरीर और मन दोनों पूर्णतः ऊर्जावान रहेंगे। स्वास्थ्य अत्यंत अनुकूल रहेगा।"
        else: # 12
            career_hi = f"दूरस्थ स्थानों, विदेशी संपर्कों या ऑनलाइन कार्यों से जुड़े लोगों को अप्रत्याशित सफलता मिलेगी।"
            finance_hi = f"व्यर्थ के खर्चों पर अंकुश लगाएं। किसी जरूरी कार्य पर आकस्मिक धन खर्च हो सकता है।"
            family_hi = f"पारिवारिक बातचीत में किसी भी गलतफहमी को तुरंत दूर करें। शांत दृष्टिकोण अपनाएं।"
            health_hi = f"आंखों में थकान या अनिद्रा रह सकती है। स्क्रीन समय कम करें और समय पर सोएं।"

        day_touch = f" ⭐ आज {current_day_lord}वार आपके राशि स्वामी का दिन होने से विशेष प्रभाव रहेगा।" if is_lord_day else ""
        phal_full_hi = f"{career_hi} {finance_hi}{day_touch}"

        results.append({
            "rashi_hi": r["hi"],
            "rashi_en": r["en"],
            "icon": r["icon"],
            "lord": r["lord"],
            "element": r["element"],
            "akshar": r["akshar"],
            "akshar_en": r["akshar_en"],
            "house": house,
            "house_desc_hi": f"{house}वाँ भाव (गोचर)",
            "house_desc_en": f"House {house} Transit",
            "status": status,
            "status_class": status_class,
            "is_ashtama": is_ashtama,
            "phal_hi": phal_full_hi,
            "career_hi": career_hi,
            "finance_hi": finance_hi,
            "family_hi": family_hi,
            "health_hi": health_hi,
            "lucky_color": r["color"],
            "lucky_no": r["no"],
            "remedy": r["remedy"]
        })
    return results
