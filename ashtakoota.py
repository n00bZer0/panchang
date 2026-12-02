"""
Ashta Koota 36 Guna Milan & Mangal Dosha Matching Engine
Authentic classical Brihat Parashara Hora Shastra rules for:
1. Varna (1)
2. Vashya (2)
3. Tara (3)
4. Yoni (4)
5. Graha Maitri (5)
6. Gana (6)
7. Bhakoot (7)
8. Nadi (8)
Total = 36 Gunas + Dosha Cancellations + Mangalik Evaluation
"""

# Nakshatra mappings (0 to 26)
# 0: Ashwini, 1: Bharani, ..., 26: Revati
NAKSHATRA_YONI = [
    "Horse", "Elephant", "Sheep", "Serpent", "Serpent", "Dog",
    "Cat", "Sheep", "Cat", "Rat", "Rat", "Cow",
    "Buffalo", "Tiger", "Buffalo", "Tiger", "Deer", "Deer",
    "Dog", "Monkey", "Mongoose", "Monkey", "Lion", "Horse",
    "Lion", "Cow", "Elephant"
]

YONI_NAMES_HI = {
    "Horse": "अश्व", "Elephant": "गज", "Sheep": "मेष", "Serpent": "सर्प",
    "Dog": "श्वान", "Cat": "मार्जार", "Rat": "मूषक", "Cow": "गौ",
    "Buffalo": "महिष", "Tiger": "व्याघ्र", "Deer": "मृग", "Monkey": "वानर",
    "Mongoose": "नकुल", "Lion": "सिंह"
}

# Enemy Yoni Pairs (score 0)
YONI_ENEMIES = {
    ("Horse", "Buffalo"), ("Buffalo", "Horse"),
    ("Elephant", "Lion"), ("Lion", "Elephant"),
    ("Sheep", "Monkey"), ("Monkey", "Sheep"),
    ("Serpent", "Mongoose"), ("Mongoose", "Serpent"),
    ("Dog", "Deer"), ("Deer", "Dog"),
    ("Cat", "Rat"), ("Rat", "Cat"),
    ("Cow", "Tiger"), ("Tiger", "Cow")
}

# Gana mapping: 0: Deva, 1: Manushya, 2: Rakshasa
NAKSHATRA_GANA = [
    0, 1, 2, 1, 0, 1, 0, 0, 2,  # Ashwini to Ashlesha
    2, 1, 1, 0, 2, 0, 2, 0, 2,  # Magha to Jyeshtha
    2, 1, 1, 0, 2, 2, 1, 1, 0   # Moola to Revati
]
GANA_NAMES_HI = ["देव", "मनुष्य", "राक्षस"]

# Nadi mapping: 0: Adi (Vata), 1: Madhya (Pitta), 2: Antya (Kapha)
# Pattern: 0,1,2, 2,1,0, 0,1,2 ...
NAKSHATRA_NADI = [
    0, 1, 2, 2, 1, 0, 0, 1, 2,
    2, 1, 0, 0, 1, 2, 2, 1, 0,
    0, 1, 2, 2, 1, 0, 0, 1, 2
]
NADI_NAMES_HI = ["आदि (वात)", "मध्य (पित्त)", "अन्त्य (कफ)"]

# Rashi Lords (0-indexed: Aries to Pisces)
RASHI_LORDS = [
    "Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
    "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"
]
RASHI_NAMES_HI = [
    "मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या",
    "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"
]

# Planetary Friendship table (Natural Friends, Neutrals, Enemies)
PLANET_FRIENDS = {
    "Sun": {"friends": ["Moon", "Mars", "Jupiter"], "enemies": ["Venus", "Saturn"]},
    "Moon": {"friends": ["Sun", "Mercury"], "enemies": []},
    "Mars": {"friends": ["Sun", "Moon", "Jupiter"], "enemies": ["Mercury"]},
    "Mercury": {"friends": ["Sun", "Venus"], "enemies": ["Moon"]},
    "Jupiter": {"friends": ["Sun", "Moon", "Mars"], "enemies": ["Mercury", "Venus"]},
    "Venus": {"friends": ["Mercury", "Saturn"], "enemies": ["Sun", "Moon"]},
    "Saturn": {"friends": ["Mercury", "Venus"], "enemies": ["Sun", "Moon", "Mars"]}
}


def get_varna_rank(rashi_idx: int) -> tuple:
    # 3: Brahmin, 2: Kshatriya, 1: Vaishya, 0: Shudra
    if rashi_idx in [3, 7, 11]:  # Cancer, Scorpio, Pisces
        return 3, "ब्राह्मण (Brahmin)"
    elif rashi_idx in [0, 4, 8]: # Aries, Leo, Sagittarius
        return 2, "क्षत्रिय (Kshatriya)"
    elif rashi_idx in [1, 5, 9]: # Taurus, Virgo, Capricorn
        return 1, "वैश्य (Vaishya)"
    else:                        # Gemini, Libra, Aquarius
        return 0, "शूद्र (Shudra)"


