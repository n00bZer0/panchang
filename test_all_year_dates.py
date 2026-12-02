import datetime
import app

print("Testing compute_full_panchang for 365 consecutive days in 2026...")
start_date = datetime.date(2026, 1, 1)
failed_dates = []

for i in range(365):
    d = start_date + datetime.timedelta(days=i)
    d_str = d.strftime("%Y-%m-%d")
    try:
        res = app.compute_full_panchang(d_str, 28.6139, 77.2090, "Asia/Kolkata")
        if not res or "tithi" not in res:
            failed_dates.append((d_str, "Missing tithi in result"))
    except Exception as e:
        failed_dates.append((d_str, str(e)))

print(f"Completed 365 days test. Failures: {len(failed_dates)}")
if failed_dates:
    for fd in failed_dates[:10]:
        print(f"  ❌ {fd[0]}: {fd[1]}")
else:
    print("🌟 100% of 365 days computed without a single error!")
