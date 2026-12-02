import ephem, pytz, math
from datetime import datetime, timedelta
import app

def find_precise_boundary(obs_base, target_deg):
    def get_diff(m):
        obs = ephem.Observer()
        obs.lat = obs_base.lat
        obs.lon = obs_base.lon
        obs.pressure = 0
        obs.date = float(obs_base.date) + m / 1440.0
        s, m_pos, _, _ = app.get_sidereal_positions(obs)
        return (m_pos - s) % 360.0

    lo, hi = 0, 1440 * 2
    for m in range(0, 1440 * 2, 5):
        d = get_diff(m)
        diff_from_target = (d - target_deg) % 360.0
        if diff_from_target < 180.0 and (d - target_deg) >= -0.5:
            hi = m
            lo = max(0, m - 5)
            break
            
    for _ in range(16):
        mid = (lo + hi) / 2.0
        d = get_diff(mid)
        prog = (d - target_deg) % 360.0
        if prog < 180.0:
            hi = mid
        else:
            lo = mid
    return ephem.Date(float(obs_base.date) + hi / 1440.0)

def compute_tithi_timeline(local_date, lat, lon, tz):
    rise_set_today = app.get_rise_set(local_date, lat, lon, tz)
    rise_set_tomorrow = app.get_rise_set(local_date + timedelta(days=1), lat, lon, tz)
    
    sr_today_utc = rise_set_today['sunrise']
    sr_tom_utc = rise_set_tomorrow['sunrise']
    
    obs_sr = app.make_observer(sr_today_utc, lat, lon)
    sun_sid, moon_sid, _, _ = app.get_sidereal_positions(obs_sr)
    diff_sr = (moon_sid - sun_sid) % 360.0
    t0_idx = int(diff_sr / 12.0) % 30
    
    obs_tom = app.make_observer(sr_tom_utc, lat, lon)
    s_tom, m_tom, _, _ = app.get_sidereal_positions(obs_tom)
    diff_tom = (m_tom - s_tom) % 360.0
    t_tom_idx = int(diff_tom / 12.0) % 30
    
    # 1. Sunrise Tithi End
    target_1 = ((t0_idx + 1) * 12.0) % 360.0
    end_date_1 = find_precise_boundary(obs_sr, target_1)
    dt1 = ephem.Date(end_date_1).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    
    # Check if t0 ends after tomorrow's sunrise (Vriddhi Tithi)
    is_vriddhi = (t_tom_idx == t0_idx)
    
    t0_name_en, t0_name_hi = app.TITHI_NAMES[t0_idx]
    t0_paksha_en, t0_paksha_hi = ("Shukla", "शुक्ल") if t0_idx < 15 else ("Krishna", "कृष्ण")
    
    # 2. Subsequent Tithi
    t1_idx = (t0_idx + 1) % 30
    t1_name_en, t1_name_hi = app.TITHI_NAMES[t1_idx]
    t1_paksha_en, t1_paksha_hi = ("Shukla", "शुक्ल") if t1_idx < 15 else ("Krishna", "कृष्ण")
    
    obs_t1 = app.make_observer(dt1.astimezone(pytz.utc), lat, lon)
    target_2 = ((t1_idx + 1) * 12.0) % 360.0
    end_date_2 = find_precise_boundary(obs_t1, target_2)
    dt2 = ephem.Date(end_date_2).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    
    # Is t1 Kshaya? (Starts after today sunrise, ends before tomorrow sunrise)
    is_kshaya = (dt2 < sr_tom_utc.astimezone(tz))
    
    # Check also Previous Tithi for today's sunrise (if t0 started just earlier today)
    # E.g. find when t0 started
    target_0 = (t0_idx * 12.0) % 360.0
    # Let's see if t0 started after midnight today
    
    print(f"Date: {local_date}")
    print(f"  Tithi 1 (Sunrise): {t0_name_hi} ({t0_paksha_hi}) -> Ends: {dt1.strftime('%H:%M')}")
    print(f"  Tithi 2 (Subsequent): {t1_name_hi} ({t1_paksha_hi}) -> Starts: {dt1.strftime('%H:%M')}, Ends: {dt2.strftime('%H:%M %b %d')}, Kshaya: {is_kshaya}")
    print(f"  Tomorrow Sunrise Tithi: {app.TITHI_NAMES[t_tom_idx][1]}")

tz = pytz.timezone('Asia/Kolkata')
compute_tithi_timeline(app.date_obj(2026, 11, 20), 28.6139, 77.2090, tz)
compute_tithi_timeline(app.date_obj(2026, 11, 21), 28.6139, 77.2090, tz)