def calculate_varna(b_rashi: int, g_rashi: int) -> tuple:
    b_rank, b_name = get_varna_rank(b_rashi)
    g_rank, g_name = get_varna_rank(g_rashi)
    pts = 1.0 if b_rank >= g_rank else 0.0
    return pts, b_name, g_name


def calculate_vashya(b_rashi: int, g_rashi: int) -> tuple:
    # Simplified standard Vashya compatibility
    if b_rashi == g_rashi:
        return 2.0, "अति उत्तम (Same Vashya)"
    # Mutual Vashya groups
    friendly_pairs = [
        (0, 4), (4, 0), # Aries-Leo
        (1, 3), (3, 1), # Taurus-Cancer
        (2, 5), (5, 2), # Gemini-Virgo
        (6, 9), (9, 6), # Libra-Capricorn
        (8, 11), (11, 8) # Sagittarius-Pisces
    ]
    if (b_rashi, g_rashi) in friendly_pairs:
        return 2.0, "उत्तम वश्य"
    # Secondary compatibility
    diff = abs(b_rashi - g_rashi)
    if diff in [4, 8, 2, 10]:
        return 1.0, "मध्यम वश्य"
    return 0.5, "सामान्य वश्य"


def calculate_tara(b_nak: int, g_nak: int) -> tuple:
    # Tara from Bride to Groom & Groom to Bride
    t1 = ((b_nak - g_nak) % 9) + 1
    t2 = ((g_nak - b_nak) % 9) + 1
    bad_taras = [3, 5, 7]  # Vipat, Pratyari, Vadha
    
    b_ok = t1 not in bad_taras
    g_ok = t2 not in bad_taras
    
    if b_ok and g_ok:
        return 3.0, "शुभ तारा (Auspicious)"
    elif b_ok or g_ok:
        return 1.5, "मध्यम तारा (Partial)"
    else:
        return 0.0, "अशुभ तारा (Inauspicious)"


def calculate_yoni(b_nak: int, g_nak: int) -> tuple:
    b_yoni = NAKSHATRA_YONI[b_nak]
    g_yoni = NAKSHATRA_YONI[g_nak]
    
    b_name = YONI_NAMES_HI.get(b_yoni, b_yoni)
    g_name = YONI_NAMES_HI.get(g_yoni, g_yoni)
    
    if b_yoni == g_yoni:
        return 4.0, f"समान योनि ({b_name})"
    if (b_yoni, g_yoni) in YONI_ENEMIES:
        return 0.0, f"शत्रु योनि ({b_name} - {g_name})"
    return 2.0, f"मित्र/सम योनि ({b_name} - {g_name})"


def calculate_graha_maitri(b_rashi: int, g_rashi: int) -> tuple:
    lord_b = RASHI_LORDS[b_rashi]
    lord_g = RASHI_LORDS[g_rashi]
    
    if lord_b == lord_g:
        return 5.0, f"एकाधिपति ({lord_b})"
    
    f_b = PLANET_FRIENDS[lord_b]
    f_g = PLANET_FRIENDS[lord_g]
    
    is_b_friend_to_g = lord_g in f_b["friends"]
    is_b_enemy_to_g = lord_g in f_b["enemies"]
    is_g_friend_to_b = lord_b in f_g["friends"]
    is_g_enemy_to_b = lord_b in f_g["enemies"]
    
    if is_b_friend_to_g and is_g_friend_to_b:
        return 5.0, "परम मित्र (Mutual Friends)"
    elif (is_b_friend_to_g and not is_g_enemy_to_b) or (is_g_friend_to_b and not is_b_enemy_to_g):
        return 4.0, "मित्र (Friendly)"
    elif not is_b_enemy_to_g and not is_g_enemy_to_b:
        return 3.0, "सम (Neutral)"
    elif is_b_enemy_to_g and is_g_enemy_to_b:
        return 0.0, "परस्पर शत्रु (Mutual Enemies)"
    else:
        return 1.0, "शत्रु-सम (One Enemy)"


