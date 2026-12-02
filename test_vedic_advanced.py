import swisseph as swe
import datetime
import pytz

# Test Lagna table computation
swe.set_sid_mode(swe.SIDM_LAHIRI)

def get_lagna_table(year, month, day, sr_hour, sr_min, lat, lon, tz_str):
    tz = pytz.timezone(tz_str)
    # Start at sunrise local time
    dt_sr = tz.localize(datetime.datetime(year, month, day, sr_hour, sr_min))
    dt_end = dt_sr + datetime.timedelta(hours=24)
    
    # 12 Rashi names
    RASHIS_HI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"]
    RASHIS_EN = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    NATURE = ["चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)", "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)",
              "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)", "चर (गतिमान)", "स्थिर (शुभ)", "द्विस्वभाव (मध्यम)"]

    # Sample every 2 minutes across 24 hours to find exact transitions
    transitions = []
    curr_dt = dt_sr
    
    def get_lagna_at(dt):
        dt_utc = dt.astimezone(pytz.utc)
        hour_decimal = dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0
        jd = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day, hour_decimal)
        res, ascmc = swe.houses_ex(jd, lat, lon, b'P', swe.FLG_SIDEREAL)
        asc = ascmc[0] % 360.0
        rashi_idx = int(asc // 30)
        deg_in_rashi = asc % 30
        return rashi_idx, deg_in_rashi, asc

    prev_rashi, _, _ = get_lagna_at(curr_dt)
    cur_start_dt = curr_dt
    
    step_minutes = 2
    steps = int((24 * 60) / step_minutes) + 5
    
    for i in range(1, steps):
        t = dt_sr + datetime.timedelta(minutes=i * step_minutes)
        if t > dt_end:
            break
        r_idx, _, _ = get_lagna_at(t)
        if r_idx != prev_rashi:
            # Transition occurred between t - step_minutes and t
            # Binary search to within 10 seconds
            t_low = t - datetime.timedelta(minutes=step_minutes)
            t_high = t
            for _ in range(7):
                t_mid = t_low + (t_high - t_low) / 2
                mid_r, _, _ = get_lagna_at(t_mid)
                if mid_r == prev_rashi:
                    t_low = t_mid
                else:
                    t_high = t_mid
            trans_dt = t_high
            transitions.append({
                "rashi_idx": prev_rashi,
                "rashi_hi": RASHIS_HI[prev_rashi],
                "rashi_en": RASHIS_EN[prev_rashi],
                "nature": NATURE[prev_rashi],
                "start": cur_start_dt.strftime("%H:%M"),
                "end": trans_dt.strftime("%H:%M"),
                "duration_min": int((trans_dt - cur_start_dt).total_seconds() / 60)
            })
            prev_rashi = r_idx
            cur_start_dt = trans_dt
            
    # Add final lagna until next sunrise
    transitions.append({
        "rashi_idx": prev_rashi,
        "rashi_hi": RASHIS_HI[prev_rashi],
        "rashi_en": RASHIS_EN[prev_rashi],
        "nature": NATURE[prev_rashi],
        "start": cur_start_dt.strftime("%H:%M"),
        "end": dt_end.strftime("%H:%M"),
        "duration_min": int((dt_end - cur_start_dt).total_seconds() / 60)
    })
    return transitions

res = get_lagna_table(2026, 11, 20, 6, 46, 28.6139, 77.2090, "Asia/Kolkata")
print(f"Computed {len(res)} Lagna transitions:")
for l in res[:4]:
    print(f"  {l['rashi_hi']} ({l['rashi_en']}): {l['start']} - {l['end']} ({l['duration_min']} min, {l['nature']})")
