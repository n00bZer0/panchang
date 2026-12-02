"""
disha_engine.py - Complete 10 Vedic Directions, Vidisha Shool & Travel Jyotish Engine.

Shastric Sources: Muhurta Chintamani, Muhurta Martanda, Brihat Samhita, Narada Purana.
"""

import math
from typing import Dict, List, Any, Tuple

# 10 Vedic Directions Metadata
# Index 0..7 are horizontal compass directions clockwise from North.
# Index 8 is Urdhva (Zenith), Index 9 is Adhah (Nadir).
VEDIC_DIRECTIONS = [
    {
        "id": "north",
        "index": 0,
        "name_hi": "उत्तर",
        "name_en": "North",
        "angle_center": 0.0,
        "angle_range": "337.5° – 22.5°",
        "dikpala": "कुबेर (Kuber)",
        "lord_planet": "बुध (Mercury)",
        "element": "जल / सोम",
        "is_vidisha": False,
        "category": "cardinal",
        "icon": "⬆️",
        "remedy_hi": "गुड़ खाकर अथवा तिल/धनिया लेकर यात्रा करें।",
        "remedy_en": "Consume Jaggery (Gur), Sesame or Coriander before journey."
    },
    {
        "id": "north_east",
        "index": 1,
        "name_hi": "ईशान",
        "name_en": "North-East",
        "angle_center": 45.0,
        "angle_range": "22.5° – 67.5°",
        "dikpala": "ईश / भगवान शिव (Lord Shiva)",
        "lord_planet": "बृहस्पति (Jupiter)",
        "element": "आकाश (Ether)",
        "is_vidisha": True,
        "category": "corner",
        "icon": "↗️",
        "remedy_hi": "घी अथवा शहद चाटकर एवं भगवान शिव का पञ्चाक्षर मंत्र जपकर यात्रा करें।",
        "remedy_en": "Taste Ghee or Honey and chant Om Namah Shivaya before travel."
    },
    {
        "id": "east",
        "index": 2,
        "name_hi": "पूर्व",
        "name_en": "East",
        "angle_center": 90.0,
        "angle_range": "67.5° – 112.5°",
        "dikpala": "इन्द्र (Indra)",
        "lord_planet": "सूर्य (Sun)",
        "element": "अग्नि / तेज",
        "is_vidisha": False,
        "category": "cardinal",
        "icon": "➡️",
        "remedy_hi": "दर्पण (शीशा) देखकर अथवा दूध/अदरक खाकर यात्रा प्रारम्भ करें।",
        "remedy_en": "Look into a mirror or consume milk/ginger before travel."
    },
    {
        "id": "south_east",
        "index": 3,
        "name_hi": "आग्नेय",
        "name_en": "South-East",
        "angle_center": 135.0,
        "angle_range": "112.5° – 157.5°",
        "dikpala": "अग्नि देव (Agni)",
        "lord_planet": "शुक्र (Venus)",
        "element": "अग्नि (Fire)",
        "is_vidisha": True,
        "category": "corner",
        "icon": "↘️",
        "remedy_hi": "गुड़, तिल या मिश्री खाकर एवं गायत्री मंत्र का स्मरण कर यात्रा करें।",
        "remedy_en": "Eat jaggery, sesame or rock sugar and remember Gayatri Mantra."
    },
    {
        "id": "south",
        "index": 4,
        "name_hi": "दक्षिण",
        "name_en": "South",
        "angle_center": 180.0,
        "angle_range": "157.5° – 202.5°",
        "dikpala": "यमराज (Yama)",
        "lord_planet": "मंगल (Mars)",
        "element": "पृथ्वी (Earth)",
        "is_vidisha": False,
        "category": "cardinal",
        "icon": "⬇️",
        "remedy_hi": "दही अथवा जीरा खाकर यात्रा प्रारम्भ करें।",
        "remedy_en": "Consume Curd (Dahi) or Cumin seeds (Jeera) before travel."
    },
    {
        "id": "south_west",
        "index": 5,
        "name_hi": "नैऋत्य",
        "name_en": "South-West",
        "angle_center": 225.0,
        "angle_range": "202.5° – 247.5°",
        "dikpala": "नैऋत / निर्ऋति (Nirriti)",
        "lord_planet": "राहु (Rahu)",
        "element": "पृथ्वी (Earth)",
        "is_vidisha": True,
        "category": "corner",
        "icon": "↙️",
        "remedy_hi": "दही अथवा सौंफ खाकर एवं कुलदेवी/हनुमान चालीसा का पाठ कर निकलें।",
        "remedy_en": "Eat curd or fennel seeds (Saunf) and chant Hanuman Chalisa."
    },
    {
        "id": "west",
        "index": 6,
        "name_hi": "पश्चिम",
        "name_en": "West",
        "angle_center": 270.0,
        "angle_range": "247.5° – 292.5°",
        "dikpala": "वरुण देव (Varuna)",
        "lord_planet": "शनि (Saturn)",
        "element": "जल (Water)",
        "is_vidisha": False,
        "category": "cardinal",
        "icon": "⬅️",
        "remedy_hi": "घी, दलिया, पान अथवा जौ खाकर यात्रा प्रारम्भ करें।",
        "remedy_en": "Consume Ghee, Betel leaf (Paan) or Barley before travel."
    },
    {
        "id": "north_west",
        "index": 7,
        "name_hi": "वायव्य",
        "name_en": "North-West",
        "angle_center": 315.0,
        "angle_range": "292.5° – 337.5°",
        "dikpala": "वायु देव (Vayu)",
        "lord_planet": "चन्द्रमा (Moon)",
        "element": "वायु (Air)",
        "is_vidisha": True,
        "category": "corner",
        "icon": "↖️",
        "remedy_hi": "दूध या कपूर सूंघकर एवं पवनपुत्र हनुमान जी का स्मरण कर यात्रा करें।",
        "remedy_en": "Drink milk or smell camphor and pray to Lord Hanuman."
    },
    {
        "id": "zenith",
        "index": 8,
        "name_hi": "ऊर्ध्व (आकाश / विमान यात्रा)",
        "name_en": "Zenith (Upward / Flight)",
        "angle_center": None,
        "angle_range": "आकाश मण्डल (हवाई मार्ग)",
        "dikpala": "ब्रह्मा (Brahma)",
        "lord_planet": "बृहस्पति (Jupiter)",
        "element": "अनंत व्योम (Cosmos)",
        "is_vidisha": False,
        "category": "vertical",
        "icon": "✈️",
        "remedy_hi": "ईष्टदेव व गुरु का ध्यान करके एवं पीले फल दान कर विमान यात्रा करें।",
        "remedy_en": "Meditate on your Ishta Devata and donate yellow fruits before flight."
    },
    {
        "id": "nadir",
        "index": 9,
        "name_hi": "अधः (भूमिगत / सुरंग / मेट्रो)",
        "name_en": "Nadir (Downward / Underground)",
        "angle_center": None,
        "angle_range": "भूगर्भ / पाताल / मेट्रो टनल",
        "dikpala": "अनंत शेषनाग (Lord Ananta)",
        "lord_planet": "केतु (Ketu)",
        "element": "भू-गर्भ (Underground)",
        "is_vidisha": False,
        "category": "vertical",
        "icon": "🚇",
        "remedy_hi": "धरती माता को प्रणाम करें एवं 'ॐ अनन्ताय नमः' का मानसिक जप करें।",
        "remedy_en": "Bow to Mother Earth and chant Om Anantaya Namah."
    }
]

