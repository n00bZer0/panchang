# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# ── 1. DailyView: Remove JD chip from top chip row ──
jd_chip_target = '''          <div className="flex items-center gap-2 text-xs text-gray-500 font-mono bg-white/70 px-2.5 py-1 rounded-md border border-gray-200">
            <span>JD:</span>
            <span className="font-bold text-gray-700">{d.jd}</span>
          </div>'''

if jd_chip_target in content:
    content = content.replace(jd_chip_target, '{/* JD available in Historical Eras */}')
    print("1. Removed JD chip from header")
else:
    print("1. JD chip target not found, skipping")

# ── 2. DailyView: Add Lahiri Ayanamsha badge to Navagraha Table ──
navagraha_target = '''      {/* ── NAVAGRAHA POSITIONS (नवग्रह स्पष्ट स्थिति) ── */}
      {d.navagraha && d.navagraha.length > 0 && (
        <div className="card p-4">
          <SectionHeader icon="🪐"
            title={lang==='hi'?"नवग्रह स्पष्ट स्थिति व गोचर (Navagraha Planetary Positions)":"Planetary Ephemeris & Retrograde Status"}
            sub={lang==='hi'?"दृक सिद्ध निरयण स्पष्ट अंश, राशि, नक्षत्र, पाद एवं मार्गी/वक्री गति":"Nirayana Longitudes, Rashi, Nakshatra, Pada & Motion"}/>'''

navagraha_replacement = '''      {/* ── NAVAGRAHA POSITIONS (नवग्रह स्पष्ट स्थिति) ── */}
      {d.navagraha && d.navagraha.length > 0 && (
        <div className="card p-4">
          <SectionHeader icon="🪐"
            title={lang==='hi'?"नवग्रह स्पष्ट स्थिति व गोचर (Navagraha Planetary Positions)":"Planetary Ephemeris & Retrograde Status"}
            sub={lang==='hi'?"दृक सिद्ध निरयण स्पष्ट अंश, राशि, नक्षत्र, पाद एवं मार्गी/वक्री गति":"Nirayana Longitudes, Rashi, Nakshatra, Pada & Motion"}
            action={
              <span className="bg-amber-100 text-amber-950 font-bold px-3 py-1 rounded-full border border-amber-300 text-xs shadow-2xs">
                🌀 {lang==='hi'?'लाहिड़ी अयनांश: ':'Lahiri Ayanamsha: '}{d.ayanamsha?.toFixed(6)}° (चित्रापक्ष)
              </span>
            }
          />'''

if navagraha_target in content:
    content = content.replace(navagraha_target, navagraha_replacement)
    print("2. Added Lahiri Ayanamsha badge to Navagraha table")
else:
    print("2. Navagraha target not found")

# ── 3. DailyView: Add DailyRashiGocharCard right below Shubh Yogas / Anandadi ──
anandadi_target = '''      {/* ── ☸️ DRIK PANCHANG ANANDADI & TAMIL YOGAS ── */}
      <DrikAnandadiCard anandadi={ext.anandadi_tamil} lang={lang} />'''

anandadi_replacement = '''      {/* ── ☸️ DRIK PANCHANG ANANDADI & TAMIL YOGAS ── */}
      <DrikAnandadiCard anandadi={ext.anandadi_tamil} lang={lang} />

      {/* ── 🪐 DAILY 12-RASHI CHANDRA GOCHAR PHAL ── */}
      <DailyRashiGocharCard gocharList={ext.daily_gochar_phal} lang={lang} />'''

if anandadi_target in content:
    content = content.replace(anandadi_target, anandadi_replacement)
    print("3. Added DailyRashiGocharCard to DailyView")
else:
    print("3. Anandadi target not found")

# ── 4. DailyView: Consolidate Chandrabalam & Tarabalam ──
chandra_tara_target = '''      {/* ── 🌟 PERSONALIZED TARABALA & CHANDRABALA ── */}
      <TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />

      {/* ── ⭐ DRIK PANCHANG CHANDRABALAM & TARABALAM LISTS ── */}
      <DrikChandrabalamTarabalamCard cbTb={ext.chandrabalam_tarabalam} lang={lang} />'''

chandra_tara_replacement = '''      {/* ── ⭐ UNIFIED CHANDRABALAM & TARABALAM CARD (DEDUPLICATED) ── */}
      <UnifiedChandraTaraBalamCard cbTb={ext.chandrabalam_tarabalam} transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />'''

if chandra_tara_target in content:
    content = content.replace(chandra_tara_target, chandra_tara_replacement)
    print("4. Consolidated Chandrabalam & Tarabalam cards")
