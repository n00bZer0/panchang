# -*- coding: utf-8 -*-
with open("app.py", "r", encoding="utf-8") as f:
    text = f.read()

route_code = """
@app.route("/api/cabinet-impact", methods=["POST"])
def api_cabinet_impact():
    try:
        data = request.get_json(force=True)
        rashi_idx = data.get("rashi_idx")
        dob = data.get("dob")
        tob = data.get("tob")
        samvat = int(data.get("samvat", 2083))
        
        calculated_from = "rashi"
        lagna_info = None
        
        if dob and tob:
            import kundali_engine
            lat = float(data.get("lat", 28.6139))
            lon = float(data.get("lon", 77.2090))
            tz_name = data.get("timezone", "Asia/Kolkata")
            # Strip seconds if present (HH:MM)
            t_clean = tob.strip()
            if len(t_clean) > 5:
                t_clean = t_clean[:5]
            k_res = kundali_engine.compute_kundali(dob.strip(), t_clean, lat, lon, tz_name)
            lagna_info = k_res.get("lagna")
            for p in k_res.get("planets", []):
                if "Moon" in p.get("name_en", "") or "चन्द्र" in p.get("name_hi", ""):
                    rashi_idx = p.get("rashi_idx", 0)
                    calculated_from = "dob"
                    break

        if rashi_idx is None:
            rashi_idx = 0
            
        import drik_core_engine as dce
        impact = dce.calculate_cabinet_personal_impact(int(rashi_idx), samvat)
        impact["calculated_from"] = calculated_from
        impact["lagna_info"] = lagna_info
        
        return jsonify({"success": True, "data": impact})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400
"""

if "/api/cabinet-impact" not in text:
    target = 'if __name__ == "__main__":'
    text = text.replace(target, route_code + "\n" + target, 1)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Added /api/cabinet-impact endpoint to app.py successfully!")
