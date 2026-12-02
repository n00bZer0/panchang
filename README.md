# Drik Panchang & Patra Generator 🕉️

A production-grade Hindu Vedic Almanac (Panchangam) web application built with **Python Flask** and a **React single-page frontend**.

---

## Features

### Astronomical Engine
- **Lahiri Ayanamsha** (Chitrapaksha) — accurate precession formula using Newcomb's constant (50.2564"/year)
- **PyEphem** for high-precision Sun and Moon positions
- **Sidereal longitudes** computed by subtracting Lahiri Ayanamsha from tropical ecliptic longitudes

### Pancha Anga (Five Limbs)
| Anga | Computation |
|------|-------------|
| **Vara** (Day) | Gregorian weekday mapped to Hindu Vara |
| **Tithi** | Moon-Sun longitudinal difference / 12° |
| **Nakshatra** | Moon's sidereal longitude / 13.333° |
| **Yoga** | (Sun + Moon sidereal) / 13.333° |
| **Karana** | Half-tithi, with correct fixed/movable karana logic |

Each element shows **ending time** (computed by forward iteration + binary search to minute-level precision).

### Muhurats
- **Brahma Muhurat** — 96 mins before sunrise, 48 min duration
- **Abhijit Muhurat** — midday ± half-hora
- **Amrit Kaal** — 7th daytime hora
- **Rahu Kaal** — day-of-week indexed inauspicious period
- **Yamaganda** — inauspicious period
- **Gulika Kaal** — inauspicious period

### Three View Modes
1. **Daily Panchang** — Full detail card with all angas, timings, muhurats, planetary positions
2. **Monthly Calendar** — Grid calendar with tithi & nakshatra per day, special day markers
3. **Yearly Patra** — Full 365-day sortable table with CSV export (UTF-8 BOM for Excel) and Print

### UI
- React 18 SPA embedded in a single HTML file (no build step)
- Tailwind CSS (CDN) + Poppins / Noto Sans Devanagari fonts
- **Bilingual** — toggle between English and Hindi/Sanskrit display
- Saffron (#FF9933), deep red (#8B0000), cream (#FFF8E7), gold (#FFD700) color palette
- 50+ built-in cities (India + global) with auto-timezone
- Mobile-first responsive design

---

## Installation & Setup

```bash
# 1. Clone / navigate to project directory
cd g:\panchange

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Run the Flask development server
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

---

## Project Structure

```
panchange/
├── app.py                  # Flask backend + astronomical engine
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── templates/
    └── index.html          # Single-file React + Tailwind frontend
```

---

## API Reference

All endpoints accept `POST` with JSON body and return JSON.

### `POST /api/panchang`
Compute daily Panchang.
```json
{ "date": "2025-01-14", "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata" }
```

### `POST /api/monthly`
Compute monthly calendar.
```json
{ "year": 2025, "month": 1, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata" }
```

### `POST /api/yearly`
Compute full-year patra (slower — processes 365 days).
```json
{ "year": 2025, "lat": 28.6139, "lon": 77.2090, "timezone": "Asia/Kolkata" }
```

---

## Astronomical Notes

- **Ayanamsha Reference Epoch**: JD 2415020.0 (0h UT, 0 Jan 1900 = 31 Dec 1899 noon)
- **Ayanamsha at Epoch**: 22° 27' 59.87" (Lahiri/Chitrapaksha)
- **Precession Rate**: 50.2564" per tropical year (Newcomb's value as used by N.C. Lahiri)
- **Sunrise/Sunset**: -34' horizon (standard atmospheric refraction)
- **Ending Times**: Iterative 10-min step scan + binary search refinement

### Karana Logic
- **Kimstughna** (fixed): Shukla Pratipada 1st half only
- **Shakuni** (fixed): Krishna Chaturdashi 2nd half  
- **Chatushpada** (fixed): Amavasya 1st half
- **Naga** (fixed): Amavasya 2nd half
- **Bava → Vishti** (7 movable karanas): cycle 8 times through the remaining 56 halves

---

## Disclaimer

This application is for **informational and educational purposes** only. For religious ceremonies and rituals, please consult a qualified Jyotishi or local Panchangam published by recognized Hindu institutions.

---

*शुभं भवतु — May all be auspicious* 🕉️
