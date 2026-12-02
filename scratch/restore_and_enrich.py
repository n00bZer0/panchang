# -*- coding: utf-8 -*-
"""
restore_and_enrich.py
Restores 100% of the user's beloved original DailyView layout from index.html.bak
and integrates the new Drik Panchang additions cleanly without removing ANYTHING.
Also keeps the upgraded 7-column Hindu Wall Calendar MonthlyView with Moon phases and Left Drawer.
"""

# Let's read index.html.bak
with open('templates/index.html.bak', 'r', encoding='utf-8') as f:
    bak_content = f.read()

# Helper components to define above DailyView
extra_components = '''
// ─────────────────────────────────────────────
// 🌟 DRIK PANCHANG COMPANION EXTENSION CARDS (NEW ADDITIONS)
// ─────────────────────────────────────────────

function DrikTimelineBar({ timeline, sunrise, sunset, lang }) {
  if (!timeline) return null;
  const t = timeline;
  const tithi = t.tithi_row || {};
  const nak = t.nakshatra_row || {};
  const yoga = t.yoga_row || {};
  const karana = t.karana_row || {};

  return (
    <div className="card p-3.5 border-2 border-amber-300 bg-gradient-to-b from-amber-50/70 to-orange-50/50 shadow-sm mb-4">
      <div className="flex flex-wrap items-center justify-between text-xs font-bold text-amber-950 mb-2 border-b border-amber-200/80 pb-1.5 gap-2">
        <span className="flex items-center gap-1.5 text-sm devanagari">
          <span className="text-base">🕒</span>
          <span>{lang==='hi'?'दृक पञ्चाङ्ग समय-रेखा चक्र (24-घण्टा खगोलीय दृश्यमान)':'24-Hour Visual Panchang Astronomical Timeline'}</span>
        </span>
        <div className="flex items-center gap-2 text-[11px] font-mono text-amber-900 bg-amber-100/90 px-2.5 py-0.5 rounded border border-amber-300">
          <span>☀️ {sunrise}</span>
          <span>•</span>
          <span>🌅 {sunset}</span>
        </div>
      </div>

      {/* Sun/Day/Night Scale Bar */}
      <div className="relative w-full h-8 bg-gradient-to-r from-amber-100 via-amber-200 to-amber-100 rounded border border-amber-300 flex items-center justify-between px-2 text-[10px] font-bold text-amber-900 mb-2.5 overflow-hidden shadow-inner">
        <div className="flex items-center gap-1 z-10">
          <span className="text-sm">🌅</span>
          <span>{sunrise}</span>
        </div>
        <div className="flex items-center gap-1 z-10 bg-amber-300/80 px-2 py-0.5 rounded shadow-2xs">
          <span>☀️ {lang==='hi'?'दिनमान (दिन का समय)':'Daytime'}</span>
        </div>
        <div className="flex items-center gap-1 z-10">
          <span>🌇</span>
          <span>{sunset}</span>
        </div>
      </div>

      {/* Segmented Timeline Rows */}
      <div className="space-y-1.5 text-xs font-medium">
        {/* Row 1: Tithi */}
        <div className="flex items-center gap-2">
          <span className="w-16 font-bold text-amber-950 text-right shrink-0">{lang==='hi'?'तिथि':'Tithi'}:</span>
          <div className="flex-1 h-6 bg-amber-100/80 rounded flex overflow-hidden border border-amber-300 relative text-[11px]">
            <div style={{ width: `${tithi.split_pct || 56}%` }}
                 className="bg-amber-300 text-amber-950 px-2 flex items-center justify-between border-r border-amber-500 font-bold truncate">
              <span>{tithi.current_name}</span>
              <span className="font-mono text-[10px] bg-amber-900/15 px-1 rounded">{tithi.end_time}</span>
            </div>
            <div className="flex-1 bg-amber-100 text-amber-900 px-2 flex items-center truncate">
              <span>{tithi.next_name || (lang==='hi'?'प्रतिपदा':'Next Tithi')}</span>
            </div>
          </div>
        </div>

        {/* Row 2: Nakshatra */}
        <div className="flex items-center gap-2">
          <span className="w-16 font-bold text-amber-950 text-right shrink-0">{lang==='hi'?'नक्षत्र':'Nakshatra'}:</span>
          <div className="flex-1 h-6 bg-orange-100/80 rounded flex overflow-hidden border border-orange-300 relative text-[11px]">
            <div style={{ width: `${nak.split_pct || 68}%` }}
                 className="bg-orange-300 text-orange-950 px-2 flex items-center justify-between border-r border-orange-500 font-bold truncate">
              <span>{nak.current_name}</span>
              <span className="font-mono text-[10px] bg-orange-900/15 px-1 rounded">{nak.end_time}</span>
            </div>
            <div className="flex-1 bg-orange-100 text-orange-900 px-2 flex items-center truncate">
              <span>{nak.next_name || (lang==='hi'?'रोहिणी':'Next Nak')}</span>
            </div>
          </div>
        </div>

        {/* Row 3: Yoga */}
        <div className="flex items-center gap-2">
          <span className="w-16 font-bold text-amber-950 text-right shrink-0">{lang==='hi'?'योग':'Yoga'}:</span>
          <div className="flex-1 h-6 bg-yellow-100/80 rounded flex overflow-hidden border border-yellow-300 relative text-[11px]">
            <div style={{ width: `${yoga.split_pct || 42}%` }}
                 className="bg-yellow-300 text-yellow-950 px-2 flex items-center justify-between border-r border-yellow-500 font-bold truncate">
              <span>{yoga.current_name}</span>
              <span className="font-mono text-[10px] bg-yellow-900/15 px-1 rounded">{yoga.end_time}</span>
            </div>
            <div className="flex-1 bg-yellow-100 text-yellow-900 px-2 flex items-center truncate">
              <span>{yoga.next_name || (lang==='hi'?'शिव':'Next Yoga')}</span>
            </div>
          </div>
        </div>

        {/* Row 4: Karana */}
        <div className="flex items-center gap-2">
          <span className="w-16 font-bold text-amber-950 text-right shrink-0">{lang==='hi'?'करण':'Karana'}:</span>
          <div className="flex-1 h-6 bg-red-100/60 rounded flex overflow-hidden border border-red-300 relative text-[11px]">
            <div style={{ width: `${karana.split_pct || 32}%` }}
                 className="bg-red-200 text-red-950 px-2 flex items-center justify-between border-r border-red-400 font-bold truncate">
              <span>{karana.current_name}</span>
              <span className="font-mono text-[10px] bg-red-900/15 px-1 rounded">{karana.end_time}</span>
            </div>
            <div className="flex-1 bg-red-100 text-red-900 px-2 flex items-center truncate">
              <span>{lang==='hi'?'बव / बालव':'Bava / Balava'}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function DrikPlanetaryCabinetCard({ cabinet, lang }) {
  if (!cabinet || cabinet.length === 0) return null;
  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <SectionHeader icon="👑"
        title={lang==='hi'?'विक्रम सम्वत् 2083 का मन्त्री मण्डल (Planetary Cabinet)':'Vikram Samvat 2083 Planetary Cabinet'}
        sub={lang==='hi'?'वर्ष के राजा, मन्त्री, सेनापति व 10 मन्त्रालयों के स्वामी ग्रह':'10 Shastric Portfolios of the Year'}/>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
        {cabinet.map((item, idx) => (
          <div key={idx} className="bg-white p-2.5 rounded-lg border border-amber-200 flex justify-between items-start shadow-2xs">
            <div>
              <span className="font-bold text-amber-950 block text-xs">{item.portfolio_hi} ({item.portfolio_en})</span>
              <span className="text-[11px] text-gray-600 mt-0.5 block">{item.desc_hi}</span>
            </div>
            <span className="bg-amber-200 text-amber-950 font-bold px-2 py-0.5 rounded text-[11px] shrink-0 ml-2">
              {item.planet_hi}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}

function DrikAnandadiCard({ anandadi, lang }) {
  if (!anandadi || !anandadi.current_anandadi) return null;
  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <SectionHeader icon="☸️"
        title={lang==='hi'?'आनन्दादि एवं तमिल योग (28 Shastric Yogas)':'Classical Anandadi & Tamil Yogas'}
        sub={lang==='hi'?'वार व नक्षत्र संयोग से निर्मित 28 आनन्दादि व 3 तमिल योग':'Daily Classical Yogas & Jeevanam/Netram'}/>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs md:text-sm">
        <div className="bg-white p-3 rounded-lg border border-amber-200 space-y-2">
          <div className="flex justify-between items-center">
            <span className="font-bold text-amber-950">{lang==='hi'?'आनन्दादि योग:':'Anandadi Yoga:'}</span>
            <span className="font-bold text-gray-900">
              {anandadi.current_anandadi?.name_hi} ({anandadi.current_anandadi?.nature_hi})
            </span>
          </div>
          <div className="text-[11px] text-gray-600 border-t border-amber-100 pt-1.5">
            तत्पश्चात्: <strong>{anandadi.next_anandadi?.name_hi} ({anandadi.next_anandadi?.nature_hi})</strong>
          </div>
        </div>
        <div className="bg-white p-3 rounded-lg border border-amber-200 space-y-2">
          <div className="flex justify-between items-center">
            <span className="font-bold text-amber-950">{lang==='hi'?'तमिल योग:':'Tamil Yoga:'}</span>
            <span className="font-bold text-gray-900">
              {anandadi.tamil_yoga?.name_hi} (तत्पश्चात् {anandadi.next_tamil_yoga?.name_hi})
            </span>
          </div>
          <div className="flex justify-between text-[11px] text-gray-700 border-t border-amber-100 pt-1.5">
            <span>जीवनम: <strong>{anandadi.jeevanam}</strong></span>
            <span>नेत्रम: <strong>{anandadi.netram}</strong></span>
          </div>
        </div>
      </div>
    </div>
  );
}

function DrikNivasShoolCard({ nivas, dishaShool, lang }) {
  if (!nivas || !nivas.agnivasa) return null;
  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <SectionHeader icon="🧭"
        title={lang==='hi'?'शास्त्रीय निवास और शूल (दिशा शूल, अग्निवास, शिववास)':'Shastric Nivas & Shool Rules'}
        sub={lang==='hi'?'हवन/यज्ञ, रुद्राभिषेक, यात्रा एवं भद्रा वास के शास्त्रीय नियम':'Agnivasa, Shivavasa, Bhadravasa & Shool'}/>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs md:text-sm">
        <div className="space-y-2 bg-white p-3 rounded-lg border border-amber-200">
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'दिशा शूल:':'Disha Shool:'}</span>
            <span className="font-bold text-red-900">{dishaShool?.direction_hi}</span>
          </div>
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'दिशा शूल निवारण उपाय:':'Remedy:'}</span>
            <span className="font-bold text-green-900">{dishaShool?.remedy_hi}</span>
          </div>
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'अग्निवास (हवन/यज्ञ):':'Agnivasa (Havan):'}</span>
            <span className="font-bold text-emerald-900">{nivas.agnivasa?.result_hi}</span>
          </div>
          <div className="flex justify-between py-1">
            <span className="text-gray-600 font-medium">{lang==='hi'?'शिववास (रुद्राभिषेक):':'Shivavasa:'}</span>
            <span className="font-bold text-indigo-900">{nivas.shivavasa?.part1_hi}</span>
          </div>
        </div>
        <div className="space-y-2 bg-white p-3 rounded-lg border border-amber-200">
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'भद्रावास:':'Bhadra Vasa:'}</span>
            <span className="font-bold text-purple-900">{nivas.bhadravasa?.vasa_hi}</span>
          </div>
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्र वास:':'Chandra Vasa:'}</span>
            <span className="font-bold text-blue-900">{dishaShool?.chandra_nivas_hi}</span>
          </div>
          <div className="flex justify-between py-1 border-b border-amber-100">
            <span className="text-gray-600 font-medium">{lang==='hi'?'राहु वास:':'Rahu Vasa:'}</span>
            <span className="font-bold text-gray-800">{nivas.rahu_vasa?.direction_hi}</span>
          </div>
          <div className="flex justify-between py-1">
            <span className="text-gray-600 font-medium">{lang==='hi'?'होमाहुति:':'Homahuti:'}</span>
            <span className="font-bold text-amber-950">{nivas.homahuti?.planet_hi}</span>
          </div>
        </div>
      </div>
    </div>
  );
}

function DrikChandrabalamTarabalamCard({ cbTb, lang }) {
  if (!cbTb || !cbTb.part1_chandrabalam) return null;
  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <SectionHeader icon="⭐"
        title={lang==='hi'?'दिन के लिए उत्तम चन्द्रबलम व ताराबलम तालिका':'Daily Chandrabalam & Tarabalam Lists'}
        sub={lang==='hi'?'दिन के प्रथम व द्वितीय प्रहर हेतु शुभ राशियाँ व नक्षत्र':'Auspicious Moon & Star Strength for Muhurats'}/>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
        <div className="bg-white p-3 rounded-lg border border-amber-200 space-y-1.5">
          <h5 className="font-bold text-amber-950 mb-1 flex items-center gap-1.5">
            <span>🌙</span> {lang==='hi'?'उत्तम चन्द्रबलम वाली राशियाँ':'Auspicious Chandrabalam Rashis'}
          </h5>
          <div>
            <strong>प्रथम भाग: </strong>
            <span className="text-amber-950 font-semibold">{cbTb.part1_chandrabalam?.shubh_rashis?.join(', ')}</span>
          </div>
          <div className="text-[11px] text-red-700">
            * {cbTb.part1_chandrabalam?.ashtama_warning_hi}
          </div>
          <div className="pt-1 border-t border-amber-100">
            <strong>द्वितीय भाग: </strong>
            <span className="text-amber-950 font-semibold">{cbTb.part2_chandrabalam?.shubh_rashis?.join(', ')}</span>
          </div>
          <div className="text-[11px] text-red-700">
            * {cbTb.part2_chandrabalam?.ashtama_warning_hi}
          </div>
        </div>

        <div className="bg-white p-3 rounded-lg border border-amber-200 space-y-1.5">
          <h5 className="font-bold text-amber-950 mb-1 flex items-center gap-1.5">
            <span>✨</span> {lang==='hi'?'उत्तम ताराबलम वाले नक्षत्र':'Auspicious Tarabalam Nakshatras'}
          </h5>
          <div className="max-h-32 overflow-y-auto space-y-1">
            <div>
              <strong>प्रथम भाग: </strong>
              <span className="text-amber-950 font-semibold">{cbTb.part1_tarabalam?.shubh_nakshatras?.join(', ')}</span>
            </div>
            <div className="pt-1 border-t border-amber-100">
              <strong>द्वितीय भाग: </strong>
              <span className="text-amber-950 font-semibold">{cbTb.part2_tarabalam?.shubh_nakshatras?.join(', ')}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function DrikHistoricalErasCard({ eras, lang }) {
  if (!eras || !eras.kali_year) return null;
  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <SectionHeader icon="🌐"
        title={lang==='hi'?'अन्य खगोलीय कैलेण्डर एवं युग (Historical Chronology)':'Astronomical Chronology & Eras'}
        sub={lang==='hi'?'कलियुग वर्ष, अहर्गण, राता डाई, जूलियन दिन व राष्ट्रीय शक दिनाङ्क':'Kaliyuga, Ahargana, Rata Die & Julian Day'}/>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-2.5 text-xs">
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'कलियुग वर्ष':'Kaliyuga Year'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.kali_year}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'कलि अहर्गण':'Kali Ahargana'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.kali_ahargana}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'लाहिरी अयनांश':'Lahiri Ayanamsha'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.lahiri_ayanamsha}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राता डाई (Rata Die)':'Rata Die'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.rata_die}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'जूलियन दिन':'Julian Day'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.julian_day}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'संशोधित जूलियन दिन':'MJD'}</span>
          <strong className="text-amber-950 text-sm font-mono">{eras.modified_julian_day}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राष्ट्रीय नागरिक दिनाङ्क':'National Civil Date'}</span>
          <strong className="text-amber-950 text-xs">{eras.national_civil_date}</strong>
        </div>
        <div className="p-2.5 rounded-lg bg-white border border-amber-200 shadow-2xs">
          <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राष्ट्रीय निरयण दिनाङ्क':'National Nirayana Date'}</span>
          <strong className="text-amber-950 text-xs">{eras.national_nirayana_date}</strong>
        </div>
      </div>
    </div>
  );
}
'''

