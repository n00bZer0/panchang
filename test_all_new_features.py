import ephem, math, pytz
from datetime import datetime, timedelta, date as date_obj
from app import make_observer, get_sidereal_positions, get_lahiri_ayanamsha, RASHI_NAMES, NAKSHATRA_NAMES

def compute_all_advanced_vedic_features(date_str, lat, lon, tz_name):
    tz = pytz.timezone(tz_name)
    local_dt = datetime.strptime(date_str, "%Y-%m-%d")
    local_midnight = tz.localize(datetime(local_dt.year, local_dt.month, local_dt.day, 0, 0, 0))
    ref_utc = local_midnight.astimezone(pytz.utc) + timedelta(hours=6, minutes=45) # approx sunrise
    
    obs = make_observer(ref_utc, lat, lon)
    sun_sid, moon_sid, aya, jd = get_sidereal_positions(obs)
    
    nak_size = 360.0 / 27.0
    nak_idx = int(moon_sid / nak_size) % 27
    pos_in_nak = moon_sid % nak_size
    pada = int(pos_in_nak / (nak_size / 4.0)) + 1
    pada = min(max(pada, 1), 4)
    
    vara_idx = (local_dt.date().weekday() + 1) % 7
    diff = (moon_sid - sun_sid) % 360.0
    tithi_idx = int(diff / 12.0) % 30
    kar_half = int(diff / 6.0) % 60
    
    # ── 1. PANCHAK (पञ्चक प्रारम्भ व समाप्ति समय) ──
    is_in_panchak = (296.6667 <= moon_sid < 360.0)
    panchak_types = {
        0: ("Rog Panchak", "रोग पञ्चक (शारीरिक व मानसिक कष्ट)"),
        1: ("Raj Panchak", "राज पञ्चक (सम्पत्ति व शुभ कार्य सिद्धि)"),
        2: ("Agni Panchak", "अग्नि पञ्चक (अग्नि भय व निर्माण कष्ट)"),
        3: ("Dosh Mukt Panchak", "दोषमुक्त पञ्चक (सामान्य प्रभाव)"),
        4: ("Dosh Mukt Panchak", "दोषमुक्त पञ्चक (सामान्य प्रभाव)"),
        5: ("Chor Panchak", "चोर पञ्चक (यात्रा व धन हानि भय)"),
        6: ("Mrityu Panchak", "मृत्यु पञ्चक (अति कष्टकारी व घातक)"),
    }
    prohibited_panchak = [
        "दक्षिण दिशा की ओर यात्रा करना (Travel towards South)",
        "मकान की नई छत ढालना / लिंटर डालना (Roof casting)",
        "खाट, चारपाई या नया पलंग खरीदना / बुनना (Buying/making cots)",
        "तृण, लकड़ी, ईंधन या घास का संग्रह करना (Collecting fuel/wood)",
        "अन्त्येष्टि / दाह संस्कार (इसमें 5 पुतलों का विधान अनिवार्य है)",
    ]

    panchak_info = {}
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
        p_t = panchak_types.get(s_vara, ("Panchak", "पञ्चक"))

        panchak_info = {
            "is_active": True,
            "status_hi": "पञ्चक जारी है (सक्रिय)",
            "status_en": "Panchak is Active",
            "type_en": p_t[0],
            "type_hi": p_t[1],
            "start_time": s_loc.strftime("%d %b %Y, %H:%M") if s_loc else "—",
            "end_time": e_loc.strftime("%d %b %Y, %H:%M") if e_loc else "—",
            "prohibited": prohibited_panchak,
            "remedy_hi": "पञ्चक में 5 कार्य वर्जित हैं। यदि दक्षिण यात्रा आवश्यक हो तो दही खाकर यात्रा करें।",
        }
    else:
        # Search next panchak start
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
        p_t = panchak_types.get(n_vara, ("Panchak", "पञ्चक"))

        panchak_info = {
            "is_active": False,
            "status_hi": "आज पञ्चक नहीं है",
            "status_en": "No Panchak Today",
            "type_en": p_t[0],
            "type_hi": p_t[1],
            "next_start_time": n_loc.strftime("%d %b %Y, %H:%M") if n_loc else "—",
            "prohibited": prohibited_panchak,
        }

    # ── 2. GANDMOOL NAKSHATRA (गण्डमूल नक्षत्र व चरण फल) ──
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

    # Check if current nakshatra is Gandmool or next nakshatra today is Gandmool
    target_gm_idx = None
    if nak_idx in GANDMOOL_DICT:
        target_gm_idx = nak_idx
    else:
        # Check if next nakshatra entering within 24 hours is Gandmool
        next_n = (nak_idx + 1) % 27
        if next_n in GANDMOOL_DICT:
            target_gm_idx = next_n

    gandmool_info = {}
    if target_gm_idx is not None:
        gm_hi, gm_en, gm_lord, charans = GANDMOOL_DICT[target_gm_idx]
        
        # Calculate Start of this Gandmool Nakshatra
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

        # Calculate End of this Gandmool Nakshatra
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
        gandmool_info = {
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
        gandmool_info = {
            "is_active": False,
            "status_hi": "आज गण्डमूल नक्षत्र नहीं है (शुभ)",
            "status_en": "No Gandmool Nakshatra Today",
            "nakshatra_hi": "—",
            "nakshatra_en": "—",
        }

    # ── 3. SHUBHA YOGAS (सर्वार्थ सिद्धि, अमृत सिद्धि, गुरु/रवि पुष्य, द्विपुष्कर/त्रिपुष्कर) ──
    # Sarvartha Siddhi Table
    SSY_MAP = {
        0: {12, 18, 11, 20, 25, 7, 0},
        1: {3, 4, 7, 16, 21},
        2: {0, 2, 8, 25},
        3: {3, 2, 4, 12, 16},
        4: {0, 3, 6, 7, 16},
        5: {0, 1, 3, 16, 26},
        6: {3, 14, 21},
    }
    # Amrita Siddhi Table
    ASY_MAP = {
        0: 12, 1: 4, 2: 0, 3: 16, 4: 7, 5: 26, 6: 3
    }

    shubh_yogas = []
    # Check SSY
    if nak_idx in SSY_MAP.get(vara_idx, set()):
        shubh_yogas.append({
            "name_hi": "सर्वार्थ सिद्धि योग",
            "name_en": "Sarvartha Siddhi Yoga",
            "icon": "✨",
            "desc_hi": "समस्त शुभ व मांगलिक कार्यों की निर्विघ्न सिद्धि हेतु अत्यंत फलदायी योग।",
        })
    # Check ASY
    if nak_idx == ASY_MAP.get(vara_idx, -1):
        shubh_yogas.append({
            "name_hi": "अमृत सिद्धि योग",
            "name_en": "Amrita Siddhi Yoga",
            "icon": "🍯",
            "desc_hi": "कार्य सफलता व अमृत फल प्रदाता महायोग। (गृह प्रवेश व यात्रा वर्जित)।",
        })
    # Check Guru Pushya / Ravi Pushya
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
    # Check Dwipushkar / Tripushkar
    bhadra_tithis = (1, 6, 11, 16, 21, 26) # 2, 7, 12 tithis
    if vara_idx in (0, 2, 6) and tithi_idx in bhadra_tithis:
        if nak_idx in (4, 13, 22): # Mrigashira, Chitra, Dhanishtha
            shubh_yogas.append({
                "name_hi": "द्विपुष्कर योग",
                "name_en": "Dwipushkar Yoga",
                "icon": "🍀",
                "desc_hi": "इस योग में किया गया कोई भी शुभ कार्य दो गुना फल देता है।",
            })
        elif nak_idx in (2, 6, 11, 15, 20, 25): # Krittika, Punarvasu, U.Phalguni, Vishakha, U.Ashadha, U.Bhadrapada
            shubh_yogas.append({
                "name_hi": "त्रिपुष्कर योग",
                "name_en": "Tripushkar Yoga",
                "icon": "💎",
                "desc_hi": "इस योग में घटित घटना या कार्य तीन गुना फल देता है।",
            })

    # ── 4. NAVAGRAHA POSITION TABLE (नवग्रह स्पष्ट स्थिति व गोचर) ──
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

    return {
        "panchak": panchak_info,
        "gandmool": gandmool_info,
        "shubh_yogas": shubh_yogas,
        "navagraha": navagraha_list,
    }

res = compute_all_advanced_vedic_features("2026-11-21", 28.6139, 77.2090, "Asia/Kolkata")
print("=== PANCHAK DETAILS ===")
print("Status:", res["panchak"]["status_hi"], "| Type:", res["panchak"]["type_hi"])
print("Timings: Start:", res["panchak"].get("start_time"), "| End:", res["panchak"].get("end_time"))

print("\n=== GANDMOOL DETAILS ===")
print("Status:", res["gandmool"]["status_hi"], "| Lord:", res["gandmool"].get("lord"))
print("Timings: Start:", res["gandmool"].get("start_time"), "| End:", res["gandmool"].get("end_time"))
print("Charan Phal:", res["gandmool"].get("pada_phal"))

print("\n=== SHUBH YOGAS ===")
for y in res["shubh_yogas"]:
    print(" ", y["icon"], y["name_hi"], "-", y["desc_hi"])

print("\n=== NAVAGRAHA SAMPLE ===")
for g in res["navagraha"][:3]:
    print(" ", g["name_hi"], g["rashi_hi"], g["degree_formatted"], g["nakshatra_hi"], f"(पाद {g['pada']})", g["motion_hi"])