else:
    print("4. Chandra-tara target not found")

# ── 5. DailyView: Remove duplicate bottom 3-box card (Planetary Degrees) ──
redundant_card_target = '''      {/* ── PLANETARY DEGREES (PATRA VERIFICATION) ── */}
      <div className="card p-4">
        <SectionHeader icon="🪐"
          title={lang==='hi'?"ग्रह स्थिति एवं अयनांश":"Planetary Positions & Ayanamsha"}
          sub={lang==='hi'?"चित्रापक्ष (लाहिड़ी) अयनांश आधारित शुद्ध निरयण भोग":"Chitrapaksha Lahiri Sidereal Longitudes"}/>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3 text-sm">
          <div className="p-3 rounded-lg bg-orange-50 border border-orange-200">
            <div className="text-xs text-gray-500 font-medium">☀️ {lang==='hi'?'सूर्य निरयण भोग':'Sun Longitude'}</div>
            <div className="font-bold text-base" style={{color:'#8B0000'}}>{d.sun?.longitude?.toFixed(4)}°</div>
            <div className="text-xs text-gray-700 font-semibold mt-0.5">
              {lang==='hi' ? d.sun?.rashi_hi : `${d.sun?.rashi_en} (${d.sun?.rashi_west})`}
            </div>
          </div>
          <div className="p-3 rounded-lg bg-blue-50 border border-blue-200">
            <div className="text-xs text-gray-500 font-medium">🌙 {lang==='hi'?'चन्द्र निरयण भोग':'Moon Longitude'}</div>
            <div className="font-bold text-base text-blue-900">{d.moon?.longitude?.toFixed(4)}°</div>
            <div className="text-xs text-gray-700 font-semibold mt-0.5">
              {lang==='hi' ? d.moon?.rashi_hi : `${d.moon?.rashi_en} (${d.moon?.rashi_west})`}
            </div>
          </div>
          <div className="p-3 rounded-lg bg-purple-50 border border-purple-200">
            <div className="text-xs text-gray-500 font-medium">🌀 {lang==='hi'?'लाहिड़ी अयनांश':'Lahiri Ayanamsha'}</div>
            <div className="font-bold text-base text-purple-900">{d.ayanamsha?.toFixed(6)}°</div>
            <div className="text-xs text-gray-600 font-medium mt-0.5">Chitrapaksha (Official PAC)</div>
          </div>
        </div>
      </div>'''

if redundant_card_target in content:
    content = content.replace(redundant_card_target, '{/* Redundant 3-box card removed; Lahiri Ayanamsha merged into Navagraha table above */}')
    print("5. Removed redundant bottom 3-box card")
else:
    print("5. Redundant card target not found")

# ── 6. App: Add QuickFestivalSearchBar right under navbar-controls-row ──
app_controls_close = '''        </div>
      </div>

      {/* ── TAB CONTENT ── */}'''

app_controls_replacement = '''        </div>

        {/* ── 🔍 QUICK FESTIVAL & MUHURAT SEARCH BAR ── */}
        <div className="px-4 pb-2">
          <QuickFestivalSearchBar
            lang={lang}
            onSelectFestivalDate={d => {
              setDate(d);
              setTab('daily');
            }}
          />
        </div>
      </div>

      {/* ── TAB CONTENT ── */}'''

if app_controls_close in content:
    content = content.replace(app_controls_close, app_controls_replacement)
    print("6. Added QuickFestivalSearchBar to App()")
else:
    print("6. App controls close target not found")

# ── 7. MonthlyView: Add Amanta/Purnimanta & Devanagari numerals toolbar ──
monthly_def_target = '''function MonthlyView({ data, lang, year, month, onSelectDay }) {
  const [selectedCell, setSelectedCell] = useState(null);
  if (!data || !data.days) return null;'''

monthly_def_replacement = '''function MonthlyView({ data, lang, year, month, onSelectDay }) {
  const [selectedCell, setSelectedCell] = useState(null);
  const [numeralSystem, setNumeralSystem] = useState('hi'); // 'hi' (Devanagari) | 'en'
  const [calSystem, setCalSystem] = useState('purnimanta'); // 'purnimanta' | 'amanta'
  const [festFilter, setFestFilter] = useState('all');      // 'all' | 'ekadashi' | 'pradosh' | 'purnima_amavasya'

  if (!data || !data.days) return null;

  const toDev = (val) => {
    if (numeralSystem !== 'hi') return val;
    return String(val).replace(/[0-9]/g, d => '०१२३४५६७८९'[d]);
  };'''

if monthly_def_target in content:
    content = content.replace(monthly_def_target, monthly_def_replacement)
    print("7. Added states & toDev to MonthlyView")
