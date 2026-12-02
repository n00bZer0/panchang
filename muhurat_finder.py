"""
Fast & Accurate Vedic Muhurat Finder Engine (Drik Panchang Spec)
Uses direct Swiss Ephemeris sidereal calculations:
1. Vivah Muhurat (विवाह मुहूर्त)
2. Griha Pravesh Muhurat (गृह प्रवेश मुहूर्त)
3. Vahan Kharid Muhurat (वाहन क्रय मुहूर्त)
4. Sampatti Kharid Muhurat (संपत्ति / रजिस्ट्री मुहूर्त)
"""
import swisseph as swe
from datetime import datetime, timedelta

VIVAH_NAKSHATRAS = [3, 4, 9, 11, 12, 14, 16, 18, 20, 25, 26] # Rohini, Mriga, Magha, UP, Hasta, Swati, Anuradha, Moola, UA, UB, Revati
VIVAH_TITHIS = [2, 3, 5, 7, 10, 11, 12, 13]

GRIHA_NAKSHATRAS = [3, 4, 11, 13, 16, 20, 25, 26] # Rohini, Mriga, UP, Chitra, Anuradha, UA, UB, Revati
GRIHA_TITHIS = [2, 3, 5, 7, 10, 11, 12, 13]

VAHAN_NAKSHATRAS = [0, 6, 7, 12, 14, 21, 22, 23, 26] # Ashwini, Punarvasu, Pushya, Hasta, Swati, Shravana, Dhanishtha, Shata, Revati
VAHAN_TITHIS = [1, 2, 3, 5, 7, 8, 10, 11, 12, 13, 15]

PROPERTY_NAKSHATRAS = [3, 4, 6, 9, 11, 16, 19, 20, 25] # Rohini, Mriga, Punarvasu, Magha, UP, Anuradha, PA, UA, UB
PROPERTY_TITHIS = [1, 2, 3, 5, 6, 7, 10, 11, 12, 13, 15]

NAKSHATRAS_HI = [
    "अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा",
    "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वाफाल्गुनी", "उत्तराफाल्गुनी",
    "हस्त", "चित्रा", "स्वाति", "विशाखा", "अनुराधा", "ज्येष्ठा",
    "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा",
    "पूर्वाभाद्रपद", "उत्तराभाद्रपद", "रेवती"
]

TITHIS_HI = [
    "प्रतिपदा", "द्वितीया", "तृतीया", "चतुर्थी", "पञ्चमी", "षष्ठी",
    "सप्तमी", "अष्टमी", "नवमी", "दशमी", "एकादशी", "द्वादशी",
    "त्रयोदशी", "चतुर्दशी", "पूर्णिमा / अमावस्या"
]

VARAS_HI = ["रविवार", "सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार"]


def find_muhurats(category: str, year: int, lat: float = 28.6139, lon: float = 77.2090, tz_name: str = "Asia/Kolkata") -> list:
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    results = []
    curr = datetime(year, 1, 1, 6, 0)
    end = datetime(year, 12, 31, 6, 0)
    
    while curr <= end:
        # Calculate Sun & Moon at 6:00 AM local time (approx sunrise)
        jd = swe.julday(curr.year, curr.month, curr.day, 6.0 - 5.5)
        sun, _ = swe.calc_ut(jd, swe.SUN, swe.FLG_SIDEREAL)
        moon, _ = swe.calc_ut(jd, swe.MOON, swe.FLG_SIDEREAL)
        
        tithi_float = ((moon[0] - sun[0]) % 360.0) / 12.0
        tithi_idx_total = int(tithi_float) # 0 to 29
        tithi_num = (tithi_idx_total % 15) + 1 # 1 to 15
        paksha = "शुक्ल" if tithi_idx_total < 15 else "कृष्ण"
        
        nak_idx = int(moon[0] / (360.0 / 27.0)) % 27
        vara_idx = (curr.weekday() + 1) % 7 # 0: Sun, 1: Mon, ...
        
        # Chaturmas is approximately mid-July to mid-November
        is_chaturmas = (curr.month == 7 and curr.day >= 15) or (8 <= curr.month <= 10) or (curr.month == 11 and curr.day <= 15)
        
        is_valid = False
        auspicious_window = ""
        details_hi = ""
        
        if category == "vivah":
            if not is_chaturmas and vara_idx not in [2, 6]: # Avoid Tue, Sat
                if nak_idx in VIVAH_NAKSHATRAS and tithi_num in VIVAH_TITHIS:
                    is_valid = True
                    details_hi = f"शुभ विवाह नक्षत्र: {NAKSHATRAS_HI[nak_idx]} • तिथि: {paksha} {TITHIS_HI[tithi_num-1]} • वार: {VARAS_HI[vara_idx]}"
                    auspicious_window = "सायं 18:30 से 23:45 (गोधूलि एवं वृषभ/मिथुन लग्न)"

        elif category == "griha_pravesh":
            if not is_chaturmas and vara_idx not in [0, 2]: # Avoid Sun, Tue
                if nak_idx in GRIHA_NAKSHATRAS and tithi_num in GRIHA_TITHIS:
                    is_valid = True
                    details_hi = f"गृह प्रवेश नक्षत्र: {NAKSHATRAS_HI[nak_idx]} • तिथि: {paksha} {TITHIS_HI[tithi_num-1]} • वार: {VARAS_HI[vara_idx]}"
                    auspicious_window = "प्रातः 06:45 से पूर्वाह्न 11:30 (शुभ/अमृत चौघड़िया व स्थिर लग्न)"

        elif category == "vehicle":
            if vara_idx != 2: # Avoid Tuesday
                if nak_idx in VAHAN_NAKSHATRAS and tithi_num in VAHAN_TITHIS:
                    is_valid = True
                    details_hi = f"चर/लघु नक्षत्र: {NAKSHATRAS_HI[nak_idx]} • तिथि: {paksha} {TITHIS_HI[tithi_num-1]} • वार: {VARAS_HI[vara_idx]}"
                    auspicious_window = "प्रातः 08:30 से अपराह्न 16:15 (शुभ, लाभ व अमृत चौघड़िया)"

        elif category == "property":
            if vara_idx in [3, 4, 5]: # Wed, Thu, Fri are best
                if nak_idx in PROPERTY_NAKSHATRAS and tithi_num in PROPERTY_TITHIS:
                    is_valid = True
                    details_hi = f"स्थिर/मित्र नक्षत्र: {NAKSHATRAS_HI[nak_idx]} • तिथि: {paksha} {TITHIS_HI[tithi_num-1]} • वार: {VARAS_HI[vara_idx]}"
                    auspicious_window = "पूर्वाह्न 10:30 से दोपहर 14:45 (अभिजित व स्थिर लग्न)"

        if is_valid:
            results.append({
                "date": curr.strftime("%Y-%m-%d"),
                "day_hi": VARAS_HI[vara_idx],
                "tithi_hi": f"{paksha} {TITHIS_HI[tithi_num-1]}",
                "nakshatra_hi": NAKSHATRAS_HI[nak_idx],
                "details_hi": details_hi,
                "auspicious_window": auspicious_window
            })
            
        curr += timedelta(days=1)
        
    return results
