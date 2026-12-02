# -*- coding: utf-8 -*-
with open('app.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update compute_full_panchang implementation to respect lite=False
# Check where muhurats is computed
target1 = """    # All Vedic Muhurats
    muhurats = {}
    if sunrise_utc and sunset_utc:
        muhurats = compute_all_muhuratas(sunrise_utc, sunset_utc, vara_idx, tz, kar_idx, moon_sid)

    # Choghadiya (Day & Night)
    choghadiya = compute_choghadiya(sunrise_utc, sunset_utc, vara_idx, tz)"""

replacement1 = """    # All Vedic Muhurats
    muhurats = {}
    choghadiya = []
    if not lite:
        if sunrise_utc and sunset_utc:
            muhurats = compute_all_muhuratas(sunrise_utc, sunset_utc, vara_idx, tz, kar_idx, moon_sid)
        # Choghadiya (Day & Night)
        choghadiya = compute_choghadiya(sunrise_utc, sunset_utc, vara_idx, tz)"""

text = text.replace(target1, replacement1)

# Check pure_rules_master evaluation
target2 = """    master_fests = pure_rules_master.evaluate_pure_rules_for_date(local_date, lat, lon, tz, rec_partial)"""
replacement2 = """    if not lite:
        master_fests = pure_rules_master.evaluate_pure_rules_for_date(local_date, lat, lon, tz, rec_partial)
    else:
        master_fests = []"""

text = text.replace(target2, replacement2)

# Check panchak, gandmool, shubh_yogas, navagraha
target3 = """    # Advanced Vedic Features: Panchak, Gandmool, Shubh Yogas & Navagraha
    panchak_data = compute_panchak_bounds(ref_utc, lat, lon, tz)
    gandmool_data = compute_gandmool_bounds(ref_utc, lat, lon, tz)
    shubh_yogas_data = compute_shubh_yogas(vara_idx, nak_idx, tithi_idx)
    navagraha_data = compute_navagraha_positions(ref_utc, lat, lon, ayanamsha, jd)"""

replacement3 = """    # Advanced Vedic Features: Panchak, Gandmool, Shubh Yogas & Navagraha
    if not lite:
        panchak_data = compute_panchak_bounds(ref_utc, lat, lon, tz)
        gandmool_data = compute_gandmool_bounds(ref_utc, lat, lon, tz)
        shubh_yogas_data = compute_shubh_yogas(vara_idx, nak_idx, tithi_idx)
        navagraha_data = compute_navagraha_positions(ref_utc, lat, lon, ayanamsha, jd)
    else:
        panchak_data = {}
        gandmool_data = {}
        shubh_yogas_data = []
        navagraha_data = []"""

text = text.replace(target3, replacement3)

# Check drik_extensions
target4 = """        result["drik_extensions"] = {
            "cabinet": cabinet,
            "chandrabalam_tarabalam": chandrabalam_tarabalam,
            "nivas_shool": nivas_shool,
            "anandadi_tamil": anandadi_tamil,
            "panchak_lagnas": panchak_lagnas,
            "historical_eras": historical_eras,
            "timeline": timeline,
            "nakshatra_padas": nakshatra_padas,
            "daily_gochar_phal": daily_gochar_phal
        }"""

replacement4 = """        if not lite:
            result["drik_extensions"] = {
                "cabinet": cabinet,
                "chandrabalam_tarabalam": chandrabalam_tarabalam,
                "nivas_shool": nivas_shool,
                "anandadi_tamil": anandadi_tamil,
                "panchak_lagnas": panchak_lagnas,
                "historical_eras": historical_eras,
                "timeline": timeline,
                "nakshatra_padas": nakshatra_padas,
                "daily_gochar_phal": daily_gochar_phal
            }
        else:
            result["drik_extensions"] = {}"""

text = text.replace(target4, replacement4)

# 2. Update compute_monthly_panchang, compute_vrats_calendar, and compute_yearly_panchang to pass lite=True
target_monthly = """rec = compute_full_panchang(date_str, lat, lon, tz_name)"""
replacement_monthly = """rec = compute_full_panchang(date_str, lat, lon, tz_name, lite=True)"""
text = text.replace(target_monthly, replacement_monthly)

target_vrats = """p = compute_full_panchang(ds, lat, lon, tz_name)"""
replacement_vrats = """p = compute_full_panchang(ds, lat, lon, tz_name, lite=True)"""
text = text.replace(target_vrats, replacement_vrats)

target_parana = """parana_p = compute_full_panchang(parana_ds, lat, lon, tz_name)"""
replacement_parana = """parana_p = compute_full_panchang(parana_ds, lat, lon, tz_name, lite=True)"""
text = text.replace(target_parana, replacement_parana)

target_np = """np = compute_full_panchang(f"{ny}-{nm:02d}-{nd:02d}", lat, lon, tz_name)"""
replacement_np = """np = compute_full_panchang(f"{ny}-{nm:02d}-{nd:02d}", lat, lon, tz_name, lite=True)"""
text = text.replace(target_np, replacement_np)

target_yearly = """rec = compute_full_panchang(date_str, lat, lon, tz_name)"""
# (already replaced target_monthly if identical)

# 3. Add Caching to api_panchang, api_monthly, api_vrats_calendar, api_yearly
api_panchang_old = """def api_panchang():
    try:
        data = request.get_json(force=True)
        date_str = data["date"]
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        result = compute_full_panchang(date_str, lat, lon, tz_name)
        return jsonify({"success": True, "data": result})"""

api_panchang_new = """def api_panchang():
    try:
        data = request.get_json(force=True)
        date_str = data["date"]
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("panchang", date_str, lat, lon, tz_name)
        if ckey in _PANCHANG_CACHE:
            return jsonify({"success": True, "data": _PANCHANG_CACHE[ckey]})
        result = compute_full_panchang(date_str, lat, lon, tz_name)
        if len(_PANCHANG_CACHE) < _MAX_CACHE_SIZE:
            _PANCHANG_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})"""

text = text.replace(api_panchang_old, api_panchang_new)

api_monthly_old = """def api_monthly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        month = int(data["month"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        result = compute_monthly_panchang(year, month, lat, lon, tz_name)
        return jsonify({"success": True, "data": result})"""

api_monthly_new = """def api_monthly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        month = int(data["month"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("monthly", year, month, lat, lon, tz_name)
        if ckey in _MONTHLY_CACHE:
            return jsonify({"success": True, "data": _MONTHLY_CACHE[ckey]})
        result = compute_monthly_panchang(year, month, lat, lon, tz_name)
        if len(_MONTHLY_CACHE) < _MAX_CACHE_SIZE:
            _MONTHLY_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})"""

text = text.replace(api_monthly_old, api_monthly_new)

api_vrats_old = """def api_vrats_calendar():
    try:
        data = request.get_json(force=True)
        year = int(data.get("year", datetime.now().year))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        result = compute_vrats_calendar(year, lat, lon, tz_name)
        return jsonify({"success": True, "data": result})"""

api_vrats_new = """def api_vrats_calendar():
    try:
        data = request.get_json(force=True)
        year = int(data.get("year", datetime.now().year))
        lat = float(data.get("lat", 28.6139))
        lon = float(data.get("lon", 77.2090))
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("vrats", year, lat, lon, tz_name)
        if ckey in _VRATS_CACHE:
            return jsonify({"success": True, "data": _VRATS_CACHE[ckey]})
        result = compute_vrats_calendar(year, lat, lon, tz_name)
        if len(_VRATS_CACHE) < _MAX_CACHE_SIZE:
            _VRATS_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})"""

text = text.replace(api_vrats_old, api_vrats_new)

api_yearly_old = """def api_yearly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        result = compute_yearly_panchang(year, lat, lon, tz_name)
        return jsonify({"success": True, "data": result})"""

api_yearly_new = """def api_yearly():
    try:
        data = request.get_json(force=True)
        year = int(data["year"])
        lat = float(data["lat"])
        lon = float(data["lon"])
        tz_name = data.get("timezone", "Asia/Kolkata")
        ckey = _get_cache_key("yearly", year, lat, lon, tz_name)
        if ckey in _YEARLY_CACHE:
            return jsonify({"success": True, "data": _YEARLY_CACHE[ckey]})
        result = compute_yearly_panchang(year, lat, lon, tz_name)
        if len(_YEARLY_CACHE) < _MAX_CACHE_SIZE:
            _YEARLY_CACHE[ckey] = result
        return jsonify({"success": True, "data": result})"""

text = text.replace(api_yearly_old, api_yearly_new)

# Add background cache pre-warming thread on app startup
startup_warmup = """
# Background Cache Pre-warming
import threading
def _prewarm_cache():
    try:
        import time
        time.sleep(1) # wait for server to start
        today_str = datetime.now().strftime("%Y-%m-%d")
        curr_year = datetime.now().year
        curr_month = datetime.now().month
        print("[CACHE-WARMUP] Starting background pre-warming for instant response...")
        # Pre-warm Delhi (default city)
        compute_full_panchang(today_str, 28.6139, 77.2090, "Asia/Kolkata")
        compute_monthly_panchang(curr_year, curr_month, 28.6139, 77.2090, "Asia/Kolkata")
        compute_vrats_calendar(curr_year, 28.6139, 77.2090, "Asia/Kolkata")
        print("[CACHE-WARMUP] Background pre-warming complete! Server is primed for instant response.")
    except Exception as e:
        print("[CACHE-WARMUP] Error pre-warming cache:", e)

threading.Thread(target=_prewarm_cache, daemon=True).start()
"""

if "_prewarm_cache" not in text:
    target_main = 'if __name__ == "__main__":'
    text = text.replace(target_main, startup_warmup + '\n' + target_main, 1)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Optimization patch successfully written to app.py!")
