# -*- coding: utf-8 -*-
import sys

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Cache dictionaries near top of app.py
cache_definitions = """
# ===========================================================================
# ULTRA-FAST HIGH-PERFORMANCE IN-MEMORY CACHE
# ===========================================================================
_PANCHANG_CACHE = {}
_MONTHLY_CACHE = {}
_VRATS_CACHE = {}
_YEARLY_CACHE = {}
_MAX_CACHE_SIZE = 1000

def _get_cache_key(prefix, *args):
    # Round coordinates to 2 decimal places (~1.1 km precision) to maximize cache hits
    normalized = []
    for a in args:
        if isinstance(a, float):
            normalized.append(round(a, 2))
        else:
            normalized.append(str(a))
    return f"{prefix}:" + ":".join(map(str, normalized))
"""

if "_PANCHANG_CACHE = {}" not in content:
    target = 'app = Flask(__name__)'
    content = content.replace(target, target + '\n' + cache_definitions, 1)

# 2. Modify compute_full_panchang signature to accept lite=False
if 'def compute_full_panchang(date_str: str, lat: float, lon: float, tz_name: str) -> dict:' in content:
    content = content.replace(
        'def compute_full_panchang(date_str: str, lat: float, lon: float, tz_name: str) -> dict:',
        'def compute_full_panchang(date_str: str, lat: float, lon: float, tz_name: str, lite: bool = False) -> dict:'
    )

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added cache definitions and lite param to app.py")