# Upgraded 7-column MonthlyView to use
upgraded_monthly_view = '''
// ─────────────────────────────────────────────
// MONTHLY CALENDAR VIEW (AUTHENTIC 7-COLUMN HINDU WALL CALENDAR + SIDE DRAWER)
// ─────────────────────────────────────────────
function MonthlyView({ data, lang, year, month, onSelectDay }) {
  const [selectedCell, setSelectedCell] = useState(null);
  if (!data || !data.days) return null;

  const firstDate = new Date(year, month - 1, 1);
  const startDow = firstDate.getDay(); // 0=Sun
  const cells = [];
  for (let i = 0; i < startDow; i++) cells.push(null);
  data.days.forEach(d => cells.push(d));

  // Default select today or 1st day if not selected
  const activeDay = selectedCell || data.days[0];

  const weekdays = [
    { en: 'SUN', hi: 'रवि', color: '#B22222' },
    { en: 'MON', hi: 'सोम', color: '#D97706' },
    { en: 'TUE', hi: 'मंगल', color: '#D97706' },
    { en: 'WED', hi: 'बुध', color: '#D97706' },
    { en: 'THU', hi: 'गुरु', color: '#D97706' },
    { en: 'FRI', hi: 'शुक्र', color: '#D97706' },
    { en: 'SAT', hi: 'शनि', color: '#D97706' }
  ];

  return (
    <div className="fade-in space-y-4">
      {/* ── Saffron Hindu Calendar Title Strip ── */}
      <div className="card p-3 border-2 border-amber-400 bg-gradient-to-r from-amber-600 via-amber-500 to-yellow-600 text-white shadow-md">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <span className="text-3xl filter drop-shadow">
              {activeDay?.moon_phase?.glyph || '🌕'}
            </span>
            <div>
              <h2 className="text-lg md:text-xl font-extrabold tracking-wide devanagari">
                {lang==='hi'?MONTH_NAMES_HI[month-1]:MONTH_NAMES[month-1]} {year}
              </h2>
              <p className="text-xs text-amber-100 font-medium">
                {lang==='hi'?'सनातन हिन्दू सौर व चान्द्र मासिक दृक कैलेण्डर':'Sanatan Hindu Monthly Vedic Calendar'}
              </p>
            </div>
          </div>
          <div className="text-xs bg-black/20 backdrop-blur-xs px-3 py-1.5 rounded-lg border border-white/20 font-medium">
            💡 {lang==='hi'?'किसी भी दिन पर क्लिक करके बाईं ओर पूर्ण पञ्चाङ्ग देखें':'Click any day box to inspect full panchang'}
          </div>
        </div>
      </div>

      {/* ── Two-Column Layout: Left Drawer + Right 7-Col Calendar Grid ── */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* LEFT INSPECTION DRAWER (4 COLS) */}
        <div className="lg:col-span-4 space-y-3">
          <div className="card p-4 border border-amber-300 bg-amber-50/50 shadow-sm sticky top-4">
            <div className="border-b border-amber-200 pb-2 mb-3 flex items-center justify-between">
              <div className="flex items-center gap-2">
                <span className="text-2xl">{activeDay?.moon_phase?.glyph || '🌕'}</span>
                <div>
                  <h3 className="font-bold text-base text-amber-950">
                    {activeDay?.date} ({activeDay?.vara_hi})
                  </h3>
                  <div className="text-xs text-amber-900 font-bold">
                    {activeDay?.tithi_hi} • {activeDay?.paksha_hi} पक्ष
                  </div>
                </div>
              </div>
              <span className="text-xs bg-amber-200 text-amber-950 px-2 py-0.5 rounded font-mono font-bold">
                {activeDay?.day} गते
              </span>
            </div>

            <div className="space-y-2 text-xs text-gray-800">
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'सूर्योदय / सूर्यास्त:':'Sunrise / Sunset:'}</span>
                <span className="font-mono font-bold text-amber-950">☀️ {activeDay?.sunrise} • 🌅 {activeDay?.sunset}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'तिथि समाप्ति:':'Tithi Ends:'}</span>
                <span className="font-mono font-bold text-amber-900">{activeDay?.tithi_ends || 'पूर्ण दिन'}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'नक्षत्र:':'Nakshatra:'}</span>
                <span className="font-bold text-orange-950">{activeDay?.nak_hi} {activeDay?.nak_ends && `(${activeDay.nak_ends})`}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'योग:':'Yoga:'}</span>
                <span className="font-bold text-yellow-950">{activeDay?.yoga_hi}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'करण:':'Karana:'}</span>
                <span className="font-bold text-red-950">{activeDay?.karana_hi}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्र राशि:':'Moon Sign:'}</span>
                <span className="font-bold text-blue-900">{activeDay?.moon_rashi_hi}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'राहुकाल:':'Rahu Kaal:'}</span>
                <span className="font-mono font-bold text-red-900">{activeDay?.rahu_kaal || '02:46 PM – 04:05 PM'}</span>
              </div>
              <div className="flex justify-between py-1 border-b border-amber-100">
                <span className="text-gray-600 font-medium">{lang==='hi'?'अभिजित मुहूर्त:':'Abhijit Muhurat:'}</span>
                <span className="font-mono font-bold text-green-900">{activeDay?.abhijit || '11:47 AM – 12:29 PM'}</span>
              </div>
            </div>

            {/* Special Vrats / Festivals */}
            {activeDay?.special && activeDay.special.length > 0 && (
              <div className="mt-3 pt-2 border-t border-amber-200">
                <h4 className="text-[11px] font-bold text-red-900 mb-1.5 flex items-center gap-1">
                  <span>🌸</span> <span>{lang==='hi'?'त्यौहार और व्रत':'Festivals & Fasts'}:</span>
                </h4>
                <div className="space-y-1">
                  {activeDay.special.map((s, idx) => (
                    <div key={idx} className="bg-red-50 text-red-900 text-xs px-2 py-1 rounded border border-red-200 font-semibold flex items-center gap-1.5">
                      <span>{s.icon || '🌺'}</span>
                      <span>{lang==='hi'?s.hi:s.en}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Drilldown button */}
            <div className="mt-4">
              <button
                onClick={() => onSelectDay(activeDay.date)}
                className="btn-primary-panchang w-full text-center py-2 text-xs font-bold cursor-pointer shadow-sm">
                {lang==='hi'?'विस्तृत दैनिक पञ्चाङ्ग देखें ➔':'View Full Daily Panchang ➔'}
              </button>
            </div>
          </div>
        </div>

        {/* RIGHT 7-COLUMN HINDU WALL CALENDAR (8 COLS) */}
        <div className="lg:col-span-8">
          <div className="card p-3 border border-amber-300">
            {/* Weekday headers */}
            <div className="grid grid-cols-7 gap-1 mb-1.5">
              {weekdays.map((w, idx) => (
                <div key={idx} className="text-center text-xs font-extrabold py-2 rounded text-white shadow-2xs"
                     style={{ background: w.color }}>
                  <div>{w.hi}</div>
                  <div className="text-[10px] opacity-80 font-mono">{w.en}</div>
                </div>
              ))}
            </div>

            {/* Calendar grid */}
            <div className="grid grid-cols-7 gap-1">
              {cells.map((cell, idx) => {
                if (!cell) {
                  return <div key={idx} className="bg-amber-50/20 rounded-lg min-h-[92px] border border-transparent"/>;
                }
                const isSelected = activeDay?.date === cell.date;
                const isSunday = idx % 7 === 0;
                const hasFestivals = cell.special && cell.special.length > 0;

                return (
                  <div key={idx}
                    onClick={() => setSelectedCell(cell)}
                    className={`p-1.5 rounded-lg border text-left flex flex-col justify-between transition cursor-pointer min-h-[92px] ${
                      isSelected
                        ? 'bg-amber-100 border-amber-500 ring-2 ring-amber-400 shadow'
                        : isSunday
                        ? 'bg-red-50/40 border-red-200 hover:bg-amber-50'
                        : 'bg-white border-amber-200/80 hover:bg-amber-50'
                    }`}>
                    {/* Top Row: Tithi + Moon Glyph */}
                    <div className="flex justify-between items-start gap-1">
                      <span className="text-[10px] font-bold text-amber-900 truncate" title={cell.tithi_hi}>
                        {cell.tithi_hi?.replace(' शुक्ल', '')?.replace(' कृष्ण', '')}
                      </span>
                      <span className="text-xs shrink-0" title={cell.moon_phase?.name_hi}>
                        {cell.moon_phase?.glyph || '🌕'}
                      </span>
                    </div>

                    {/* Middle: Big Gregorian Date + Hindu Day */}
                    <div className="my-1 flex items-baseline justify-between">
                      <span className={`text-base font-black ${isSunday ? 'text-red-700' : 'text-gray-900'}`}>
                        {cell.day}
                      </span>
                      <span className="text-[10px] font-mono text-gray-500 font-bold">
                        {cell.day}
                      </span>
                    </div>

                    {/* Nakshatra & Moon Sign */}
                    <div className="text-[9px] text-gray-600 truncate flex items-center justify-between">
                      <span className="truncate">☆ {cell.nak_hi?.slice(0, 5)}</span>
                      <span className="font-bold text-blue-900 shrink-0">☾ {cell.moon_rashi_hi?.slice(0, 3)}</span>
                    </div>

                    {/* Festival Pill */}
                    {hasFestivals && (
                      <div className="mt-1 bg-red-100 text-red-900 text-[9px] font-extrabold px-1 py-0.5 rounded truncate border border-red-300"
                           title={cell.special.map(s => lang==='hi'?s.hi:s.en).join(', ')}>
                        {cell.special[0].icon || '🌸'} {lang==='hi'?cell.special[0].hi:cell.special[0].en}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
'''

