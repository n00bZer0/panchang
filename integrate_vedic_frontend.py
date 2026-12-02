# -*- coding: utf-8 -*-
import re

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

with open('vedic_components_generated.jsx', 'r', encoding='utf-8') as f:
    new_components = f.read()

# 1. Insert new components right above function DailyView
daily_view_pattern = "// ─────────────────────────────────────────────\n// DAILY PANCHANG VIEW\n// ─────────────────────────────────────────────\nfunction DailyView"
if daily_view_pattern in content:
    content = content.replace(daily_view_pattern, new_components + "\n" + daily_view_pattern, 1)
    print("✓ Successfully inserted new components above DailyView")
else:
    print("✗ DailyView pattern not found!")

# 2. Add SankalpaCard right after Daily Panchang Header card in DailyView
header_card_end = """        <div className="flex flex-wrap gap-4 mt-3 pt-3 border-t border-white/20 text-xs font-medium">
          <div><span className="opacity-75">मास:</span> <strong>{d.masa?.hi}</strong></div>
          <div><span className="opacity-75">ऋतु:</span> <strong>{d.ritu?.hi}</strong></div>
          <div><span className="opacity-75">अयन:</span> <strong>{d.ayana?.hi}</strong></div>
          <div className="font-mono opacity-60">JD: {d.jd}</div>
        </div>
      </div>"""

sankalpa_insert = """
      {/* ── 🪷 DAILY VEDIC SANKALPA MANTRA ── */}
      <SankalpaCard sankalpa={d.sankalpa} lang={lang} />"""

if header_card_end in content:
    content = content.replace(header_card_end, header_card_end + sankalpa_insert, 1)
    print("✓ Successfully inserted SankalpaCard in DailyView")
else:
    print("✗ header_card_end not found!")

# 3. Replace simple Bhadra text with BhadraDetailedCard
old_bhadra = """          {/* Bhadra (Vishti) Status */}
          {d.karana && (
            <div className={`mt-3 text-xs p-2 rounded-lg font-semibold flex items-center gap-2 ${d.karana.en === 'Vishti' ? 'bg-red-100 text-red-800 border border-red-300' : 'bg-green-100 text-green-800'}`}>
              <span>🛡️</span>
              <span>
                {d.karana.en === 'Vishti'
                  ? (lang==='hi' ? `⚠️ भद्रा सक्रिय है (${d.karana.ends || 'तय समय'} तक) - शुभ कार्य वर्जित हैं!` : `⚠️ Bhadra (Vishti Karana) Active until ${d.karana.ends}!`)
                  : (lang==='hi' ? 'भद्रा विचार: भद्रा नहीं है (शुभ)' : 'Bhadra: Not Active (Auspicious)')}
              </span>
            </div>
          )}"""

new_bhadra = """          {/* ── 🛡️ DETAILED BHADRA ANALYSIS & THREE LOKAS ── */}
          <BhadraDetailedCard bhadra={d.bhadra_detailed} lang={lang} />"""

if old_bhadra in content:
    content = content.replace(old_bhadra, new_bhadra, 1)
    print("✓ Successfully replaced simple Bhadra with BhadraDetailedCard")
else:
    print("✗ old_bhadra pattern not found verbatim, checking normalized...")

# 4. Insert AuspiciousMuhuratsCard, LagnaTableCard, HoraTableCard, TarabalaCard in DailyView
# Find where Choghadiya ends or before Planetary Positions
choghadiya_end = """      {/* ── CHOGHADIYA (DAY & NIGHT) ── */}
      {d.choghadiya && (
        <ChoghadiyaCard choghadiya={d.choghadiya} lang={lang}/>
      )}"""

new_sections_insert = """
      {/* ── ✨ AUSPICIOUS SAMSKARA & ACTION MUHURATS ── */}
      <AuspiciousMuhuratsCard muhurats={d.auspicious_muhurats} lang={lang} />

      {/* ── 🏛️ 24-HOUR LAGNA TRANSITIONS TABLE ── */}
      <LagnaTableCard lagnas={d.lagna_table} lang={lang} />

      {/* ── ⏱️ 24-HOUR HORA TABLE ── */}
      <HoraTableCard horas={d.hora_table} lang={lang} />

      {/* ── 🌟 PERSONALIZED TARABALA & CHANDRABALA ── */}
      <TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />"""

if choghadiya_end in content:
    content = content.replace(choghadiya_end, choghadiya_end + new_sections_insert, 1)
    print("✓ Successfully inserted AuspiciousMuhurats, LagnaTable, HoraTable, TarabalaCard into DailyView")
else:
    print("✗ choghadiya_end not found!")

# 5. Add Eclipses tab and Print button to Tab Buttons in header
tabs_pattern = """          <button onClick={() => setTab('yearly')} className={`btn-tab ${tab==='yearly'?'active':''}`}>
            📜 {lang==='hi'?'वार्षिक पत्रा':'Yearly Patra'}
          </button>
        </div>"""

new_tabs = """          <button onClick={() => setTab('yearly')} className={`btn-tab ${tab==='yearly'?'active':''}`}>
            📜 {lang==='hi'?'वार्षिक पत्रा':'Yearly Patra'}
          </button>
          <button onClick={() => setTab('eclipses')} className={`btn-tab ${tab==='eclipses'?'active':''}`}>
            🌒 {lang==='hi'?'सूर्य व चन्द्र ग्रहण':'Eclipses'}
          </button>
          <button onClick={() => window.print()} className="btn-tab bg-yellow-100 hover:bg-yellow-200 text-yellow-950 border border-yellow-300 font-bold">
            🖨️ {lang==='hi'?'पत्रा प्रिंट':'Print Patra'}
          </button>
        </div>"""

if tabs_pattern in content:
    content = content.replace(tabs_pattern, new_tabs, 1)
    print("✓ Successfully added Eclipses tab and Print button")
else:
    print("✗ tabs_pattern not found!")

# 6. Add Eclipses view conditional in main App body
yearly_view_call = """      {tab === 'yearly' && (
        <YearlyView data={yearlyData} lang={lang} year={monthYear.year}/>
      )}"""

eclipses_view_insert = """
      {tab === 'eclipses' && (
        <EclipsesView year={monthYear.year} lat={activeLat} lon={activeLon} tz={activeTz} lang={lang}/>
      )}"""

if yearly_view_call in content:
    content = content.replace(yearly_view_call, yearly_view_call + eclipses_view_insert, 1)
    print("✓ Successfully added EclipsesView render block in App")
else:
    print("✗ yearly_view_call not found!")

# 7. Add print stylesheet in <style> tag
print_css = """
    @media print {
      body { background: white !important; color: black !important; }
      .btn-tab, input, select, button, .no-print { display: none !important; }
      .card { box-shadow: none !important; border: 1px solid #c48a30 !important; page-break-inside: avoid; }
      header { border-bottom: 2px solid #8b0000 !important; }
    }
"""
if "</style>" in content:
    content = content.replace("</style>", print_css + "\n    </style>", 1)
    print("✓ Successfully added @media print stylesheet")

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated templates/index.html saved successfully.")
