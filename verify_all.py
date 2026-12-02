import urllib.request
import json

base = "http://127.0.0.1:5000"

def post(endpoint, data):
    req = urllib.request.Request(
        f"{base}{endpoint}",
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    res = urllib.request.urlopen(req)
    return json.loads(res.read().decode("utf-8"))

print("1. Testing GET / ...")
resp = urllib.request.urlopen(f"{base}/")
assert resp.status == 200
print("   GET / OK (200)")

print("\n2. Testing Daily Panchang for 2026-11-20 (Kshaya Devutthana Ekadashi)...")
p20 = post("/api/panchang", {"date": "2026-11-20", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
assert p20["success"]
d20 = p20["data"]
print("   Date:", d20["date"], d20["vara"]["hi"])
print("   Sunrise Tithi:", d20["tithi"]["hi"], "Ends:", d20["tithi"]["ends"])
print("   Festivals:", [f["hi"] for f in d20["special_days"]])
print("   Vrat Info:", d20["vrat_info"]["fast_name_hi"], "| Fast Day:", d20["vrat_info"]["is_fast_day"])
assert any("एकादशी" in f["hi"] for f in d20["special_days"]), "Devutthana Ekadashi must be present on Nov 20!"

print("\n3. Testing Daily Panchang for 2026-11-21 (Ekadashi Parana & Tulsi Vivah)...")
p21 = post("/api/panchang", {"date": "2026-11-21", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
assert p21["success"]
d21 = p21["data"]
print("   Date:", d21["date"], d21["vara"]["hi"])
print("   Sunrise Tithi:", d21["tithi"]["hi"], "Ends:", d21["tithi"]["ends"])
print("   Festivals:", [f["hi"] for f in d21["special_days"]])
print("   Parana Day:", d21["vrat_info"]["is_parana_day"], "| Parana:", d21["vrat_info"]["parana_for_hi"], "| Window:", d21["vrat_info"]["parana_window"])
assert d21["vrat_info"]["is_parana_day"], "Nov 21 must be Ekadashi Parana Day!"

print("\n4. Testing Monthly Calendar API for Nov 2026...")
pm = post("/api/monthly", {"year": 2026, "month": 11, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
assert pm["success"]
print("   Month days count:", len(pm["data"]["days"]))
day20 = next(d for d in pm["data"]["days"] if d["day"] == 20)
print("   Day 20 Vrat:", day20.get("vrat_info", {}).get("fast_name_hi"))

print("\n5. Testing /api/vrats-calendar API for 2026...")
pvr = post("/api/vrats-calendar", {"year": 2026, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata"})
assert pvr["success"]
vr = pvr["data"]
print("   Total Ekadashis in 2026:", len(vr["ekadashis"]))
print("   Total Pradoshs in 2026:", len(vr["pradoshs"]))
print("   Total Sankashtis in 2026:", len(vr["sankashtis"]))
print("   Total Purnimas & Amavasyas:", len(vr["purnimas"]) + len(vr["amavasyas"]))
print("   Total Major Festivals:", len(vr["major_festivals"]))

print("\n6. Testing /api/travel-route API (Delhi to Haridwar)...")
ptr = post("/api/travel-route", {
    "from_lat": 28.6139, "from_lon": 77.2090,
    "to_lat": 29.9457, "to_lon": 78.1642,
    "date": "2026-11-21", "timezone": "Asia/Kolkata"
})
assert ptr["success"]
tr = ptr["data"]
print("   Distance:", tr["distance_km"], "km")
print("   Bearing:", tr["bearing_deg"], "deg | Direction:", tr["direction_hi"])
print("   Today's Disha Shool:", tr["dishashool_direction_hi"])
print("   Conflict:", tr["is_dishashool_conflict"])
print("   Remedy:", tr["remedy_hi"])
print("   Chandra Nivas:", tr["chandra_nivas_hi"], "| Shubh:", tr["is_chandra_shubh"])

print("\n✅ ALL TESTS PASSED WITH 100% SUCCESS!")
