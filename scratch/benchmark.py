# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app
import time

print("Testing optimized compute_monthly_panchang...")
t0 = time.time()
m = app.compute_monthly_panchang(2026, 3, 28.6139, 77.209, 'Asia/Kolkata')
t1 = time.time()
print(f"Monthly panchang took: {(t1 - t0)*1000:.1f} ms (Days count: {len(m['days'])})")

print("\nTesting optimized compute_vrats_calendar (365 days)...")
t0 = time.time()
v = app.compute_vrats_calendar(2026, 28.6139, 77.209, 'Asia/Kolkata')
t1 = time.time()
print(f"Vrats calendar took: {(t1 - t0):.2f} seconds (Ekadashis: {len(v['ekadashis'])}, Pradoshs: {len(v['pradoshs'])})")

print("\nTesting optimized compute_yearly_panchang (365 days)...")
t0 = time.time()
y = app.compute_yearly_panchang(2026, 28.6139, 77.209, 'Asia/Kolkata')
t1 = time.time()
print(f"Yearly panchang took: {(t1 - t0):.2f} seconds")