def calculate_gana(b_nak: int, g_nak: int) -> tuple:
    b_gana = NAKSHATRA_GANA[b_nak]
    g_gana = NAKSHATRA_GANA[g_nak]
    
    b_name = GANA_NAMES_HI[b_gana]
    g_name = GANA_NAMES_HI[g_gana]
    
    if b_gana == g_gana:
        return 6.0, f"समान गण ({b_name})"
    if (b_gana == 0 and g_gana == 1) or (b_gana == 1 and g_gana == 0):
        return 5.0, f"देव-मनुष्य गण ({b_name} - {g_name})"
    if b_gana == 2 and g_gana == 0:
        return 1.0, "राक्षस-देव गण"
    if b_gana == 0 and g_gana == 2:
        return 0.0, "देव-राक्षस गण"
    return 0.0, f"गण दोष ({b_name} - {g_name})"


def calculate_bhakoot(b_rashi: int, g_rashi: int) -> tuple:
    rel_pos = ((g_rashi - b_rashi) % 12) + 1
    lord_b = RASHI_LORDS[b_rashi]
    lord_g = RASHI_LORDS[g_rashi]
    
    # Auspicious: 1/1, 1/7, 3/11, 4/10
    if rel_pos in [1, 7, 3, 11, 4, 10]:
        return 7.0, "शुभ भकूट (Auspicious Placement)", False
        
    # Inauspicious: 2/12, 6/8, 5/9
    # Cancellation rules:
    # 1. Both rashis have the same lord (Aries/Scorpio by Mars, Taurus/Libra by Venus, Capricorn/Aquarius by Saturn)
    # 2. Both lords are mutual friends
    if lord_b == lord_g:
        return 7.0, f"भकूट दोष परिहार (समान स्वामी: {lord_b})", True
        
    f_b = PLANET_FRIENDS[lord_b]
    f_g = PLANET_FRIENDS[lord_g]
    if lord_g in f_b["friends"] and lord_b in f_g["friends"]:
        return 7.0, f"भकूट दोष परिहार (मित्र स्वामी: {lord_b}-{lord_g})", True
        
    dosha_name = "षडाष्टक (6/8)" if rel_pos in [6, 8] else ("द्विर्द्वादश (2/12)" if rel_pos in [2, 12] else "नवपंचम (5/9)")
    return 0.0, f"भकूट दोष ({dosha_name})", False


def calculate_nadi(b_nak: int, g_nak: int, b_pada: int, g_pada: int, b_rashi: int, g_rashi: int) -> tuple:
    b_nadi = NAKSHATRA_NADI[b_nak]
    g_nadi = NAKSHATRA_NADI[g_nak]
    
    b_name = NADI_NAMES_HI[b_nadi]
    g_name = NADI_NAMES_HI[g_nadi]
    
    if b_nadi != g_nadi:
        return 8.0, f"भिन्न नाड़ी ({b_name} - {g_name})", False
        
    # Same Nadi -> Check for Shastric Nadi Dosha Exceptions:
    # 1. Same Nakshatra but different Pada
    if b_nak == g_nak and b_pada != g_pada:
        return 8.0, "नाड़ी दोष परिहार (समान नक्षत्र, भिन्न चरण)", True
    # 2. Same Rashi but different Nakshatra
    if b_rashi == g_rashi and b_nak != g_nak:
        return 8.0, "नाड़ी दोष परिहार (समान राशि, भिन्न नक्षत्र)", True
    # 3. Same Lord of Rashis
    if RASHI_LORDS[b_rashi] == RASHI_LORDS[g_rashi]:
        return 8.0, f"नाड़ी दोष परिहार (समान राशि स्वामी: {RASHI_LORDS[b_rashi]})", True
        
    return 0.0, f"नाड़ी दोष ({b_name})", False


def check_mangal_dosha(mars_house: int) -> tuple:
    # Mars in 1, 2, 4, 7, 8, 12 causes Kuja/Mangal dosha
    is_manglik = mars_house in [1, 2, 4, 7, 8, 12]
    severity = "पूर्ण मांगलिक" if mars_house in [7, 8] else ("आंशिक मांगलिक" if is_manglik else "अमांगलिक")
    return is_manglik, severity


