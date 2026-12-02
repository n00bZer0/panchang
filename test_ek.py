import calendar
from app import compute_full_panchang, EKADASHI_MAPPING

def get_year_ekadashis(year):
    ekadashis = []
    # Track days to avoid duplicates if consecutive days touch
    for m in range(1, 13):
        days_in_m = calendar.monthrange(year, m)[1]
        for d in range(1, days_in_m + 1):
            ds = f"{year}-{m:02d}-{d:02d}"
            p = compute_full_panchang(ds, 28.6139, 77.2090, "Asia/Kolkata")
            t_idx = p["tithi"]["index"]
            t_end = p["tithi"]["ends"]
            
            is_ekadashi = False
            ekadashi_t_idx = None
            
            # Standard Udaya Tithi Ekadashi
            if t_idx in (10, 25):
                is_ekadashi = True
                ekadashi_t_idx = t_idx
            # Or Kshaya Ekadashi: current tithi ends in morning, next tithi is Ekadashi and ends before next sunrise
            elif t_end not in ("—", "Full Day") and "Next Day" not in t_end:
                next_t = (t_idx + 1) % 30
                if next_t in (10, 25):
                    # Check next day sunrise tithi
                    next_day = d + 1
                    next_m = m
                    next_y = year
                    if next_day > days_in_m:
                        next_day = 1
                        next_m = m + 1
                        if next_m > 12:
                            next_m = 1
                            next_y = year + 1
                    next_ds = f"{next_y}-{next_m:02d}-{next_day:02d}"
                    next_p = compute_full_panchang(next_ds, 28.6139, 77.2090, "Asia/Kolkata")
                    if next_p["tithi"]["index"] not in (10, 25):
                        # Ekadashi skipped next sunrise! So today is the Kshaya Ekadashi Vrat!
                        is_ekadashi = True
                        ekadashi_t_idx = next_t
            
            if is_ekadashi:
                amanta_idx = p["masa"]["index"]
                paksha_shukla = (ekadashi_t_idx < 15)
                name_en, name_hi = EKADASHI_MAPPING.get((amanta_idx, paksha_shukla), ("Ekadashi", "एकादशी"))
                ekadashis.append({
                    "date": ds,
                    "day": p["vara"]["hi"],
                    "name_hi": name_hi,
                    "name_en": name_en,
                    "tithi_at_sr": p["tithi"]["hi"],
                    "tithi_ends": t_end,
                })
    return ekadashis

res = get_year_ekadashis(2026)
print(f"Total Ekadashis in 2026: {len(res)}")
for e in res:
    print(f"{e['date']} ({e['day']}): {e['name_hi']} [{e['name_en']}] (Sunrise Tithi: {e['tithi_at_sr']}, Ends: {e['tithi_ends']})")
