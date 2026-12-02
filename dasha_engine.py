"""
Vimshottari Dasha Calculation Engine
Calculates:
- Balance of Mahadasha at birth based on Moon's exact Nakshatra position
- 120-year complete timeline of Mahadashas and Antardashas
- Identification of current running Mahadasha & Antardasha
"""
from datetime import datetime, timedelta

# 9 Dasha Lords in fixed Vimshottari order with their full durations (years)
DASHA_LORDS = [
    ("Ketu", "केतु", 7),
    ("Venus", "शुक्र", 20),
    ("Sun", "सूर्य", 6),
    ("Moon", "चन्द्र", 10),
    ("Mars", "मंगल", 7),
    ("Rahu", "राहु", 18),
    ("Jupiter", "गुरु", 16),
    ("Saturn", "शनि", 19),
    ("Mercury", "बुध", 17)
]

TOTAL_YEARS = 120.0
NAKSHATRA_SPAN = 360.0 / 27.0  # 13.3333333 degrees


def add_years_to_date(dt: datetime, years: float) -> datetime:
    days = years * 365.2425
    return dt + timedelta(days=days)


def compute_vimshottari_dasha(moon_longitude: float, birth_date_str: str) -> dict:
    """
    Computes complete 120-year Vimshottari Dasha table.
    """
    birth_dt = datetime.strptime(birth_date_str, "%Y-%m-%d")
    now_dt = datetime.now()
    
    nak_idx = int(moon_longitude / NAKSHATRA_SPAN)
    deg_in_nak = moon_longitude % NAKSHATRA_SPAN
    fraction_passed = deg_in_nak / NAKSHATRA_SPAN
    fraction_remaining = 1.0 - fraction_passed
    
    # Lord index in DASHA_LORDS (0 to 8)
    first_lord_idx = nak_idx % 9
    first_lord_en, first_lord_hi, first_lord_years = DASHA_LORDS[first_lord_idx]
    
    balance_years = first_lord_years * fraction_remaining
    
    mahadashas = []
    current_md = None
    current_ad = None
    
    curr_start = birth_dt
    
    # Iterate through the 9 Mahadashas (and loop if needed to cover up to 100+ years)
    for i in range(9):
        lord_idx = (first_lord_idx + i) % 9
        lord_en, lord_hi, lord_full_years = DASHA_LORDS[lord_idx]
        
        md_duration = balance_years if i == 0 else lord_full_years
        curr_end = add_years_to_date(curr_start, md_duration)
        
        # Sub-divide into 9 Antardashas
        antardashas = []
        ad_start = curr_start
        for j in range(9):
            ad_lord_idx = (lord_idx + j) % 9
            ad_en, ad_hi, ad_years = DASHA_LORDS[ad_lord_idx]
            
            # Antardasha duration in proportion to total 120 years
            ad_duration_years = (md_duration * ad_years) / TOTAL_YEARS
            ad_end = add_years_to_date(ad_start, ad_duration_years)
            
            is_active_ad = (ad_start <= now_dt <= ad_end)
            if is_active_ad:
                current_ad = {
                    "lord_hi": ad_hi,
                    "lord_en": ad_en,
                    "start": ad_start.strftime("%Y-%m-%d"),
                    "end": ad_end.strftime("%Y-%m-%d")
                }
                
            antardashas.append({
                "lord_hi": ad_hi,
                "lord_en": ad_en,
                "start": ad_start.strftime("%Y-%m-%d"),
                "end": ad_end.strftime("%Y-%m-%d"),
                "is_current": is_active_ad
            })
            ad_start = ad_end
            
        is_active_md = (curr_start <= now_dt <= curr_end)
        if is_active_md:
            current_md = {
                "lord_hi": lord_hi,
                "lord_en": lord_en,
                "start": curr_start.strftime("%Y-%m-%d"),
                "end": curr_end.strftime("%Y-%m-%d")
            }
            
        mahadashas.append({
            "lord_hi": lord_hi,
            "lord_en": lord_en,
            "duration_years": round(md_duration, 2),
            "start": curr_start.strftime("%Y-%m-%d"),
            "end": curr_end.strftime("%Y-%m-%d"),
            "is_current": is_active_md,
            "antardashas": antardashas
        })
        curr_start = curr_end
        
    return {
        "birth_balance": {
            "lord_hi": first_lord_hi,
            "lord_en": first_lord_en,
            "years_remaining": round(balance_years, 2)
        },
        "current_dasha": {
            "mahadasha": current_md,
            "antardasha": current_ad
        },
        "mahadashas": mahadashas
    }
