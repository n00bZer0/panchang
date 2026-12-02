"""
Shani Sade Sati & Dhaiya Calculation Engine
Computes:
- Current Saturn transit rashi vs Moon sign
- Sade Sati status (Rising, Peak, Setting, or None)
- Kantaka / Ashtama Dhaiya status
- Authentic Vedic remedies
"""
import swisseph as swe
from datetime import datetime

RASHI_NAMES_HI = [
    "मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या",
    "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"
]

RASHI_NAMES_EN = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]


def compute_sadesati(moon_rashi_idx: int) -> dict:
    """
    Computes Saturn's current transit relative to moon_rashi_idx (0 to 11).
    """
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    now = datetime.utcnow()
    jd = swe.julday(now.year, now.month, now.day, now.hour + now.minute / 60.0)
    
    # Current Saturn sidereal position
    res, _ = swe.calc_ut(jd, swe.SATURN, swe.FLG_SIDEREAL | swe.FLG_SPEED)
    saturn_lon = res[0] % 360.0
    saturn_rashi_idx = int(saturn_lon / 30.0)
    saturn_speed = res[3]
    is_saturn_vakri = saturn_speed < 0
    
    # Relative house from Moon sign (1 to 12)
    rel_house = ((saturn_rashi_idx - moon_rashi_idx) % 12) + 1
    
    # Check Sade Sati: 12th, 1st, 2nd from Moon
    is_sadesati = rel_house in [12, 1, 2]
    sadesati_phase = None
    sadesati_title = None
    sadesati_desc = None
    
    if rel_house == 12:
        sadesati_phase = "1st Phase (Rising / आरम्भ)"
        sadesati_title = "साढ़े साती का प्रथम चरण (आरंभ)"
        sadesati_desc = "शनि का गोचर जन्म राशि से 12वें भाव में है। इसे सिर पर चढ़ती साढ़े साती कहते हैं। अनावश्यक व्यय व मानसिक चिंताओं से बचें।"
    elif rel_house == 1:
        sadesati_phase = "2nd Phase (Peak / मध्य / शिखर)"
        sadesati_title = "साढ़े साती का द्वितीय चरण (शिखर)"
        sadesati_desc = "शनि का गोचर सीधे जन्म राशि पर है। यह साढ़े साती का मुख्य चरण है। धैर्य, सत्यनिष्ठा एवं नियमित साधना विशेष फलदायी है।"
    elif rel_house == 2:
        sadesati_phase = "3rd Phase (Setting / उतरती)"
        sadesati_title = "साढ़े साती का तृतीय चरण (उतरती)"
        sadesati_desc = "शनि का गोचर जन्म राशि से द्वितीय भाव में है। इसे पैरों से उतरती साढ़े साती कहते हैं। स्थिति में क्रमशः सुधार व स्थिरता आती है।"
    else:
        sadesati_title = "साढ़े साती का प्रभाव नहीं है"
        sadesati_desc = "वर्तमान में आपकी राशि पर साढ़े साती नहीं चल रही है।"

    # Check Dhaiya: 4th or 8th from Moon
    is_dhaiya = rel_house in [4, 8]
    dhaiya_title = None
    dhaiya_desc = None
    if rel_house == 4:
        dhaiya_title = "चतुर्थ ढैया (कंटक शनि)"
        dhaiya_desc = "शनि जन्म राशि से चतुर्थ भाव में है। गृह-परिवार व कार्यक्षेत्र में धैर्य रखें।"
    elif rel_house == 8:
        dhaiya_title = "अष्टम ढैया (अष्टम शनि)"
        dhaiya_desc = "शनि जन्म राशि से अष्टम भाव में है। स्वास्थ्य व वाहन संचालन में सावधानी बरतें।"
    else:
        dhaiya_title = "शनि ढैया का प्रभाव नहीं है"
        dhaiya_desc = "वर्तमान में आपकी राशि पर शनि ढैया नहीं चल रही है।"

    remedies = [
        {"title": "हनुमान चालीसा व सुंदरकांड", "desc": "प्रतिदिन अथवा मंगलवार व शनिवार को श्री हनुमान चालीसा का पाठ करें।"},
        {"title": "शनि मंत्र जप", "desc": "'ॐ शं शनैश्चराय नमः' मंत्र का 108 बार संध्याकाल में जप करें।"},
        {"title": "पीपल वृक्ष पूजन", "desc": "शनिवार को पीपल के वृक्ष के नीचे सरसों के तेल का दीपक प्रज्वलित करें।"},
        {"title": "दान व सेवा", "desc": "काले तिल, उड़द, काले वस्त्र अथवा जरूरतमंदों व श्रमिकों की निस्वार्थ सहायता करें।"}
    ]

    return {
        "saturn_current": {
            "rashi_idx": saturn_rashi_idx,
            "rashi_hi": RASHI_NAMES_HI[saturn_rashi_idx],
            "rashi_en": RASHI_NAMES_EN[saturn_rashi_idx],
            "degree": round(saturn_lon % 30.0, 2),
            "is_vakri": is_saturn_vakri
        },
        "moon_rashi": {
            "rashi_idx": moon_rashi_idx,
            "rashi_hi": RASHI_NAMES_HI[moon_rashi_idx],
            "rashi_en": RASHI_NAMES_EN[moon_rashi_idx]
        },
        "relative_house": rel_house,
        "is_sadesati": is_sadesati,
        "sadesati_phase": sadesati_phase,
        "sadesati_title": sadesati_title,
        "sadesati_desc": sadesati_desc,
        "is_dhaiya": is_dhaiya,
        "dhaiya_title": dhaiya_title,
        "dhaiya_desc": dhaiya_desc,
        "remedies": remedies
    }