# 1. Main Weekday Cardinal Disha Shool (वार दिशाशूल)
# 0=Sunday, 1=Monday, 2=Tuesday, 3=Wednesday, 4=Thursday, 5=Friday, 6=Saturday
WEEKDAY_MAIN_SHOOL = {
    0: 6,  # Sunday -> West (पश्चिम)
    1: 2,  # Monday -> East (पूर्व)
    2: 0,  # Tuesday -> North (उत्तर)
    3: 0,  # Wednesday -> North (उत्तर)
    4: 4,  # Thursday -> South (दक्षिण)
    5: 6,  # Friday -> West (पश्चिम)
    6: 2   # Saturday -> East (पूर्व)
}

# 2. Vidisha Shool (कोणीय दिशाशूल) by Weekday in Classical Muhurta Shastras
# रवि-वायव्य, सोम-आग्नेय, मंगल/बुध-ईशान, गुरु-आग्नेय, शुक्र-नैऋत्य, शनि-वायव्य
WEEKDAY_VIDISHA_SHOOL = {
    0: 7,  # Sunday -> North-West (वायव्य)
    1: 3,  # Monday -> South-East (आग्नेय)
    2: 1,  # Tuesday -> North-East (ईशान)
    3: 1,  # Wednesday -> North-East (ईशान)
    4: 3,  # Thursday -> South-East (आग्नेय)
    5: 5,  # Friday -> South-West (नैऋत्य)
    6: 7   # Saturday -> North-West (वायव्य)
}

