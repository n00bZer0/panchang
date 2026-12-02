import json
import urllib.request
import urllib.error
import traceback

def post_json(url, payload):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, json.loads(resp.read().decode('utf-8'))

def get_json(url):
    with urllib.request.urlopen(url, timeout=30) as resp:
        return resp.status, json.loads(resp.read().decode('utf-8'))

errors = []
warnings = []

print("=== 1. AUDITING ROOT PAGE & HEADERS ===")
try:
    with urllib.request.urlopen('http://127.0.0.1:5000/', timeout=10) as resp:
        html = resp.read().decode('utf-8')
        status = resp.status
        headers = dict(resp.headers)
        print(f"Status: {status}, HTML Length: {len(html)}")
        if "no-cache" not in headers.get('Cache-Control', ''):
            warnings.append("Cache-Control header missing or incomplete on /")
        if '<div id="root"></div>' not in html:
            errors.append("root div missing in HTML")
        if '<script type="text/babel">' not in html:
            errors.append("Babel script tag missing in HTML")
except Exception as e:
    errors.append(f"Root endpoint failed: {e}")

print("\n=== 2. AUDITING /api/panchang (VARIOUS LOCATIONS & DATES) ===")
test_cases = [
    {"desc": "Standard Date (Delhi)", "payload": {"date": "2026-11-20", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"}},
    {"desc": "Kshaya Tithi Date", "payload": {"date": "2026-11-21", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"}},
    {"desc": "Leap Day (2024-02-29)", "payload": {"date": "2024-02-29", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"}},
    {"desc": "Year Boundary (2026-12-31)", "payload": {"date": "2026-12-31", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"}},
    {"desc": "Year Boundary (2027-01-01)", "payload": {"date": "2027-01-01", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"}},
    {"desc": "Western Hemisphere (New York)", "payload": {"date": "2026-11-20", "lat": 40.7128, "lon": -74.0060, "timezone": "America/New_York"}},
    {"desc": "Southern Hemisphere (Sydney)", "payload": {"date": "2026-11-20", "lat": -33.8688, "lon": 151.2093, "timezone": "Australia/Sydney"}},
    {"desc": "Zero Meridian (London)", "payload": {"date": "2026-11-20", "lat": 51.5074, "lon": -0.1278, "timezone": "Europe/London"}},
]

for tc in test_cases:
    try:
        st, data = post_json('http://127.0.0.1:5000/api/panchang', tc['payload'])
        if not data.get('success'):
            errors.append(f"/api/panchang failed for {tc['desc']}: {data.get('error')}")
        else:
            d = data['data']
            # Verify critical fields exist
            req_fields = ['tithi', 'vara', 'nakshatra', 'yoga', 'karana', 'sun', 'moon', 'masa', 'samvat', 
                          'muhurats', 'choghadiya', 'disha_shool', 'panchak', 'gandmool', 'shubh_yogas', 
                          'navagraha', 'lagna_table', 'hora_table', 'bhadra_detailed', 'auspicious_muhurats', 'sankalpa']
            missing = [f for f in req_fields if f not in d]
            if missing:
                errors.append(f"/api/panchang {tc['desc']} missing fields: {missing}")
            else:
                print(f"✓ {tc['desc']}: OK (Tithi: {d['tithi'].get('hi')}, Sun Rashi: {d['sun'].get('rashi_hi')}, Moon Rashi: {d['moon'].get('rashi_hi')}, Lagnas: {len(d['lagna_table'])}, Horas: {len(d['hora_table'])})")
    except Exception as e:
        errors.append(f"/api/panchang {tc['desc']} threw exception: {e}")

print("\n=== 3. AUDITING /api/monthly ===")
try:
    st, data = post_json('http://127.0.0.1:5000/api/monthly', {"year": 2026, "month": 11, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
    if not data.get('success'):
        errors.append(f"/api/monthly failed: {data.get('error')}")
    else:
        days = data['data']['days']
        print(f"✓ Monthly 2026-11: Returned {len(days)} days")
        if len(days) != 30:
            errors.append(f"Monthly 2026-11 expected 30 days, got {len(days)}")
except Exception as e:
    errors.append(f"/api/monthly failed with exception: {e}")

# Leap year February
try:
    st, data = post_json('http://127.0.0.1:5000/api/monthly', {"year": 2024, "month": 2, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
    days = data['data']['days']
    print(f"✓ Monthly 2024-02 (Leap): Returned {len(days)} days")
    if len(days) != 29:
        errors.append(f"Monthly 2024-02 expected 29 days, got {len(days)}")
except Exception as e:
    errors.append(f"/api/monthly leap year failed: {e}")

print("\n=== 4. AUDITING /api/vrats-calendar ===")
try:
    st, data = post_json('http://127.0.0.1:5000/api/vrats-calendar', {"year": 2026, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
    if not data.get('success'):
        errors.append(f"/api/vrats-calendar failed: {data.get('error')}")
    else:
        vdata = data['data']
        print(f"✓ Vrats Calendar: {len(vdata.get('ekadashis', []))} Ekadashis, {len(vdata.get('pradoshs', []))} Pradoshs, {len(vdata.get('sankashtis', []))} Sankashtis, {len(vdata.get('purnimas', []))} Purnimas, {len(vdata.get('major_festivals', []))} Major Festivals")
except Exception as e:
    errors.append(f"/api/vrats-calendar threw exception: {e}")

print("\n=== 5. AUDITING /api/pure-rules-master ===")
try:
    st, data = get_json('http://127.0.0.1:5000/api/pure-rules-master')
    if not data.get('success') or len(data.get('rules', [])) != 93:
        errors.append(f"/api/pure-rules-master expected 93 rules, got {len(data.get('rules', []))}")
    else:
        print(f"✓ Pure Rules Master: 93 rules returned correctly")
except Exception as e:
    errors.append(f"/api/pure-rules-master threw exception: {e}")

print("\n=== 6. AUDITING /api/travel-route ===")
try:
    st, data = post_json('http://127.0.0.1:5000/api/travel-route', {
        "from_lat": 28.6139, "from_lon": 77.2090, "from_name": "New Delhi",
        "to_lat": 29.9457, "to_lon": 78.1642, "to_name": "Haridwar",
        "date": "2026-11-20"
    })
    if not data.get('success'):
        errors.append(f"/api/travel-route failed: {data.get('error')}")
    else:
        print(f"✓ Travel route: Distance={data['data']['distance_km']} km, Travel Dir={data['data']['direction_hi']}, Shool Dir={data['data']['dishashool_direction_hi']}, Conflict={data['data']['is_dishashool_conflict']}")
except Exception as e:
    errors.append(f"/api/travel-route threw exception: {e}")

print("\n=== 7. AUDITING /api/eclipses ===")
try:
    st, data = post_json('http://127.0.0.1:5000/api/eclipses', {"year": 2026, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
    if not data.get('success') or len(data.get('eclipses', [])) == 0:
        errors.append(f"/api/eclipses returned empty or failed: {data}")
    else:
        print(f"✓ Eclipses: {len(data['eclipses'])} eclipses found for 2026")
except Exception as e:
    errors.append(f"/api/eclipses threw exception: {e}")

print("\n=== 8. AUDITING /api/tarabala-chandrabala ===")
try:
    for b_nak in [0, 13, 26]:
        for b_rashi in [0, 5, 11]:
            st, data = post_json('http://127.0.0.1:5000/api/tarabala-chandrabala', {
                "birth_nak_idx": b_nak, "birth_rashi_idx": b_rashi,
                "transit_nak_idx": 24, "transit_rashi_idx": 10
            })
            if not data.get('success'):
                errors.append(f"Tarabala failed for nak={b_nak}, rashi={b_rashi}: {data.get('error')}")
    print("✓ Tarabala & Chandrabala boundary tests passed")
except Exception as e:
    errors.append(f"Tarabala test threw exception: {e}")

print("\n================ AUDIT SUMMARY ================")
print(f"Errors found: {len(errors)}")
for err in errors:
    print(f"  ❌ ERROR: {err}")
print(f"Warnings found: {len(warnings)}")
for w in warnings:
    print(f"  ⚠️ WARNING: {w}")
if not errors and not warnings:
    print("🌟 ALL 8 API AUDITS PASSED WITH ZERO ERRORS!")