def match_horoscopes(boy_data: dict, girl_data: dict) -> dict:
    """
    Computes complete 36 Guna Milan for Boy & Girl.
    Expects boy_data & girl_data with:
    - nakshatra_idx (0-26)
    - pada (1-4)
    - rashi_idx (0-11)
    - mars_house (optional, 1-12)
    """
    b_nak = int(boy_data["nakshatra_idx"])
    b_pada = int(boy_data.get("pada", 1))
    b_rashi = int(boy_data["rashi_idx"])
    
    g_nak = int(girl_data["nakshatra_idx"])
    g_pada = int(girl_data.get("pada", 1))
    g_rashi = int(girl_data["rashi_idx"])
    
    varna_pts, b_varna, g_varna = calculate_varna(b_rashi, g_rashi)
    vashya_pts, vashya_desc = calculate_vashya(b_rashi, g_rashi)
    tara_pts, tara_desc = calculate_tara(b_nak, g_nak)
    yoni_pts, yoni_desc = calculate_yoni(b_nak, g_nak)
    maitri_pts, maitri_desc = calculate_graha_maitri(b_rashi, g_rashi)
    gana_pts, gana_desc = calculate_gana(b_nak, g_nak)
    bhakoot_pts, bhakoot_desc, bhakoot_cancelled = calculate_bhakoot(b_rashi, g_rashi)
    nadi_pts, nadi_desc, nadi_cancelled = calculate_nadi(b_nak, g_nak, b_pada, g_pada, b_rashi, g_rashi)
    
    total_score = round(
        varna_pts + vashya_pts + tara_pts + yoni_pts +
        maitri_pts + gana_pts + bhakoot_pts + nadi_pts, 1
    )
    
    # Mangal Dosha evaluation
    b_mars = boy_data.get("mars_house", 1)
    g_mars = girl_data.get("mars_house", 1)
    b_manglik, b_sev = check_mangal_dosha(b_mars)
    g_manglik, g_sev = check_mangal_dosha(g_mars)
    
    mangal_match = False
    if b_manglik == g_manglik:
        mangal_status = "मांगलिक सामंजस्य शुभ (दोनों मांगलिक अथवा दोनों अमांगलिक)"
        mangal_match = True
    else:
        mangal_status = "मांगलिक भिन्नता (एक मांगलिक व दूसरा अमांगलिक - विद्वान ज्योतिषी से परामर्श लें)"
        mangal_match = False
        
    # Verdict
    if total_score >= 28:
        verdict = "अति उत्तम मिलान (Excellent Match)"
        verdict_color = "green"
    elif total_score >= 18:
        verdict = "शुभ एवं ग्राह्य मिलान (Good / Acceptable Match)"
        verdict_color = "emerald"
    elif total_score >= 14:
        verdict = "मध्यम मिलान - परिहार अनिवार्य (Average Match)"
        verdict_color = "amber"
    else:
        verdict = "अशुभ मिलान - विवाह अनुशंसित नहीं (Inauspicious Match)"
        verdict_color = "red"
        
    return {
        "total_score": total_score,
        "max_score": 36,
        "verdict": verdict,
        "verdict_color": verdict_color,
        "boy_summary": {
            "rashi": RASHI_NAMES_HI[b_rashi],
            "varna": b_varna,
            "gana": GANA_NAMES_HI[NAKSHATRA_GANA[b_nak]],
            "nadi": NADI_NAMES_HI[NAKSHATRA_NADI[b_nak]],
            "yoni": YONI_NAMES_HI.get(NAKSHATRA_YONI[b_nak], NAKSHATRA_YONI[b_nak]),
            "manglik": b_sev
        },
        "girl_summary": {
            "rashi": RASHI_NAMES_HI[g_rashi],
            "varna": g_varna,
            "gana": GANA_NAMES_HI[NAKSHATRA_GANA[g_nak]],
            "nadi": NADI_NAMES_HI[NAKSHATRA_NADI[g_nak]],
            "yoni": YONI_NAMES_HI.get(NAKSHATRA_YONI[g_nak], NAKSHATRA_YONI[g_nak]),
            "manglik": g_sev
        },
        "kootas": [
            {"name_hi": "वर्ण (Varna)", "pts": varna_pts, "max": 1, "desc": f"वर: {b_varna}, कन्या: {g_varna}"},
            {"name_hi": "वश्य (Vashya)", "pts": vashya_pts, "max": 2, "desc": vashya_desc},
            {"name_hi": "तारा (Tara / Dina)", "pts": tara_pts, "max": 3, "desc": tara_desc},
            {"name_hi": "योनि (Yoni)", "pts": yoni_pts, "max": 4, "desc": yoni_desc},
            {"name_hi": "ग्रह मैत्री (Graha Maitri)", "pts": maitri_pts, "max": 5, "desc": maitri_desc},
            {"name_hi": "गण (Gana)", "pts": gana_pts, "max": 6, "desc": gana_desc},
            {"name_hi": "भकूट (Bhakoot)", "pts": bhakoot_pts, "max": 7, "desc": bhakoot_desc, "cancelled": bhakoot_cancelled},
            {"name_hi": "नाड़ी (Nadi)", "pts": nadi_pts, "max": 8, "desc": nadi_desc, "cancelled": nadi_cancelled}
        ],
        "mangal_dosha": {
            "boy": b_sev,
            "girl": g_sev,
            "status": mangal_status,
            "is_compatible": mangal_match
        }
    }