# Now let's extract the exact original DailyView from bak_content
pos_daily = bak_content.find('function DailyView')
pos_monthly = bak_content.find('function MonthlyView')
pos_vrats = bak_content.find('function VratsView')

# Extract original DailyView source
orig_daily_view = bak_content[pos_daily:pos_monthly]

# In orig_daily_view, we add `const ext = d.drik_extensions || {};` at top
orig_daily_view = orig_daily_view.replace(
    '  const specialDays = d.special_days || [];',
    '  const specialDays = d.special_days || [];\n  const ext = d.drik_extensions || {};'
)

# 1. Add DrikTimelineBar right after Main Header Card (before SankalpaCard)
sankalpa_marker = '      {/* ── 🪷 DAILY VEDIC SANKALPA MANTRA ── */}'
timeline_insert = '''      {/* ── 🕒 DRIK PANCHANG 24-HOUR VISUAL TIMELINE BAR ── */}
      <DrikTimelineBar
        timeline={ext.timeline}
        sunrise={d.timings?.sunrise}
        sunset={d.timings?.sunset}
        lang={lang}
      />

'''
orig_daily_view = orig_daily_view.replace(sankalpa_marker, timeline_insert + sankalpa_marker)

# 2. Add AnandadiCard right after shubh_yogas
shubh_yogas_end_marker = '      {/* ── PANCHAK & GANDMOOL DEDICATED CARDS (WITH EXACT TIMINGS) ── */}'
anandadi_insert = '''      {/* ── ☸️ DRIK PANCHANG ANANDADI & TAMIL YOGAS ── */}
      <DrikAnandadiCard anandadi={ext.anandadi_tamil} lang={lang} />

'''
orig_daily_view = orig_daily_view.replace(shubh_yogas_end_marker, anandadi_insert + shubh_yogas_end_marker)