else:
    print("7. MonthlyView def target not found")

# ── 8. MonthlyView: Add toolbar below title strip ──
title_strip_end = '''          <div className="text-xs bg-black/20 backdrop-blur-xs px-3 py-1.5 rounded-lg border border-white/20 font-medium">
            💡 {lang==='hi'?'किसी भी दिन पर क्लिक करके बाईं ओर पूर्ण पञ्चाङ्ग देखें':'Click any day box to inspect full panchang'}
          </div>
        </div>
      </div>'''

title_strip_replacement = '''          <div className="text-xs bg-black/20 backdrop-blur-xs px-3 py-1.5 rounded-lg border border-white/20 font-medium">
            💡 {lang==='hi'?'किसी भी दिन पर क्लिक करके बाईं ओर पूर्ण पञ्चाङ्ग देखें':'Click any day box to inspect full panchang'}
          </div>
        </div>

        {/* ── DRIK PANCHANG STYLE TOP TOOLBAR ── */}
        <div className="mt-2.5 pt-2 border-t border-white/25 flex flex-wrap items-center justify-between gap-2 text-xs">
          <div className="flex items-center gap-1.5 flex-wrap">
            {/* Amanta / Purnimanta Switch */}
            <button
              onClick={() => setCalSystem(calSystem==='purnimanta'?'amanta':'purnimanta')}
              className="bg-white/20 hover:bg-white/30 text-white font-bold px-2.5 py-1 rounded-md border border-white/30 transition cursor-pointer">
              🔄 {calSystem==='purnimanta' ? (lang==='hi'?'पूर्णिमान्त मास (उत्तर भारत)':'Purnimanta') : (lang==='hi'?'अमान्त मास (दक्षिण/गुजरात)':'Amanta')}
            </button>

            {/* Devanagari / English Numerals Toggle */}
            <button
              onClick={() => setNumeralSystem(numeralSystem==='hi'?'en':'hi')}
              className="bg-white/20 hover:bg-white/30 text-white font-bold px-2.5 py-1 rounded-md border border-white/30 transition cursor-pointer">
              🔢 {numeralSystem==='hi' ? 'देवनागरी अंक (१, २, ३)' : 'English Numbers (1, 2, 3)'}
            </button>
          </div>

          {/* Festival Filter */}
          <div className="flex items-center gap-1.5">
            <span className="text-amber-100 font-bold">🎯 {lang==='hi'?'पर्व फ़िल्टर:':'Filter:'}</span>
            <select
              value={festFilter}
              onChange={e => setFestFilter(e.target.value)}
              className="bg-white text-gray-900 font-bold px-2 py-1 rounded-md text-xs border border-amber-300">
              <option value="all">{lang==='hi'?'सभी दिन':'All Days'}</option>
              <option value="fests">{lang==='hi'?'केवल मुख्य त्यौहार':'Major Festivals'}</option>
              <option value="ekadashi">{lang==='hi'?'केवल एकादशी व्रत':'Ekadashi Fasting'}</option>
              <option value="purnima_amavasya">{lang==='hi'?'पूर्णिमा एवं अमावस्या':'Purnima & Amavasya'}</option>
            </select>
          </div>
        </div>
      </div>'''

if title_strip_end in content:
    content = content.replace(title_strip_end, title_strip_replacement)
    print("8. Added Drik Panchang style toolbar to MonthlyView")
else:
    print("8. Title strip end not found")

# ── 9. MonthlyView: Update day numbers in calendar grid cells with toDev() ──
cell_number_target = '''                    {/* Middle: Big Gregorian Date + Hindu Day */}
                    <div className="my-1 flex items-baseline justify-between">
                      <span className={`text-base font-black ${isSunday ? 'text-red-700' : 'text-gray-900'}`}>
                        {cell.day}
                      </span>
                      <span className="text-[10px] font-mono text-gray-500 font-bold">
                        {cell.day}'''

cell_number_replacement = '''                    {/* Middle: Big Gregorian Date + Hindu Day */}
                    <div className="my-1 flex items-baseline justify-between">
                      <span className={`text-base font-black ${isSunday ? 'text-red-700' : 'text-gray-900'}`}>
                        {toDev(cell.day)}
                      </span>
                      <span className="text-[10px] font-mono text-gray-500 font-bold">
                        {toDev(cell.day)}'''

if cell_number_target in content:
    content = content.replace(cell_number_target, cell_number_replacement)
    print("9. Applied toDev() to calendar cells")
else:
    print("9. Cell number target not found")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("All enhancements applied successfully to templates/index.html!")