# 3. Rahu Vasa by Weekday (राहु का दिशा वास)
# रवि-उत्तर, सोम-वायव्य, भौम-पश्चिम, बुध-नैऋत्य, गुरु-दक्षिण, शुक्र-आग्नेय, शनि-पूर्व
WEEKDAY_RAHU_VASA = {
    0: 0,  # Sunday -> North
    1: 7,  # Monday -> North-West
    2: 6,  # Tuesday -> West
    3: 5,  # Wednesday -> South-West
    4: 4,  # Thursday -> South
    5: 3,  # Friday -> South-East
    6: 2   # Saturday -> East
}

# 4. Yogini Chakra (योगिनी वास 8 दिशाओं में तिथि अनुसार)
# तिथि 1,9: पूर्व (2)
# तिथि 2,10: उत्तर (0)
# तिथि 3,11: आग्नेय (3)
# तिथि 4,12: नैऋत्य (5)
# तिथि 5,13: दक्षिण (4)
# तिथि 6,14: पश्चिम (6)
# तिथि 7,15: वायव्य (7)
# तिथि 8,30: ईशान (1)
def get_yogini_direction_index(tithi_idx: int) -> int:
    """Returns the 0..7 direction index where Yogini resides today."""
    t_in_paksha = (tithi_idx % 15) + 1  # 1..15
    # Special check for Amavasya (tithi_idx == 29, Krishna 15)
    if tithi_idx == 29:
        return 1  # Amavasya -> ईशान (North-East)

    yogini_map = {
        1: 2, 9: 2,
        2: 0, 10: 0,
        3: 3, 11: 3,
        4: 5, 12: 5,
        5: 4, 13: 4,
        6: 6, 14: 6,
        7: 7, 15: 7,
        8: 1
    }
    return yogini_map.get(t_in_paksha, 1)

# 5. Chandra Nivas (चन्द्र वास 4 मुख्य दिशाओं में राशि अनुसार)
# मेष, सिंह, धनु -> पूर्व (2)
# वृष, कन्या, मकर -> दक्षिण (4)
# मिथुन, तुला, कुम्भ -> पश्चिम (6)
# कर्क, वृश्चिक, मीन -> उत्तर (0)
def get_chandra_direction_index(moon_rashi_idx: int) -> int:
    rashi_map = {
        0: 2, 4: 2, 8: 2,   # Mesha, Simha, Dhanu -> East
        1: 4, 5: 4, 9: 4,   # Vrishabha, Kanya, Makara -> South
        2: 6, 6: 6, 10: 6,  # Mithuna, Tula, Kumbha -> West
        3: 0, 7: 0, 11: 0   # Karka, Vrishchika, Meena -> North
    }
    return rashi_map.get(moon_rashi_idx, 2)