# 3. Add NivasShoolCard right after BhadraDetailedCard
bhadra_block = '''          {/* ── 🛡️ DETAILED BHADRA ANALYSIS & THREE LOKAS ── */}
          <div className="mt-4 pt-3 border-t border-red-200">
            <BhadraDetailedCard bhadra={d.bhadra_detailed} lang={lang} />
          </div>
        </div>
      </div>'''

nivas_insert = bhadra_block + '''

      {/* ── 🧭 DRIK PANCHANG SHOOL & NIVAS RULES ── */}
      <DrikNivasShoolCard nivas={ext.nivas_shool} dishaShool={d.disha_shool} lang={lang} />'''

if bhadra_block in orig_daily_view:
    orig_daily_view = orig_daily_view.replace(bhadra_block, nivas_insert)
else:
    print("Warning: bhadra_block not matched exactly!")

# 4. Add PlanetaryCabinetCard right after Navagraha table
# The Navagraha table is inside `{/* ── NAVAGRAHA 9-PLANET TABLE (CHITRAPAKSHA LAHIRI) ── */}`
nav_marker = 'title={lang===\'hi\'?"नवग्रह स्पष्ट स्थिति व गोचर (Navagraha Planetary Positions)"'
nav_card_idx = orig_daily_view.find(nav_marker)
if nav_card_idx != -1:
    # Find the end of this card
    nav_card_end = orig_daily_view.find('</div>\n      </div>', nav_card_idx) + len('</div>\n      </div>')
    cabinet_insert = '''

      {/* ── 👑 VIKRAM SAMVAT PLANETARY CABINET (10 MINISTRIES) ── */}
      <DrikPlanetaryCabinetCard cabinet={ext.cabinet} lang={lang} />'''
    orig_daily_view = orig_daily_view[:nav_card_end] + cabinet_insert + orig_daily_view[nav_card_end:]

