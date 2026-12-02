import calendar
from datetime import datetime, date, timedelta
from app import (
    compute_full_panchang, EKADASHI_MAPPING, PRADOSH_VARA_MAPPING,
    MASA_NAMES, RASHI_NAMES
)

def compute_vrats_calendar(year: int, lat: float, lon: float, tz_name: str):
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
            p = compute_full_panchang(ds, lat, lon, tz_name)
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
                    # Check next day sunrise
                    nd = d + 1
                    nm = m
                    ny = year
                    if nd > days_in_m:
                        nd = 1
                        nm = m + 1
                        if nm > 12:
                            nm = 1
                            ny = year + 1
                    np = compute_full_panchang(f"{ny}-{nm:02d}-{nd:02d}", lat, lon, tz_name)
                    if np["tithi"]["index"] not in (10, 25):
                        is_ek = True
                        ek_idx = next_t

            if is_ek:
                paksha_shukla = (ek_idx < 15)
                name_en, name_hi = EKADASHI_MAPPING.get((amanta_idx, paksha_shukla), ("Ekadashi", "एकादशी"))
                
                # Compute Parana Day (Next day)
                cur_dt = date(year, m, d)
                next_dt = cur_dt + timedelta(days=1)
                parana_ds = next_dt.strftime("%Y-%m-%d")
                parana_p = compute_full_panchang(parana_ds, lat, lon, tz_name)
                parana_sr = parana_p["timings"]["sunrise"]
                dwadashi_end = parana_p["tithi"]["ends"]
                
                # Vedic rule: Parana window is between sunrise and end of Hari Vasara / 1st quarter of Dwadashi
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
                # Pradosh Puja window: Sunset to Sunset + 2h 24m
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
                    s_name_en = "Angarki Sankashti Chaturthi (Most Auspicious)"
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

res = compute_vrats_calendar(2026, 28.6139, 77.2090, "Asia/Kolkata")
print("Ekadashis count:", len(res["ekadashis"]))
print("Pradoshs count:", len(res["pradoshs"]))
print("Sankashtis count:", len(res["sankashtis"]))
print("Purnimas count:", len(res["purnimas"]))
print("Amavasyas count:", len(res["amavasyas"]))
print("Major festivals count:", len(res["major_festivals"]))
print("\nSample Ekadashi:", res["ekadashis"][22]) # Devutthana
print("Sample Sankashti:", res["sankashtis"][0])
