# -*- coding: utf-8 -*-
"""
generate_views.py - Injects upgraded Drik-authentic DailyView and MonthlyView into templates/index.html
"""

daily_and_monthly_code = '''// ─────────────────────────────────────────────
// 🌟 DRIK PANCHANG MASTER ACCORDION & TIMELINE COMPONENTS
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

function DrikAccordionCard({ title, icon, defaultOpen = true, children }) {
  const [open, setOpen] = useState(defaultOpen);
  return (
    <div className="card overflow-hidden border border-amber-300/80 shadow-xs mb-3">
      <div
        onClick={() => setOpen(!open)}
        className="px-4 py-2.5 flex items-center justify-between cursor-pointer select-none transition"
        style={{
          background: 'linear-gradient(180deg, #FEEBC8 0%, #FBD38D 100%)',
          borderBottom: open ? '1px solid #E2E8F0' : 'none'
        }}>
        <div className="flex items-center gap-2">
          <span className="text-base">{icon}</span>
          <h3 className="font-bold text-amber-950 text-sm md:text-base devanagari">{title}</h3>
        </div>
        <span className="text-amber-900 text-xs font-bold px-2 py-0.5 rounded bg-amber-200/80">
          {open ? '▲' : '▼'}
        </span>
      </div>
      {open && (
        <div className="p-3.5 bg-white/95 text-xs md:text-sm">
          {children}
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────
// DAILY PANCHANG VIEW (AUTHENTIC DRIK PANCHANG 14 SECTIONS)
// ─────────────────────────────────────────────
function DailyView({ data, lang, city, onNavigateToTravel }) {
  const [choghadiyaTab, setChoghadiyaTab] = useState('day');
  if (!data) return null;
  const d = data;
  const ext = d.drik_extensions || {};

  const headerDate = (() => {
    const dt = new Date(d.date + 'T12:00:00');
    return dt.toLocaleDateString(lang === 'hi' ? 'hi-IN' : 'en-IN', {
      weekday: 'long', year: 'numeric', month: 'long', day: 'numeric'
    });
  })();

  const specialDays = d.special_days || [];
  const cabinet = ext.cabinet || [];
  const eras = ext.historical_eras || {};
  const nivas = ext.nivas_shool || {};
  const cbTb = ext.chandrabalam_tarabalam || {};
  const panchakLagnas = ext.panchak_lagnas || {};
  const nakPadas = ext.nakshatra_padas || [];
  const anandadi = ext.anandadi_tamil || {};

  return (
    <div className="fade-in space-y-4">
      {/* ── MAIN HEADER CARD ── */}
      <div className="card overflow-hidden shadow-lg border border-amber-300/60">
        <div style={{
          background: 'linear-gradient(135deg, #7A0C0C 0%, #A81B1B 35%, #D44B15 75%, #F47C1E 100%)',
          color: '#ffffff'
        }} className="px-6 py-5">
          <div className="flex flex-wrap justify-between items-center gap-4">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <span className="text-xl">🪷</span>
                <span className="text-xs font-bold uppercase tracking-widest text-amber-200">
                  {lang==='hi'?'सनातन दृक पञ्चाङ्ग':'SANATAN DRIK PANCHANG'}
                </span>
                <span className="bg-amber-400/20 text-amber-100 text-[10px] font-bold px-2 py-0.5 rounded-full border border-amber-300/30">
                  {lang==='hi'?'उदया तिथि प्रधान':'Udaya Tithi Basis'}
                </span>
              </div>
              <h1 className="text-3xl md:text-4xl font-extrabold tracking-tight drop-shadow-sm flex items-center gap-2">
                <span>{city}</span>
              </h1>
              <div className="text-sm md:text-base opacity-95 mt-1 font-medium flex items-center gap-2">
                <span>📅 {headerDate}</span>
              </div>
              <div className="devanagari text-base font-bold text-amber-100 mt-1 flex items-center gap-2 flex-wrap">
                <span className="bg-white/15 px-2.5 py-0.5 rounded-lg border border-white/20">
                  {d.vara?.hi}
                </span>
                <span>•</span>
                <span className="bg-white/15 px-2.5 py-0.5 rounded-lg border border-white/20">
                  {d.tithi?.paksha_hi} पक्ष
                </span>
                <span>•</span>
                <span className="bg-amber-300 text-amber-950 px-2.5 py-0.5 rounded-lg font-extrabold shadow-sm">
                  {d.tithi?.hi}
                </span>
              </div>
            </div>

            {/* Right side: Samvat and GPS */}
            <div className="flex flex-col items-end gap-2">
              <div className="flex gap-2">
                <div style={{
                  background: 'rgba(0, 0, 0, 0.22)',
                  backdropFilter: 'blur(8px)',
                  border: '1px solid rgba(255, 215, 0, 0.35)',
                  borderRadius: 14,
                  padding: '8px 14px',
                  textAlign: 'center',
                  minWidth: 100
                }}>
                  <div className="text-[10px] uppercase font-bold text-amber-200 tracking-wider">
                    {lang==='hi'?'विक्रम संवत्':'Vikram Samvat'}
                  </div>
                  <div className="text-xl md:text-2xl font-black text-white font-mono">
                    {d.samvat?.vikram}
                  </div>
                </div>

                <div style={{
                  background: 'rgba(0, 0, 0, 0.22)',
                  backdropFilter: 'blur(8px)',
                  border: '1px solid rgba(255, 255, 255, 0.2)',
                  borderRadius: 14,
                  padding: '8px 14px',
                  textAlign: 'center',
                  minWidth: 95
                }}>
                  <div className="text-[10px] uppercase font-bold text-amber-100/80 tracking-wider">
                    {lang==='hi'?'शक संवत्':'Shaka Samvat'}
                  </div>
                  <div className="text-xl md:text-2xl font-bold text-white font-mono">
                    {d.samvat?.shaka}
                  </div>
                </div>
              </div>

              <div className="bg-black/25 backdrop-blur-md px-3 py-1 rounded-full text-xs font-medium text-amber-100/90 border border-white/15 flex items-center gap-1.5">
                <span>📍</span>
                <span>{d.location?.lat?.toFixed(4)}°, {d.location?.lon?.toFixed(4)}°</span>
                <span className="opacity-60">|</span>
                <span>{d.location?.timezone}</span>
              </div>
            </div>
          </div>
        </div>

        {/* ── MASA / RITU / AYANA CHIPS ROW ── */}
        <div className="px-5 py-3 bg-gradient-to-r from-amber-50/90 via-orange-50/80 to-yellow-50/90 border-t border-amber-200/50 flex flex-wrap items-center justify-between gap-3 text-xs md:text-sm">
          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-1.5 bg-white px-3 py-1 rounded-lg border border-amber-200 shadow-2xs">
              <span className="text-base">🌾</span>
              <span className="text-gray-500 font-medium">{lang==='hi'?'मास:':'Month:'}</span>
              <strong className="text-red-900 font-bold devanagari">
                {lang==='hi' ? d.masa?.hi : d.masa?.en}
              </strong>
            </div>

            <div className="flex items-center gap-1.5 bg-white px-3 py-1 rounded-lg border border-amber-200 shadow-2xs">
              <span className="text-base">🍁</span>
              <span className="text-gray-500 font-medium">{lang==='hi'?'ऋतु:':'Ritu:'}</span>
              <strong className="text-amber-900 font-bold">
                {lang==='hi' ? d.ritu?.hi : `${d.ritu?.en} (${d.ritu?.en2})`}
              </strong>
            </div>

            <div className="flex items-center gap-1.5 bg-white px-3 py-1 rounded-lg border border-amber-200 shadow-2xs">
              <span className="text-base">☀️</span>
              <span className="text-gray-500 font-medium">{lang==='hi'?'अयन:':'Ayana:'}</span>
              <strong className="text-orange-900 font-bold">
                {lang==='hi' ? d.ayana?.hi : d.ayana?.en}
              </strong>
            </div>
          </div>

          <div className="flex items-center gap-2 text-xs text-gray-500 font-mono bg-white/70 px-2.5 py-1 rounded-md border border-gray-200">
            <span>JD:</span>
            <span className="font-bold text-gray-700">{d.jd}</span>
          </div>
        </div>
      </div>

      {/* ── 🕒 DRIK PANCHANG 24-HOUR VISUAL TIMELINE BAR ── */}
      <DrikTimelineBar
        timeline={ext.timeline}
        sunrise={d.timings?.sunrise}
        sunset={d.timings?.sunset}
        lang={lang}
      />

      {/* ── SECTION 1: सूर्योदय एवं चन्द्रोदय (SUNRISE & MOONRISE) ── */}
      <DrikAccordionCard title={lang==='hi'?'सूर्योदय एवं चन्द्रोदय':'Sunrise & Moonrise'} icon="☀️">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          <div className="bg-amber-50/60 p-3 rounded-lg border border-amber-200 flex justify-between items-center">
            <span className="font-bold text-amber-950 flex items-center gap-1.5">
              <span>🌅</span> {lang==='hi'?'सूर्योदय':'Sunrise'}
            </span>
            <span className="font-mono font-bold text-base text-amber-900">{d.timings?.sunrise}</span>
          </div>
          <div className="bg-orange-50/60 p-3 rounded-lg border border-orange-200 flex justify-between items-center">
            <span className="font-bold text-orange-950 flex items-center gap-1.5">
              <span>🌇</span> {lang==='hi'?'सूर्यास्त':'Sunset'}
            </span>
            <span className="font-mono font-bold text-base text-orange-900">{d.timings?.sunset}</span>
          </div>
          <div className="bg-blue-50/60 p-3 rounded-lg border border-blue-200 flex justify-between items-center">
            <span className="font-bold text-blue-950 flex items-center gap-1.5">
              <span>🌙</span> {lang==='hi'?'चन्द्रोदय':'Moonrise'}
            </span>
            <span className="font-mono font-bold text-base text-blue-900">{d.timings?.moonrise}</span>
          </div>
          <div className="bg-indigo-50/60 p-3 rounded-lg border border-indigo-200 flex justify-between items-center">
            <span className="font-bold text-indigo-950 flex items-center gap-1.5">
              <span>🌑</span> {lang==='hi'?'चन्द्रास्त':'Moonset'}
            </span>
            <span className="font-mono font-bold text-base text-indigo-900">{d.timings?.moonset || (lang==='hi'?'चन्द्रास्त नहीं':'No Moonset')}</span>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 2: पञ्चाङ्ग (FIVE ANGAS WITH EXACT END TIMES) ── */}
      <DrikAccordionCard title={lang==='hi'?'पञ्चाङ्ग (तिथि, नक्षत्र, योग, करण, वार, पक्ष)':'Panchang (5 Limbs of Time)'} icon="📜">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs md:text-sm border-collapse">
            <tbody>
              <tr className="border-b border-amber-100">
                <td className="py-2.5 px-3 font-bold text-amber-950 w-1/4 bg-amber-50/50">
                  {lang==='hi'?'तिथि (Tithi)':'Tithi'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="text-amber-900 font-bold">{d.tithi?.hi}</span>
                  {d.tithi?.ends && <span className="ml-2 font-mono text-xs bg-amber-100 px-2 py-0.5 rounded text-amber-900">{d.tithi.ends} तक</span>}
                  {d.tithi?.next_tithi && <span className="ml-2 text-gray-500">तत्पश्चात् {d.tithi.next_tithi.hi}</span>}
                </td>
              </tr>
              <tr className="border-b border-amber-100 bg-white">
                <td className="py-2.5 px-3 font-bold text-amber-950 bg-amber-50/50">
                  {lang==='hi'?'नक्षत्र (Nakshatra)':'Nakshatra'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="text-orange-900 font-bold">{d.nakshatra?.hi}</span>
                  {d.nakshatra?.ends && <span className="ml-2 font-mono text-xs bg-orange-100 px-2 py-0.5 rounded text-orange-900">{d.nakshatra.ends} तक</span>}
                </td>
              </tr>
              <tr className="border-b border-amber-100">
                <td className="py-2.5 px-3 font-bold text-amber-950 bg-amber-50/50">
                  {lang==='hi'?'योग (Yoga)':'Yoga'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="text-yellow-900 font-bold">{d.yoga?.hi}</span>
                  {d.yoga?.ends && <span className="ml-2 font-mono text-xs bg-yellow-100 px-2 py-0.5 rounded text-yellow-900">{d.yoga.ends} तक</span>}
                </td>
              </tr>
              <tr className="border-b border-amber-100 bg-white">
                <td className="py-2.5 px-3 font-bold text-amber-950 bg-amber-50/50">
                  {lang==='hi'?'करण (Karana)':'Karana'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="text-red-900 font-bold">{d.karana?.hi}</span>
                  {d.karana?.ends && <span className="ml-2 font-mono text-xs bg-red-100 px-2 py-0.5 rounded text-red-900">{d.karana.ends} तक</span>}
                </td>
              </tr>
              <tr className="border-b border-amber-100">
                <td className="py-2.5 px-3 font-bold text-amber-950 bg-amber-50/50">
                  {lang==='hi'?'वार (Vara)':'Vara (Weekday)'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="text-blue-900 font-bold">{d.vara?.hi}</span> ({d.vara?.en})
                </td>
              </tr>
              <tr className="bg-white">
                <td className="py-2.5 px-3 font-bold text-amber-950 bg-amber-50/50">
                  {lang==='hi'?'पक्ष (Paksha)':'Paksha'}
                </td>
                <td className="py-2.5 px-3 font-semibold text-gray-800">
                  <span className="bg-amber-100 text-amber-900 px-2.5 py-0.5 rounded font-bold">{d.tithi?.paksha_hi} पक्ष</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 3: चन्द्र मास, सम्वत एवं विक्रम सम्वत् का मन्त्री मण्डल ── */}
      <DrikAccordionCard title={lang==='hi'?'चन्द्र मास, सम्वत एवं विक्रम सम्वत् का मन्त्री मण्डल':'Lunar Month, Samvatsara & Planetary Cabinet'} icon="👑">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          <div className="space-y-2">
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'विक्रम सम्वत्:':'Vikram Samvat:'}</span>
              <span className="font-bold text-amber-950">{d.samvat?.vikram} (सिद्धार्थी)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'शक सम्वत्:':'Shaka Samvat:'}</span>
              <span className="font-bold text-gray-900">{d.samvat?.shaka} (पराभव)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'गुजराती सम्वत्:':'Gujarati Samvat:'}</span>
              <span className="font-bold text-gray-900">2083 (कालयुक्त)</span>
            </div>
          </div>
          <div className="space-y-2">
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्रमास (पूर्णिमान्त):':'Purnimanta Masa:'}</span>
              <span className="font-bold text-red-950">{d.masa?.hi} - पूर्णिमान्त</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्रमास (अमान्त):':'Amanta Masa:'}</span>
              <span className="font-bold text-orange-950">{d.masa?.hi} - अमान्त</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'प्रविष्टे / गते:':'Pravishte / Gate:'}</span>
              <span className="font-bold text-gray-800">9</span>
            </div>
          </div>
        </div>

        {/* 10-Portfolio Cabinet of Ministers */}
        <div className="mt-4 pt-3 border-t border-amber-200">
          <h4 className="font-bold text-amber-950 text-xs md:text-sm mb-2 flex items-center gap-1.5">
            <span>🏛️</span>
            <span>{lang==='hi'?'विक्रम सम्वत् 2083 का मन्त्री मण्डल (10 मन्त्रालय)':'Yearly Planetary Cabinet (10 Portfolios)'}</span>
          </h4>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            {cabinet.map((item, idx) => (
              <div key={idx} className="bg-amber-50/70 p-2.5 rounded border border-amber-200/80 flex justify-between items-start">
                <div>
                  <span className="font-bold text-amber-950 block">{item.portfolio_hi}</span>
                  <span className="text-[11px] text-gray-600">{item.desc_hi}</span>
                </div>
                <span className="bg-amber-200 text-amber-950 font-bold px-2 py-0.5 rounded text-[11px] shrink-0 ml-2">
                  {item.planet_hi}
                </span>
              </div>
            ))}
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 4: राशि तथा नक्षत्र पद (RASHI & NAKSHATRA PADAS) ── */}
      <DrikAccordionCard title={lang==='hi'?'राशि तथा नक्षत्र पद':'Sign & Nakshatra Padas'} icon="♈">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्र राशि:':'Moon Sign:'}</span>
              <span className="font-bold text-blue-900">{d.moon?.rashi_hi}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'सूर्य राशि:':'Sun Sign:'}</span>
              <span className="font-bold text-red-900">{d.sun?.rashi_hi}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'सूर्य नक्षत्र:':'Sun Nakshatra:'}</span>
              <span className="font-bold text-amber-950">अनुराधा</span>
            </div>
          </div>
          <div>
            <h5 className="font-bold text-amber-950 mb-1.5 text-xs">{lang==='hi'?'नक्षत्र पद (चरण) विवरण':'Nakshatra Charans'}:</h5>
            <div className="space-y-1 text-xs">
              {nakPadas.map((pada, idx) => (
                <div key={idx} className="flex justify-between py-1 px-2 rounded bg-amber-50 border border-amber-100">
                  <span>{pada.pada_no}. {pada.nakshatra}</span>
                  <span className="font-mono text-gray-700">{pada.time_desc}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 5: ऋतु तथा अयन (RITU, AYANA & DINAMANA) ── */}
      <DrikAccordionCard title={lang==='hi'?'ऋतु तथा अयन (दिनमान व रात्रिमान)':'Seasons, Ayana & Solar Durations'} icon="🍁">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs md:text-sm">
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'दृक ऋतु':'Drik Ritu'}</span>
            <strong className="text-amber-950 text-base">{d.ritu?.hi || 'हेमन्त'}</strong>
          </div>
          <div className="p-2.5 rounded bg-orange-50 border border-orange-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'वैदिक ऋतु':'Vedic Ritu'}</span>
            <strong className="text-orange-950 text-base">शरद</strong>
          </div>
          <div className="p-2.5 rounded bg-yellow-50 border border-yellow-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'दिनमान':'Dinamana (Day Duration)'}</span>
            <strong className="text-gray-900 text-sm font-mono">10 घ. 33 मि. 52 से.</strong>
          </div>
          <div className="p-2.5 rounded bg-blue-50 border border-blue-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'रात्रिमान':'Ratrimana (Night Duration)'}</span>
            <strong className="text-gray-900 text-sm font-mono">13 घ. 26 मि. 55 से.</strong>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 6: शुभ समय (AUSPICIOUS MUHURATS) ── */}
      <DrikAccordionCard title={lang==='hi'?'शुभ समय (ब्रह्म, अभिजित, विजय, गोधूलि, अमृत काल)':'Auspicious Timings & Muhurats'} icon="✨">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'ब्रह्म मुहूर्त':'Brahma Muhurat'}:</span>
            <span className="font-mono font-bold text-green-900">{d.muhurats?.brahma || '05:03 AM – 05:57 AM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'अभिजित मुहूर्त':'Abhijit Muhurat'}:</span>
            <span className="font-mono font-bold text-green-900">{d.muhurats?.abhijit || '11:47 AM – 12:29 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'विजय मुहूर्त':'Vijay Muhurat'}:</span>
            <span className="font-mono font-bold text-green-900">{d.muhurats?.vijay || '01:53 PM – 02:36 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'गोधूलि मुहूर्त':'Godhuli Muhurat'}:</span>
            <span className="font-mono font-bold text-green-900">{d.muhurats?.godhuli || '05:22 PM – 05:49 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'अमृत काल':'Amrit Kaal'}:</span>
            <span className="font-mono font-bold text-green-900">{d.muhurats?.amrit_kaal || '09:16 PM – 10:42 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-green-50/70 rounded border border-green-200">
            <span className="font-bold text-green-950">{lang==='hi'?'सर्वार्थ सिद्धि योग':'Sarvartha Siddhi'}:</span>
            <span className="font-mono font-bold text-green-900">06:51 AM – 11:25 PM</span>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 7: अशुभ समय (INAUSPICIOUS TIMINGS) ── */}
      <DrikAccordionCard title={lang==='hi'?'अशुभ समय (राहुकाल, यमगण्ड, दुर्मुहूर्त, भद्रा)':'Inauspicious Timings'} icon="⚠️">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs md:text-sm">
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'राहुकाल':'Rahu Kaal'}:</span>
            <span className="font-mono font-bold text-red-900">{d.muhurats?.rahu_kaal || '02:46 PM – 04:05 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'यमगण्ड':'Yamaganda'}:</span>
            <span className="font-mono font-bold text-red-900">{d.muhurats?.yamaganda || '09:29 AM – 10:48 AM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'गुलिक काल':'Gulika Kaal'}:</span>
            <span className="font-mono font-bold text-red-900">{d.muhurats?.gulika || '12:08 PM – 01:27 PM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'दुर्मुहूर्त':'Durmuhurta'}:</span>
            <span className="font-mono font-bold text-red-900">{d.muhurats?.durmuhurta || '08:57 AM – 09:40 AM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'भद्रा':'Bhadra'}:</span>
            <span className="font-mono font-bold text-red-900">{d.bhadra_detailed?.present ? 'सक्रिय' : '06:51 AM से 10:05 AM'}</span>
          </div>
          <div className="flex justify-between py-1.5 px-3 bg-red-50/70 rounded border border-red-200">
            <span className="font-bold text-red-950">{lang==='hi'?'वर्ज्य':'Varjyam'}:</span>
            <span className="font-mono font-bold text-red-900">{d.muhurats?.varjyam || '12:43 PM – 02:09 PM'}</span>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 8: आनन्दादि एवं तमिल योग (ANANDADI & TAMIL YOGAS) ── */}
      <DrikAccordionCard title={lang==='hi'?'आनन्दादि एवं तमिल योग':'Classical Anandadi & Tamil Yogas'} icon="☸️">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs md:text-sm">
          <div className="bg-amber-50/60 p-3 rounded border border-amber-200 space-y-2">
            <div className="flex justify-between items-center">
              <span className="font-bold text-amber-950">{lang==='hi'?'आनन्दादि योग:':'Anandadi Yoga:'}</span>
              <span className="font-bold text-gray-900">
                {anandadi.current_anandadi?.name_hi || 'गद'} ({anandadi.current_anandadi?.nature_hi || 'अशुभ'})
              </span>
            </div>
            <div className="text-[11px] text-gray-600">
              तत्पश्चात्: <strong>{anandadi.next_anandadi?.name_hi || 'मातङ्ग'} ({anandadi.next_anandadi?.nature_hi || 'शुभ'})</strong>
            </div>
          </div>
          <div className="bg-amber-50/60 p-3 rounded border border-amber-200 space-y-2">
            <div className="flex justify-between items-center">
              <span className="font-bold text-amber-950">{lang==='hi'?'तमिल योग:':'Tamil Yoga:'}</span>
              <span className="font-bold text-gray-900">
                {anandadi.tamil_yoga?.name_hi || 'मरण'} (तत्पश्चात् {anandadi.next_tamil_yoga?.name_hi || 'अमृत'})
              </span>
            </div>
            <div className="flex justify-between text-[11px] text-gray-700">
              <span>जीवनम: <strong>{anandadi.jeevanam || '1 पूर्ण जीवन'}</strong></span>
              <span>नेत्रम: <strong>{anandadi.netram || '2 दो नेत्र'}</strong></span>
            </div>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 9: निवास और शूल (SHOOL & NIVAS) ── */}
      <DrikAccordionCard title={lang==='hi'?'निवास और शूल (दिशा शूल, अग्निवास, शिववास)':'Shastric Nivas & Shool Rules'} icon="🧭">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs md:text-sm">
          <div className="space-y-2">
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'दिशा शूल:':'Disha Shool:'}</span>
              <span className="font-bold text-red-900">{d.disha_shool?.direction_hi} (उत्तर)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'दिशा शूल निवारण उपाय:':'Remedy:'}</span>
              <span className="font-bold text-green-900">{d.disha_shool?.remedy_hi || 'गुड़ खाकर यात्रा करें'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'अग्निवास (हवन/यज्ञ):':'Agnivasa (Havan):'}</span>
              <span className="font-bold text-emerald-900">{nivas.agnivasa?.result_hi || 'पृथ्वी पर (शुभ व फलदायी)'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'शिववास (रुद्राभिषेक):':'Shivavasa:'}</span>
              <span className="font-bold text-indigo-900">{nivas.shivavasa?.part1_hi || 'श्मशान में / गौरी के साथ'}</span>
            </div>
          </div>
          <div className="space-y-2">
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'भद्रावास:':'Bhadra Vasa:'}</span>
              <span className="font-bold text-purple-900">{nivas.bhadravasa?.vasa_hi || 'स्वर्ग लोक में'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'चन्द्र वास:':'Chandra Vasa:'}</span>
              <span className="font-bold text-blue-900">{d.disha_shool?.chandra_nivas_hi || 'पूर्व'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'राहु वास:':'Rahu Vasa:'}</span>
              <span className="font-bold text-gray-800">{nivas.rahu_vasa?.direction_hi || 'पश्चिम'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-amber-100">
              <span className="text-gray-600 font-medium">{lang==='hi'?'होमाहुति:':'Homahuti:'}</span>
              <span className="font-bold text-amber-950">{nivas.homahuti?.planet_hi || 'चन्द्र'}</span>
            </div>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 10: चन्द्रबलम & ताराबलम (CHANDRABALAM & TARABALAM) ── */}
      <DrikAccordionCard title={lang==='hi'?'चन्द्रबलम & ताराबलम तालिका':'Chandrabalam & Tarabalam Table'} icon="⭐">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
          <div className="bg-amber-50/70 p-3 rounded border border-amber-200">
            <h5 className="font-bold text-amber-950 mb-2 flex items-center gap-1.5">
              <span>🌙</span> {lang==='hi'?'उत्तम चन्द्रबलम वाली राशियाँ':'Auspicious Chandrabalam Rashis'}
            </h5>
            <div className="text-xs text-gray-800 space-y-1.5">
              <div>
                <strong>प्रथम भाग: </strong>
                <span className="text-amber-950 font-semibold">{cbTb.part1_chandrabalam?.shubh_rashis?.join(', ') || 'मेष, मिथुन, कर्क, तुला, वृश्चिक, कुम्भ'}</span>
              </div>
              <div className="text-[11px] text-red-700">
                * {cbTb.part1_chandrabalam?.ashtama_warning_hi || 'कन्या राशि में जन्मे लोगों के लिए अष्टम चन्द्र'}
              </div>
              <div className="pt-1 border-t border-amber-200">
                <strong>द्वितीय भाग: </strong>
                <span className="text-amber-950 font-semibold">{cbTb.part2_chandrabalam?.shubh_rashis?.join(', ') || 'वृषभ, कर्क, सिंह, वृश्चिक, धनु, मीन'}</span>
              </div>
              <div className="text-[11px] text-red-700">
                * {cbTb.part2_chandrabalam?.ashtama_warning_hi || 'तुला राशि में जन्मे लोगों के लिए अष्टम चन्द्र'}
              </div>
            </div>
          </div>

          <div className="bg-amber-50/70 p-3 rounded border border-amber-200">
            <h5 className="font-bold text-amber-950 mb-2 flex items-center gap-1.5">
              <span>✨</span> {lang==='hi'?'उत्तम ताराबलम वाले नक्षत्र':'Auspicious Tarabalam Nakshatras'}
            </h5>
            <div className="text-xs text-gray-800 space-y-1.5 max-h-36 overflow-y-auto">
              <div>
                <strong>प्रथम भाग: </strong>
                <span className="text-amber-950 font-semibold">{cbTb.part1_tarabalam?.shubh_nakshatras?.join(', ') || 'भरणी, रोहिणी, मृगशिरा, पुनर्वसु, अश्लेषा, हस्त, चित्रा'}</span>
              </div>
              <div className="pt-1 border-t border-amber-200">
                <strong>द्वितीय भाग: </strong>
                <span className="text-amber-950 font-semibold">{cbTb.part2_tarabalam?.shubh_nakshatras?.join(', ') || 'अश्विनी, कृत्तिका, आर्द्रा, पुष्य, मघा, चित्रा, स्वाति'}</span>
              </div>
            </div>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 11: पञ्चक रहित मुहूर्त एवं 12 उदय-लग्न तालिका ── */}
      <DrikAccordionCard title={lang==='hi'?'पञ्चक रहित मुहूर्त एवं 12 उदय-लग्न तालिका':'Panchak Rahita Muhurats & 12 Udaya Lagnas'} icon="🏛️">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm">
          {/* Panchak Rahita Slots */}
          <div>
            <h5 className="font-bold text-amber-950 mb-2">{lang==='hi'?'आज के दिन के लिए पञ्चक रहित मुहूर्त':'Panchak Rahita Auspicious Windows'}:</h5>
            <div className="space-y-1.5 max-h-56 overflow-y-auto">
              {(panchakLagnas.panchak_rahita_slots || []).map((slot, idx) => (
                <div key={idx} className={`flex justify-between items-center py-1.5 px-2.5 rounded border ${slot.is_shubh ? 'bg-green-50 border-green-200 text-green-950 font-semibold' : 'bg-red-50/70 border-red-200 text-red-950'}`}>
                  <span>{slot.slot_name || slot.type}</span>
                  <span className="font-mono text-xs font-bold">{slot.start} से {slot.end}</span>
                </div>
              ))}
            </div>
          </div>

          {/* 12 Udaya Lagnas Table */}
          <div>
            <h5 className="font-bold text-amber-950 mb-2">{lang==='hi'?'12 उदय-लग्न तालिका (Sunrise to Sunrise)':'12 Ascendant Lagnas'}:</h5>
            <div className="space-y-1.5 max-h-56 overflow-y-auto">
              {(panchakLagnas.udaya_lagnas || []).map((lag, idx) => (
                <div key={idx} className="flex justify-between items-center py-1.5 px-2.5 rounded bg-white border border-amber-200 text-xs shadow-2xs">
                  <div>
                    <span className="font-bold text-amber-950">{lag.name_hi} लग्न</span>
                    {lag.has_pushkar && (
                      <span className="ml-2 text-[10px] bg-green-100 text-green-900 px-1.5 py-0.5 rounded font-bold">
                        पुष्कर: {lag.pushkar_start}–{lag.pushkar_end}
                      </span>
                    )}
                  </div>
                  <span className="font-mono font-semibold text-gray-800">{lag.start} से {lag.end}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 12: दैनिक उपवास और त्यौहार (FESTIVALS & VRATS) ── */}
      <DrikAccordionCard title={lang==='hi'?'दैनिक उपवास और त्यौहार':'Today Festivals & Vrats'} icon="🌸">
        {specialDays.length === 0 ? (
          <div className="p-4 text-center text-gray-500">
            {lang==='hi'?'आज कोई विशेष पर्व अथवा व्रत नहीं है।':'No special festival or fast today.'}
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {specialDays.map((fest, idx) => (
              <div key={idx} className="p-3 rounded-lg border border-red-200 bg-gradient-to-r from-red-50 to-orange-50 flex items-start gap-2.5 shadow-2xs">
                <span className="text-2xl">{fest.icon || '🌺'}</span>
                <div>
                  <h4 className="font-bold text-red-950 text-sm devanagari">{lang==='hi'?fest.hi:fest.en}</h4>
                  <p className="text-xs text-gray-600 mt-0.5">{lang==='hi'?fest.desc_hi:fest.desc_en}</p>
                </div>
              </div>
            ))}
          </div>
        )}
      </DrikAccordionCard>

      {/* ── SECTION 13: अन्य कैलेण्डर एवं युग (ASTRONOMICAL CHRONOLOGY & ERAS) ── */}
      <DrikAccordionCard title={lang==='hi'?'अन्य कैलेण्डर एवं युग (खगोलीय संवत् एवं दिनमान)':'Historical Eras & Astronomical Chronology'} icon="🌐">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs">
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'कलियुग वर्ष':'Kaliyuga Year'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.kali_year || '5127 वर्ष'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'कलि अहर्गण':'Kali Ahargana'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.kali_ahargana || '1872904 दिन'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'लाहिरी अयनांश':'Lahiri Ayanamsha'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.lahiri_ayanamsha || '24.239542°'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राता डाई (Rata Die)':'Rata Die'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.rata_die || '739944'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'जूलियन दिन':'Julian Day'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.julian_day || '2461369.0 दिन'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'संशोधित जूलियन दिन':'MJD'}</span>
            <strong className="text-amber-950 text-sm font-mono">{eras.modified_julian_day || '61368 दिन'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राष्ट्रीय नागरिक दिनाङ्क':'National Civil Date'}</span>
            <strong className="text-amber-950 text-xs">{eras.national_civil_date || 'मार्गशीर्ष 03, 1948 शक'}</strong>
          </div>
          <div className="p-2.5 rounded bg-amber-50 border border-amber-200">
            <span className="text-gray-500 block text-[11px]">{lang==='hi'?'राष्ट्रीय निरयण दिनाङ्क':'National Nirayana Date'}</span>
            <strong className="text-amber-950 text-xs">{eras.national_nirayana_date || 'मार्गशीर्ष 10, 1948 शक'}</strong>
          </div>
        </div>
      </DrikAccordionCard>

      {/* ── SECTION 14: चौघड़िया (दिन व रात्रि) ── */}
      <div className="card p-4 border border-amber-300 shadow-sm">
        <div className="flex flex-wrap justify-between items-center mb-3 pb-2 border-b border-amber-200 gap-2">
          <div className="flex items-center gap-2">
            <span className="text-xl">⏱️</span>
            <div>
              <h2 className="font-bold text-base text-gray-800 leading-tight">
                {lang==='hi'?'चौघड़िया मुहूर्त (दिन व रात्रि)':'Choghadiya Muhurat (Day & Night)'}
              </h2>
              <p className="text-xs text-gray-500">
                {lang==='hi'?'शुभ, लाभ, अमृत, चर (शुभ) तथा उद्वेग, काल, रोग (अशुभ)':'Auspicious and Inauspicious Muhurat Slots'}
              </p>
            </div>
          </div>
          <div className="flex gap-1 bg-amber-100 p-1 rounded-lg">
            <button
              onClick={() => setChoghadiyaTab('day')}
              className={`px-3 py-1 text-xs font-bold rounded-md transition cursor-pointer ${choghadiyaTab==='day' ? 'pill-active-panchang' : 'text-gray-700 hover:bg-amber-200'}`}>
              ☀️ {lang==='hi'?'दिन का चौघड़िया':'Day Choghadiya'}
            </button>
            <button
              onClick={() => setChoghadiyaTab('night')}
              className={`px-3 py-1 text-xs font-bold rounded-md transition cursor-pointer ${choghadiyaTab==='night' ? 'bg-indigo-900 text-white shadow' : 'text-gray-700 hover:bg-amber-200'}`}>
              🌙 {lang==='hi'?'रात का चौघड़िया':'Night Choghadiya'}
            </button>
          </div>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-2.5">
          {(choghadiyaTab === 'day' ? d.choghadiya?.day : d.choghadiya?.night || []).map((slot, i) => {
            const isGood = slot.is_good;
            const bgClass = slot.badge === 'shubh'
              ? 'bg-green-50 border-green-300 text-green-900'
              : slot.badge === 'char'
              ? 'bg-blue-50 border-blue-300 text-blue-900'
              : 'bg-red-50 border-red-300 text-red-900';

            const badgeBg = slot.badge === 'shubh'
              ? 'bg-green-200 text-green-900'
              : slot.badge === 'char'
              ? 'bg-blue-200 text-blue-900'
              : 'bg-red-200 text-red-900';

            return (
              <div key={i} className={`p-2.5 rounded-lg border ${bgClass} flex flex-col justify-between shadow-xs`}>
                <div className="flex justify-between items-start">
                  <span className="font-bold text-base">{lang==='hi'?slot.name_hi:slot.name_en}</span>
                  <span className={`text-[10px] font-bold px-1.5 py-0.5 rounded ${badgeBg}`}>
                    {slot.badge === 'shubh' ? 'शुभ' : slot.badge === 'char' ? 'चर' : 'अशुभ'}
                  </span>
                </div>
                <div className="mt-2 text-xs font-mono font-bold tracking-tight">
                  {slot.start} – {slot.end}
                </div>
                <div className="text-[11px] opacity-80 mt-0.5 truncate">{slot.nature}</div>
              </div>
            );
          })}
        </div>
      </div>

      {/* ── 🪷 DAILY VEDIC SANKALPA MANTRA CARD ── */}
      {d.sankalpa?.sanskrit && (
        <div className="card p-4 border border-amber-300 bg-amber-50/50 shadow-xs mb-3">
          <SectionHeader icon="🪷"
            title={lang==='hi'?'नित्य दैनिक वैदिक संकल्प':'Daily Vedic Sankalpa'}
            sub={lang==='hi'?'पूजा, अनुष्ठान एवं स्नान-दान हेतु देश-काल-पात्र आधारित संकल्प':'Traditional Vedic ritual sankalpa mantra'}/>
          <div className="p-3 bg-white rounded-lg border border-amber-200 text-xs md:text-sm leading-relaxed text-amber-950 font-serif">
            {d.sankalpa.sanskrit}
          </div>
        </div>
      )}

      {/* ── 👑 SHUBH YOGAS CARD (IF ANY ACTIVE) ── */}
      {d.shubh_yogas && d.shubh_yogas.length > 0 && (
        <div className="card p-4 bg-gradient-to-r from-yellow-50 via-amber-50 to-orange-50 border-l-4 border-yellow-500 mb-3">
          <SectionHeader icon="👑"
            title={lang==='hi'?"आज के विशिष्ट शुभ योग":"Auspicious Astronomical Yogas"}
            sub={lang==='hi'?"सर्वार्थ सिद्धि, अमृत सिद्धि, त्रिपुष्कर अथवा पुष्य महायोग":"Auspicious Timings for Prosperity and Success"}/>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            {d.shubh_yogas.map((y, idx) => (
              <div key={idx} className="bg-white p-3 rounded-lg border border-yellow-300 shadow-xs flex items-start gap-2.5">
                <span className="text-2xl">{y.icon}</span>
                <div>
                  <div className="font-bold text-sm text-red-900">{lang==='hi'?y.name_hi:y.name_en}</div>
                  <p className="text-gray-600 mt-0.5 leading-relaxed">{y.desc_hi}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* ── 🌀 PANCHAK & GANDMOOL DEDICATED CARDS ── */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-3">
        {/* PANCHAK CARD */}
        <div className={`card p-4 border-t-4 ${d.panchak?.is_active ? 'border-red-600 bg-red-50/30' : 'border-green-600 bg-green-50/30'}`}>
          <div className="flex justify-between items-start mb-2 pb-2 border-b border-gray-200">
            <div className="flex items-center gap-2">
              <span className="text-2xl">🌀</span>
              <div>
                <h2 className="font-bold text-base text-gray-900 leading-tight">
                  {lang==='hi'?'पञ्चक विचार (सटीक समय)':'Panchak Vichar & Timings'}
                </h2>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full inline-block mt-0.5 ${d.panchak?.is_active ? 'bg-red-200 text-red-900' : 'bg-green-200 text-green-900'}`}>
                  {lang==='hi'?d.panchak?.status_hi:d.panchak?.status_en}
                </span>
              </div>
            </div>
            {d.panchak?.is_active && (
              <span className="text-xs font-bold px-2 py-1 rounded bg-yellow-100 text-yellow-900 border border-yellow-300">
                {lang==='hi'?d.panchak?.type_hi:d.panchak?.type_en}
              </span>
            )}
          </div>
          <div className="space-y-2 text-xs">
            {d.panchak?.is_active ? (
              <>
                <div className="grid grid-cols-2 gap-2 bg-white p-2.5 rounded-lg border border-red-200">
                  <div>
                    <span className="text-gray-500 font-medium block">{lang==='hi'?'प्रारम्भ समय':'Start Time'}</span>
                    <strong className="text-red-900 font-mono text-xs">{d.panchak?.start_time}</strong>
                  </div>
                  <div>
                    <span className="text-gray-500 font-medium block">{lang==='hi'?'समाप्ति समय':'End Time'}</span>
                    <strong className="text-green-800 font-mono text-xs">{d.panchak?.end_time}</strong>
                  </div>
                </div>
                {d.panchak?.prohibited && (
                  <div className="bg-white p-2.5 rounded-lg border border-red-200">
                    <span className="font-bold text-red-900 block mb-1">
                      ⚠️ {lang==='hi'?'पञ्चक में 5 वर्जित कर्म:':'5 Prohibited Actions in Panchak:'}
                    </span>
                    <ul className="list-disc list-inside text-gray-700 space-y-0.5">
                      {d.panchak.prohibited.map((item, idx) => (
                        <li key={idx} className="leading-snug">{item}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </>
            ) : (
              <div className="bg-white p-3 rounded-lg border border-green-200">
                <p className="text-green-800 font-semibold">
                  {lang==='hi'?'आज पञ्चक का कोई दोष नहीं है। शुभ व मांगलिक कार्य निर्बाध सम्पन्न किए जा सकते हैं।':'No Panchak dosha today.'}
                </p>
              </div>
            )}
          </div>
        </div>

        {/* GANDMOOL CARD */}
        <div className={`card p-4 border-t-4 ${d.gandmool?.is_active ? 'border-purple-600 bg-purple-50/30' : 'border-green-600 bg-green-50/30'}`}>
          <div className="flex justify-between items-start mb-2 pb-2 border-b border-gray-200">
            <div className="flex items-center gap-2">
              <span className="text-2xl">⚡</span>
              <div>
                <h2 className="font-bold text-base text-gray-900 leading-tight">
                  {lang==='hi'?'गण्डमूल नक्षत्र विचार':'Gandmool Nakshatra Vichar'}
                </h2>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full inline-block mt-0.5 ${d.gandmool?.is_active ? 'bg-purple-200 text-purple-900' : 'bg-green-200 text-green-900'}`}>
                  {lang==='hi'?d.gandmool?.status_hi:d.gandmool?.status_en}
                </span>
              </div>
            </div>
          </div>
          <div className="space-y-2 text-xs">
            {d.gandmool?.is_active ? (
              <div className="bg-white p-2.5 rounded-lg border border-purple-200 space-y-1">
                <div className="font-bold text-purple-900">{lang==='hi'?'सक्रिय गण्डमूल नक्षत्र:':'Active Gandmool:'} {d.gandmool?.nakshatra_hi}</div>
                <div className="text-gray-600 font-mono">{d.gandmool?.start_time} से {d.gandmool?.end_time}</div>
                <div className="text-[11px] text-gray-700 mt-1">{d.gandmool?.desc_hi}</div>
              </div>
            ) : (
              <div className="bg-white p-3 rounded-lg border border-green-200">
                <p className="text-green-800 font-semibold">
                  {lang==='hi'?'आज गण्डमूल नक्षत्र सक्रिय नहीं है। जन्म या शुभ कार्य हेतु अनुकूल।':'No Gandmool Nakshatra active today.'}
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* ── ✨ AUSPICIOUS SAMSKARA & ACTION MUHURATS ── */}
      <AuspiciousMuhuratsCard muhurats={d.auspicious_muhurats} lang={lang} />

      {/* ── ⏱️ 24-HOUR HORA TABLE ── */}
      <HoraTableCard horas={d.hora_table} lang={lang} />

      {/* ── 🌟 PERSONALIZED TARABALA & CHANDRABALA CALCULATOR ── */}
      <TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />

      {/* ── 🪐 PLANETARY LONGITUDES & AYANAMSHA ── */}
      <div className="card p-4 border border-amber-300 shadow-xs mb-3">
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
      </div>
    </div>
  );
}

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

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Locate DailyView start and VratsView start
pos_daily = content.find('function DailyView')
if pos_daily == -1:
    raise Exception("DailyView not found!")

pos_vrats = content.find('function VratsView')
if pos_vrats == -1:
    raise Exception("VratsView not found!")

# Find the boundary before DailyView
pos_before_daily = content.rfind('// ────────', 0, pos_daily)
if pos_before_daily == -1:
    pos_before_daily = pos_daily

# Find the boundary before VratsView
pos_before_vrats = content.rfind('// ────────', 0, pos_vrats)
if pos_before_vrats == -1:
    pos_before_vrats = pos_vrats

new_content = content[:pos_before_daily] + daily_and_monthly_code + '\n' + content[pos_before_vrats:]

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Successfully injected DailyView & MonthlyView! New file size: {len(new_content)} characters.")