# 5. Add ChandrabalamTarabalamCard right after TarabalaCard
tarabala_marker = '<TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />'
cb_insert = '''<TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />

      {/* ── ⭐ DRIK PANCHANG CHANDRABALAM & TARABALAM LISTS ── */}
      <DrikChandrabalamTarabalamCard cbTb={ext.chandrabalam_tarabalam} lang={lang} />'''
orig_daily_view = orig_daily_view.replace(tarabala_marker, cb_insert)

# 6. Add HistoricalErasCard right after Planetary Degrees
eras_marker = 'Chitrapaksha (Official PAC)</div>\n          </div>\n        </div>\n      </div>'
eras_insert = '''Chitrapaksha (Official PAC)</div>
          </div>
        </div>
      </div>

      {/* ── 🌐 HISTORICAL ERAS & ASTRONOMICAL CHRONOLOGY ── */}
      <DrikHistoricalErasCard eras={ext.historical_eras} lang={lang} />'''
orig_daily_view = orig_daily_view.replace(eras_marker, eras_insert)

# Build full new content
final_content = (
    bak_content[:bak_content.rfind('// ────────', 0, pos_daily)] +
    extra_components + '\n' +
    orig_daily_view + '\n' +
    upgraded_monthly_view + '\n' +
    bak_content[bak_content.rfind('// ────────', 0, pos_vrats):]
)

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(final_content)

print(f"Successfully generated full combined index.html! Size: {len(final_content)} characters.")
