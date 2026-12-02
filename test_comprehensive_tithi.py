import ephem, pytz, math
from datetime import datetime, timedelta
import app

def find_boundary_precise(obs_base, target_deg):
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


def compute_comprehensive_tithi(local_date, sunrise_utc, lat, lon, tz, tithi_idx, tithi_frac, tithi_end):
    rise_set_tom = app.get_rise_set(local_date + timedelta(days=1), lat, lon, tz)
    sr_tom_utc = rise_set_tom.get("sunrise")
    
    local_midnight = tz.localize(datetime(local_date.year, local_date.month, local_date.day, 0, 0, 0))
    obs_mid = app.make_observer(local_midnight.astimezone(pytz.utc), lat, lon)
    s_mid, m_mid, _, _ = app.get_sidereal_positions(obs_mid)
    mid_idx = int(((m_mid - s_mid) % 360.0) / 12.0) % 30
    
    obs_sr = app.make_observer(sunrise_utc, lat, lon)
    
    # Check if a prior tithi ended between 00:00 and sunrise today
    prev_tithi = None
    if mid_idx != tithi_idx:
        p_name_en, p_name_hi = app.TITHI_NAMES[mid_idx]
        p_paksha_en, p_paksha_hi = ("Shukla", "शुक्ल") if mid_idx < 15 else ("Krishna", "कृष्ण")
        target_p = ((mid_idx + 1) * 12.0) % 360.0
        end_p_ephem = find_boundary_precise(obs_mid, target_p)
        dt_p = ephem.Date(end_p_ephem).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
        prev_tithi = {
            "index": mid_idx,
            "en": p_name_en,
            "hi": p_name_hi,
            "paksha_en": p_paksha_en,
            "paksha_hi": p_paksha_hi,
            "ends": dt_p.strftime("%H:%M"),
            "note_hi": f"आज प्रातः सूर्योदय पूर्व {dt_p.strftime('%H:%M')} तक {p_name_hi} व्याप्त थी।",
            "note_en": f"{p_name_en} prevailed until {dt_p.strftime('%H:%M')} before sunrise."
        }

    # Check tomorrow sunrise tithi
    is_vriddhi = False
    tom_idx = None
    if sr_tom_utc:
        obs_tom = app.make_observer(sr_tom_utc, lat, lon)
        s_tom, m_tom, _, _ = app.get_sidereal_positions(obs_tom)
        tom_idx = int(((m_tom - s_tom) % 360.0) / 12.0) % 30
        if tom_idx == tithi_idx:
            is_vriddhi = True

    # Check subsequent tithi
    next_tithi = None
    is_kshaya = False
    
    # If current tithi ends before tomorrow sunrise
    target_1 = ((tithi_idx + 1) * 12.0) % 360.0
    end_date_1 = find_boundary_precise(obs_sr, target_1)
    dt1 = ephem.Date(end_date_1).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
    
    # If dt1 is before tomorrow sunrise, next tithi starts at dt1
    if sr_tom_utc and dt1 < sr_tom_utc.astimezone(tz):
        t1_idx = (tithi_idx + 1) % 30
        t1_name_en, t1_name_hi = app.TITHI_NAMES[t1_idx]
        t1_paksha_en, t1_paksha_hi = ("Shukla", "शुक्ल") if t1_idx < 15 else ("Krishna", "कृष्ण")
        
        obs_t1 = app.make_observer(dt1.astimezone(pytz.utc), lat, lon)
        target_2 = ((t1_idx + 1) * 12.0) % 360.0
        end_date_2 = find_boundary_precise(obs_t1, target_2)
        dt2 = ephem.Date(end_date_2).datetime().replace(tzinfo=pytz.utc).astimezone(tz)
        
        # Check if t1 ends before tomorrow sunrise -> Kshaya!
        if dt2 < sr_tom_utc.astimezone(tz):
            is_kshaya = True
            
        ends_str = dt2.strftime("%H:%M")
        if dt2.date() == local_date + timedelta(days=1):
            ends_str += " (Next Day)"
        elif dt2.date() > local_date + timedelta(days=1):
            ends_str += dt2.strftime(", %b %d")
            
        next_tithi = {
            "index": t1_idx,
            "en": t1_name_en,
            "hi": t1_name_hi,
            "paksha_en": t1_paksha_en,
            "paksha_hi": t1_paksha_hi,
            "starts": dt1.strftime("%H:%M"),
            "ends": ends_str,
            "ends_raw": dt2.strftime("%Y-%m-%d %H:%M"),
            "is_kshaya": is_kshaya
        }

    # Day timeline array
    timeline = []
    if prev_tithi:
        timeline.append({
            "name_hi": prev_tithi["hi"],
            "name_en": prev_tithi["en"],
            "span_hi": f"मध्यरात्रि से प्रातः {prev_tithi['ends']} तक",
            "span_en": f"Midnight to {prev_tithi['ends']}",
            "type": "पूर्व तिथि (Prior)",
            "badge": "प्रातः काल"
        })
    
    t0_name_en, t0_name_hi = app.TITHI_NAMES[tithi_idx]
    t0_paksha_en, t0_paksha_hi = ("Shukla", "शुक्ल") if tithi_idx < 15 else ("Krishna", "कृष्ण")
    t0_start_str = f"प्रातः {prev_tithi['ends']}" if prev_tithi else "सूर्योदय"
    timeline.append({
        "name_hi": t0_name_hi,
        "name_en": t0_name_en,
        "span_hi": f"{t0_start_str} से {tithi_end} तक",
        "span_en": f"{t0_start_str} to {tithi_end}",
        "type": "सूर्योदय कालीन (Udaya Tithi)",
        "badge": "मुख्य तिथि"
    })
    
    if next_tithi:
        timeline.append({
            "name_hi": next_tithi["hi"],
            "name_en": next_tithi["en"],
            "span_hi": f"प्रातः {next_tithi['starts']} से {next_tithi['ends']} तक",
            "span_en": f"{next_tithi['starts']} to {next_tithi['ends']}",
            "type": "तदुपरान्त तिथि (Subsequent)",
            "badge": "क्षय तिथि" if next_tithi["is_kshaya"] else "आगामी तिथि",
            "is_kshaya": next_tithi["is_kshaya"]
        })

    # Detailed Vedic explanation
    explanation_hi = ""
    explanation_en = ""
    if next_tithi and next_tithi["is_kshaya"]:
        explanation_hi = (
            f"आज सूर्योदय के समय {t0_name_hi} तिथि थी (समाप्ति: {tithi_end})। ठीक {next_tithi['starts']} बजे "
            f"{next_tithi['hi']} तिथि प्रारम्भ होकर अगले दिन प्रातः {next_tithi['ends']} तक रहेगी। "
            f"चूँकि {next_tithi['hi']} कल के सूर्योदय से पूर्व ही समाप्त हो रही है (किसी भी सूर्योदय को स्पर्श नहीं करती), "
            f"अतः इसे ज्योतिष में 'क्षय तिथि' (Kshaya Tithi) कहते हैं। शास्त्रानुसार इस तिथि का उपवास व व्रत आज ही मान्य है।"
        )
        explanation_en = (
            f"At sunrise, {t0_name_en} prevailed until {tithi_end}. Thereafter, {next_tithi['en']} begins at {next_tithi['starts']} "
            f"and ends at {next_tithi['ends']} (before tomorrow's sunrise). Because it does not touch any sunrise, it is a "
            f"'Kshaya Tithi' (Skipped Tithi). Its fasting observance is performed today."
        )
    elif is_vriddhi:
        explanation_hi = f"आज {t0_name_hi} तिथि की 'वृद्धि' (Vriddhi Tithi) है, यह आज और कल दोनों दिन सूर्योदय को स्पर्श कर रही है।"
        explanation_en = f"{t0_name_en} is a 'Vriddhi Tithi', spanning across two consecutive sunrises."
    elif prev_tithi:
        explanation_hi = (
            f"आज मध्यरात्रि से प्रातः {prev_tithi['ends']} बजे तक {prev_tithi['hi']} व्याप्त थी। "
            f"सूर्योदय के समय {t0_name_hi} तिथि थी जो {tithi_end} तक रहेगी।"
        )
        explanation_en = (
            f"{prev_tithi['en']} was active from midnight until {prev_tithi['ends']}. "
            f"At sunrise, {t0_name_en} prevails until {tithi_end}."
        )
    elif next_tithi:
        explanation_hi = f"आज सूर्योदय के समय {t0_name_hi} तिथि थी (समाप्ति: {tithi_end})। तदुपरान्त {next_tithi['hi']} तिथि {next_tithi['starts']} से {next_tithi['ends']} तक रहेगी।"
        explanation_en = f"{t0_name_en} prevails until {tithi_end}, followed by {next_tithi['en']} from {next_tithi['starts']} to {next_tithi['ends']}."
    else:
        explanation_hi = f"आज पूर्ण दिन {t0_name_hi} तिथि व्याप्त है।"
        explanation_en = f"{t0_name_en} prevails for the full day."

    return {
        "index": tithi_idx,
        "en": t0_name_en,
        "hi": t0_name_hi,
        "fraction": round(tithi_frac, 4),
        "ends": tithi_end,
        "paksha_en": t0_paksha_en,
        "paksha_hi": t0_paksha_hi,
        "prev_tithi": prev_tithi,
        "next_tithi": next_tithi,
        "is_kshaya": is_kshaya,
        "is_vriddhi": is_vriddhi,
        "timeline": timeline,
        "explanation_hi": explanation_hi,
        "explanation_en": explanation_en,
    }

tz = pytz.timezone('Asia/Kolkata')
lat, lon = 28.6139, 77.2090

# Test 20 Nov
sr20 = app.get_rise_set(app.date_obj(2026, 11, 20), lat, lon, tz)['sunrise']
res20 = compute_comprehensive_tithi(app.date_obj(2026, 11, 20), sr20, lat, lon, tz, 9, 0.9785, "07:16")
print("=== 20 NOV ===")
import json
print(json.dumps(res20, ensure_ascii=False, indent=2))

# Test 21 Nov
sr21 = app.get_rise_set(app.date_obj(2026, 11, 21), lat, lon, tz)['sunrise']
res21 = compute_comprehensive_tithi(app.date_obj(2026, 11, 21), sr21, lat, lon, tz, 11, 0.02, "04:57 (Next Day)")
print("\n=== 21 NOV ===")
print(json.dumps(res21, ensure_ascii=False, indent=2))