def bearing_to_direction_index(bearing: float) -> int:
    """Maps 0..360 degree bearing to 0..7 horizontal Vedic direction index."""
    norm = (bearing + 22.5) % 360.0
    return int(norm // 45)


def calculate_bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_lambda = math.radians(lon2 - lon1)
    y = math.sin(delta_lambda) * math.cos(phi2)
    x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(delta_lambda)
    bearing = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    return bearing


def calculate_haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return R * c


def evaluate_relative_position(source_dir_idx: int, travel_dir_idx: int) -> Tuple[str, str, str]:
    """
    Evaluates relative position of a deity/body (Yogini, Chandra, Rahu) relative to travel direction.
    Returns (position_code, name_hi, shubh_status)
    e.g. 'front', 'सम्मुख', 'varjit'
    """
    diff = (source_dir_idx - travel_dir_idx) % 8
    if diff == 0:
        return ("front", "सम्मुख (सामने)", "varjit")
    elif diff in (1, 2):
        return ("right", "दाहिनी (Right)", "madhyam")
    elif diff in (3, 4, 5):
        return ("back", "पृष्ठ (पीछे)", "shubh")
    else:  # diff in (6, 7)
        return ("left", "वाम (बाएं)", "shubh")


def evaluate_full_travel_route(
    from_lat: float,
    from_lon: float,
    to_lat: float,
    to_lon: float,
    vara_idx: int,
    tithi_idx: int,
    moon_rashi_idx: int,
    nakshatra_idx: int
) -> Dict[str, Any]:
    """
    Performs full 10-direction analysis for a travel route.
    """
    distance_km = round(calculate_haversine_distance(from_lat, from_lon, to_lat, to_lon), 1)
    bearing = calculate_bearing(from_lat, from_lon, to_lat, to_lon)
    dir_idx = bearing_to_direction_index(bearing)
    dir_info = VEDIC_DIRECTIONS[dir_idx]

    # Astrological references
    main_shool_idx = WEEKDAY_MAIN_SHOOL.get(vara_idx, 6)
    vidisha_shool_idx = WEEKDAY_VIDISHA_SHOOL.get(vara_idx, 7)
    rahu_vasa_idx = WEEKDAY_RAHU_VASA.get(vara_idx, 0)
    yogini_idx = get_yogini_direction_index(tithi_idx)
    chandra_idx = get_chandra_direction_index(moon_rashi_idx)

    # Route Specific Checks
    is_main_shool = (dir_idx == main_shool_idx)
    is_vidisha_shool = (dir_idx == vidisha_shool_idx)
    is_dishashool_conflict = is_main_shool or is_vidisha_shool

    # Relative Positions
    yogini_rel, yogini_rel_hi, yogini_eval = evaluate_relative_position(yogini_idx, dir_idx)
    chandra_rel, chandra_rel_hi, chandra_eval = evaluate_relative_position(chandra_idx, dir_idx)
    rahu_rel, rahu_rel_hi, rahu_eval = evaluate_relative_position(rahu_vasa_idx, dir_idx)

    # Chandra Nivas rule:
    # "सम्मुखे चन्द्रमा लाभो, दक्षिणे सुख सम्पदा। पृष्ठे च मरणं ज्ञेयं, वामे वित्त विनाशनम्॥"
    # Front or Right = Auspicious (लाभ व सुख); Back or Left = Inauspicious
    is_chandra_favorable = (chandra_rel in ("front", "right"))

    # Yogini rule:
    # "सम्मुखे मरणं तत्र, दक्षिणे धननाशनम्। पृष्ठे च जयदात्री स्याद्, वामे सिद्धिप्रदायिनी॥"
    # Back (पृष्ठ) or Left (वाम) = Auspicious; Front (सम्मुख) or Right (दक्षिण) = Inauspicious
    is_yogini_favorable = (yogini_rel in ("back", "left"))
    is_yogini_sammukh = (yogini_rel == "front")

    # Score calculation
    defects = []
    blessings = []

    if is_main_shool:
        defects.append(f"मुख्य वार दिशाशूल: आज {VEDIC_DIRECTIONS[main_shool_idx]['name_hi']} दिशा में यात्रा वर्जित है।")
    if is_vidisha_shool:
        defects.append(f"विदिशा (कोणीय) दिशाशूल: आज {VEDIC_DIRECTIONS[vidisha_shool_idx]['name_hi']} कोण में कोणीय शूल दोष है।")
    if is_yogini_sammukh:
        defects.append(f"सम्मुख योगिनी दोष: योगिनी सीधे आपकी यात्रा दिशा ({VEDIC_DIRECTIONS[yogini_idx]['name_hi']}) में स्थित है (अत्यंत त्याज्य)।")
    elif yogini_rel == "right":
        defects.append(f"दाहिनी योगिनी: योगिनी आपके दाहिने हाथ पर स्थित है (धन हानि कारक)।")
    if rahu_rel == "front":
        defects.append(f"राहु सम्मुख: यात्रा के समय राहु का मुख सम्मुख है।")

    if is_chandra_favorable:
        blessings.append(f"चन्द्रमा अनुकूल ({chandra_rel_hi}): यात्रा में सुख, संपत्ति एवं कार्य सिद्धि प्रदाता।")
    if is_yogini_favorable:
        blessings.append(f"योगिनी अनुकूल ({yogini_rel_hi}): विजय एवं अभीष्ट मनोरथ सिद्धि कारक।")
    if not is_dishashool_conflict:
        blessings.append("दिशाशूल मुक्त: यह दिशा आज मुख्य एवं कोणीय दिशाशूल से दोषरहित है।")

    # Overall Verdict
    if is_main_shool or is_yogini_sammukh:
        verdict = "अशुभ एवं त्याज्य (Avoid Travel or Take Remedy)"
        verdict_badge = "bg-red-600 text-white"
        verdict_status = "varjit"
        advice = "धर्मशास्त्र अनुसार यह यात्रा टालना श्रेयस्कर है। यदि यात्रा अति अनिवार्य हो, तो विहित परिहार नियम का पूर्ण पालन करें।"
    elif is_vidisha_shool or (not is_yogini_favorable and not is_chandra_favorable):
        verdict = "मध्यम (परिहार उपरांत ही यात्रा करें)"
        verdict_badge = "bg-amber-600 text-white"
        verdict_status = "madhyam"
        advice = "यात्रा सामान्य है। दिशाशूल परिहार पदार्थ खाकर एवं इष्ट मंत्र जपकर यात्रा प्रारम्भ करें।"
    else:
        verdict = "अत्यंत शुभ एवं कल्याणकारी यात्रा योग"
        verdict_badge = "bg-green-600 text-white"
        verdict_status = "shubh"
        advice = "दिशाशूल, योगिनी एवं चन्द्रमा का पूर्ण अनुकूल संयोग है। यात्रा निर्विघ्न एवं कार्य सिद्ध होगी।"

    # 10 Directions Master Table for the Day
    directions_grid = []
    for d in VEDIC_DIRECTIONS:
        idx = d["index"]
        if idx in range(8):
            d_is_main = (idx == main_shool_idx)
            d_is_vidisha = (idx == vidisha_shool_idx)
            d_has_yogini = (idx == yogini_idx)
            d_has_chandra = (idx == chandra_idx)
            d_has_rahu = (idx == rahu_vasa_idx)

            if d_is_main or d_has_yogini:
                st = "varjit"
                st_badge = "bg-red-100 text-red-800 border-red-300"
                st_text = "दिशाशूल / त्याज्य"
            elif d_is_vidisha:
                st = "madhyam"
                st_badge = "bg-amber-100 text-amber-800 border-amber-300"
                st_text = "कोणीय शूल (सावधानी)"
            elif d_has_chandra:
                st = "shubh"
                st_badge = "bg-green-100 text-green-800 border-green-300"
                st_text = "चन्द्र वास (शुभ)"
            else:
                st = "shubh"
                st_badge = "bg-emerald-50 text-emerald-800 border-emerald-200"
                st_text = "दोषरहित (शुभ)"
        else:
            # Urdhva / Nadir
            d_is_main = False
            d_is_vidisha = False
            d_has_yogini = False
            d_has_chandra = False
            d_has_rahu = False
            st = "shubh"
            st_badge = "bg-blue-100 text-blue-800 border-blue-300"
            st_text = "विशेष ध्यान"

        directions_grid.append({
            "index": idx,
            "id": d["id"],
            "name_hi": d["name_hi"],
            "name_en": d["name_en"],
            "icon": d["icon"],
            "dikpala": d["dikpala"],
            "lord_planet": d["lord_planet"],
            "is_vidisha": d["is_vidisha"],
            "category": d["category"],
            "angle_range": d["angle_range"],
            "is_main_shool": d_is_main,
            "is_vidisha_shool": d_is_vidisha,
            "has_yogini": d_has_yogini,
            "has_chandra": d_has_chandra,
            "has_rahu": d_has_rahu,
            "status": st,
            "status_badge": st_badge,
            "status_text": st_text,
            "remedy_hi": d["remedy_hi"],
            "remedy_en": d["remedy_en"]
        })

    return {
        "distance_km": distance_km,
        "bearing_deg": round(bearing, 1),
        "direction_en": dir_info["name_en"],
        "direction_hi": dir_info["name_hi"],
        "direction_icon": dir_info["icon"],
        "dikpala": dir_info["dikpala"],
        "lord_planet": dir_info["lord_planet"],
        "is_vidisha": dir_info["is_vidisha"],
        "remedy_hi": dir_info["remedy_hi"],
        "remedy_en": dir_info["remedy_en"],

        # Disha Shool
        "is_dishashool_conflict": is_dishashool_conflict,
        "is_main_shool": is_main_shool,
        "is_vidisha_shool": is_vidisha_shool,
        "dishashool_main_hi": VEDIC_DIRECTIONS[main_shool_idx]["name_hi"],
        "dishashool_main_en": VEDIC_DIRECTIONS[main_shool_idx]["name_en"],
        "dishashool_vidisha_hi": VEDIC_DIRECTIONS[vidisha_shool_idx]["name_hi"],
        "dishashool_vidisha_en": VEDIC_DIRECTIONS[vidisha_shool_idx]["name_en"],

        # Yogini
        "yogini_direction_hi": VEDIC_DIRECTIONS[yogini_idx]["name_hi"],
        "yogini_direction_en": VEDIC_DIRECTIONS[yogini_idx]["name_en"],
        "yogini_relative_hi": yogini_rel_hi,
        "is_yogini_favorable": is_yogini_favorable,
        "is_yogini_sammukh": is_yogini_sammukh,

        # Chandra
        "chandra_direction_hi": VEDIC_DIRECTIONS[chandra_idx]["name_hi"],
        "chandra_direction_en": VEDIC_DIRECTIONS[chandra_idx]["name_en"],
        "chandra_relative_hi": chandra_rel_hi,
        "is_chandra_favorable": is_chandra_favorable,

        # Rahu
        "rahu_direction_hi": VEDIC_DIRECTIONS[rahu_vasa_idx]["name_hi"],
        "rahu_direction_en": VEDIC_DIRECTIONS[rahu_vasa_idx]["name_en"],
        "rahu_relative_hi": rahu_rel_hi,

        # Verdict and Breakdown
        "verdict": verdict,
        "verdict_badge": verdict_badge,
        "verdict_status": verdict_status,
        "advice": advice,
        "defects": defects,
        "blessings": blessings,

        # All 10 directions summary grid
        "directions_grid": directions_grid
    }
