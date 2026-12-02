"""
build_vedic_time_view.py - Helper script to inject refined VedicTimeView into templates/index.html.
"""

VEDIC_TIME_VIEW_CODE = r'''
// ─────────────────────────────────────────────
// VEDIC TIME & ISHTAKALA VIEW (वैदिक समय एवं इष्टकाल)
// ─────────────────────────────────────────────
function VedicTimeView({ currentDate, city, lat, lon, tz, lang }) {
  const [clockMode, setClockMode] = useState('60'); // '60', '30', 'equal'
  const [clockData, setClockData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('clock'); // 'clock', 'calculator', 'reverse', 'muhurta', 'units'
  const [tick, setTick] = useState(0);

  // Ishtakala Calculator Form State
  const [calcDate, setCalcDate] = useState(currentDate || new Date().toISOString().slice(0, 10));
  const [calcTime, setCalcTime] = useState('12:00:00');
  const [calcResult, setCalcResult] = useState(null);
  const [calcLoading, setCalcLoading] = useState(false);

  // Reverse Calculator State
  const [revDate, setRevDate] = useState(currentDate || new Date().toISOString().slice(0, 10));
  const [revGhati, setRevGhati] = useState(19);
  const [revPal, setRevPal] = useState(11);
  const [revVipal, setRevVipal] = useState(36);
  const [revScaled, setRevScaled] = useState(false);
  const [revResult, setRevResult] = useState(null);
  const [revLoading, setRevLoading] = useState(false);

  // Initial fetch and 30s background sync
  useEffect(() => {
    let syncTimer;
    const fetchClock = () => {
      fetch(`/api/vedic-clock?lat=${lat}&lon=${lon}&timezone=${encodeURIComponent(tz)}`)
        .then(r => r.json())
        .then(res => {
          if (res && res.success) {
            setClockData(res.data);
            setLoading(false);
          }
        })
        .catch(err => console.error(err));
    };

    fetchClock();
    syncTimer = setInterval(fetchClock, 30000);
    return () => clearInterval(syncTimer);
  }, [lat, lon, tz]);

  // Smooth local second ticker
  useEffect(() => {
    const t = setInterval(() => setTick(n => n + 1), 1000);
    return () => clearInterval(t);
  }, []);

  // Handle Ishtakala calculation
  const handleCalculateIshtakala = (e) => {
    if (e) e.preventDefault();
    setCalcLoading(true);
    fetch('/api/calculate-ishtakala', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        date: calcDate,
        time: calcTime,
        lat: lat,
        lon: lon,
        timezone: tz
      })
    })
      .then(r => r.json())
      .then(res => {
        if (res && res.success) setCalcResult(res.data);
      })
      .catch(err => console.error(err))
      .finally(() => setCalcLoading(false));
  };

  useEffect(() => {
    handleCalculateIshtakala();
  }, [calcDate]);

  // Handle Reverse calculation
  const handleReverseIshtakala = (e) => {
    if (e) e.preventDefault();
    setRevLoading(true);
    fetch('/api/reverse-ishtakala', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        date: revDate,
        ghati: parseInt(revGhati) || 0,
        pal: parseInt(revPal) || 0,
        vipal: parseInt(revVipal) || 0,
        lat: lat,
        lon: lon,
        timezone: tz,
        is_scaled: revScaled
      })
    })
      .then(r => r.json())
      .then(res => {
        if (res && res.success) setRevResult(res.data);
      })
      .catch(err => console.error(err))
      .finally(() => setRevLoading(false));
  };

  useEffect(() => {
    handleReverseIshtakala();
  }, [revDate, revGhati, revPal, revVipal, revScaled]);

  if (loading && !clockData) {
    return (
      <div className="card p-12 text-center text-gray-500 font-semibold space-y-2">
        <div className="text-3xl animate-spin inline-block">⏳</div>
        <div>{lang === 'hi' ? 'वैदिक घड़ी व इष्टकाल लोड हो रहा है...' : 'Loading Vedic Time & Ishtakala...'}</div>
      </div>
    );
  }

  const astro = clockData?.astronomical || {};
  const panchang = clockData?.panchang_summary || {};
  
  // Real-time dynamic clock calculation using local time
  const now = new Date();
  const currentHours = String(now.getHours()).padStart(2, '0');
  const currentMinutes = String(now.getMinutes()).padStart(2, '0');
  const currentSeconds = String(now.getSeconds()).padStart(2, '0');

  // Compute live ghati value from sunrise/sunset
  let g60 = clockData?.vedic_clock_60?.ghati || 0;
  let p60 = clockData?.vedic_clock_60?.pal || 0;
  let v60 = clockData?.vedic_clock_60?.vipal || 0;

  let g30 = clockData?.vedic_clock_30?.ghati || 0;
  let p30 = clockData?.vedic_clock_30?.pal || 0;
  let v30 = clockData?.vedic_clock_30?.vipal || 0;

  let geq = clockData?.ishtakala_equal?.ghati || 0;
  let peq = clockData?.ishtakala_equal?.pal || 0;
  let veq = clockData?.ishtakala_equal?.vipal || 0;

  if (astro.sunrise && astro.sunset) {
    const todayStr = now.toISOString().slice(0, 10);
    const srParts = astro.sunrise.split(':');
    const ssParts = astro.sunset.split(':');
    
    const srDate = new Date();
    srDate.setHours(parseInt(srParts[0]), parseInt(srParts[1]), parseInt(srParts[2]||0), 0);
    
    const ssDate = new Date();
    ssDate.setHours(parseInt(ssParts[0]), parseInt(ssParts[1]), parseInt(ssParts[2]||0), 0);

    const dinamanaMs = ssDate.getTime() - srDate.getTime();
    const ratrimanaMs = 86400000 - dinamanaMs;
    const isDay = (now >= srDate && now <= ssDate);

    let val60 = 0;
    let val30 = 0;
    if (isDay) {
      const frac = Math.max(0, Math.min(1, (now.getTime() - srDate.getTime()) / dinamanaMs));
      val60 = frac * 30.0;
      val30 = val60;
    } else {
      let nightElapsed = 0;
      if (now > ssDate) {
        nightElapsed = now.getTime() - ssDate.getTime();
      } else {
        nightElapsed = (now.getTime() + 86400000) - ssDate.getTime();
      }
      const frac = Math.max(0, Math.min(1, nightElapsed / ratrimanaMs));
      val60 = 30.0 + (frac * 30.0);
      val30 = frac * 30.0;
    }

    // 60 Ghati
    g60 = Math.floor(val60);
    const remP60 = (val60 - g60) * 60;
    p60 = Math.floor(remP60);
    v60 = Math.floor((remP60 - p60) * 60);

    // 30 Ghati
    g30 = Math.floor(val30);
    const remP30 = (val30 - g30) * 60;
    p30 = Math.floor(remP30);
    v30 = Math.floor((remP30 - p30) * 60);

    // Equal Ghati (1 ghati = 24m = 1440000 ms)
    let elapsedMs = now.getTime() - srDate.getTime();
    if (elapsedMs < 0) elapsedMs += 86400000;
    const valEq = elapsedMs / 1440000.0;
    geq = Math.floor(valEq);
    const remPEq = (valEq - geq) * 60;
    peq = Math.floor(remPEq);
    veq = Math.floor((remPEq - peq) * 60);
  }

  let dispG = g60, dispP = p60, dispV = v60;
  if (clockMode === '30') {
    dispG = g30; dispP = p30; dispV = v30;
  } else if (clockMode === 'equal') {
    dispG = geq; dispP = peq; dispV = veq;
  }

  return (
    <div className="fade-in space-y-6">
      {/* ── SUB-NAVIGATION TABS ── */}
      <div className="flex flex-wrap gap-2">
        {[
          { id: 'clock', icon: '⏳', hi: 'लाइव वैदिक घड़ी', en: 'Live Vedic Clock' },
          { id: 'calculator', icon: '🧮', hi: 'जन्मेष्टकाल कैलकुलेटर', en: 'Birth Ishtakala Calculator' },
          { id: 'reverse', icon: '🔄', hi: 'इष्टकाल से आधुनिक समय', en: 'Reverse Time Converter' },
          { id: 'muhurta', icon: '☸️', hi: '30 वैदिक मुहूर्त व प्रहर', en: '30 Muhurtas & Praharas' },
          { id: 'units', icon: '📜', hi: 'वैदिक काल इकाइयाँ (त्रुटि से कल्प)', en: 'Vedic Units Reference' },
        ].map(t => (
          <button key={t.id} onClick={() => setActiveTab(t.id)}
            className={`px-3.5 py-2 rounded-xl text-xs font-bold transition cursor-pointer flex items-center gap-1.5 ${
              activeTab === t.id ? 'pill-active-panchang shadow-sm' : 'pill-inactive-panchang hover:bg-orange-50'
            }`}>
            <span>{t.icon}</span>
            <span>{lang === 'hi' ? t.hi : t.en}</span>
          </button>
        ))}
      </div>

      {/* ── TAB 1: LIVE VEDIC CLOCK (DRIK PANCHANG GOLD CARD REPLICA) ── */}
      {activeTab === 'clock' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          {/* Main Drik Panchang Widget Card */}
          <div className="lg:col-span-6 flex justify-center">
            <div style={{
              width: '100%', maxWidth: 440,
              background: '#FFE082',
              border: '2px solid #D4A017',
              borderRadius: 12,
              boxShadow: '0 8px 24px rgba(139,0,0,0.12)',
              overflow: 'hidden',
              fontFamily: 'serif'
            }}>
              {/* Widget Header */}
              <div style={{
                background: '#D97706',
                color: '#FFFFFF',
                padding: '10px 16px',
                fontWeight: 700,
                fontSize: '1.05rem',
                borderBottom: '2px solid #B45309'
              }}>
                {lang === 'hi' ? `वैदिक समय • ${city}` : `Vedic Time for ${city}`}
              </div>

              {/* Widget Body */}
              <div style={{ padding: '16px 20px', background: 'linear-gradient(180deg, #FFE899 0%, #FFDF7A 100%)' }}>
                {/* Clock Mode Toggles */}
                <div style={{ display: 'flex', gap: 6, marginBottom: 14 }}>
                  <button onClick={() => setClockMode('30')}
                    style={{
                      padding: '4px 10px', fontSize: '0.75rem', fontWeight: 700, borderRadius: 6,
                      background: clockMode === '30' ? '#D97706' : '#FFF3D0',
                      color: clockMode === '30' ? '#FFFFFF' : '#78350F',
                      border: '1px solid #D4A017', cursor: 'pointer'
                    }}>
                    ⏳ 30 Ghati Clock
                  </button>
                  <button onClick={() => setClockMode('60')}
                    style={{
                      padding: '4px 10px', fontSize: '0.75rem', fontWeight: 700, borderRadius: 6,
                      background: clockMode === '60' ? '#D97706' : '#FFF3D0',
                      color: clockMode === '60' ? '#FFFFFF' : '#78350F',
                      border: '1px solid #D4A017', cursor: 'pointer'
                    }}>
                    60 Ghati Clock
                  </button>
                  <button onClick={() => setClockMode('equal')}
                    style={{
                      padding: '4px 10px', fontSize: '0.75rem', fontWeight: 700, borderRadius: 6,
                      background: clockMode === 'equal' ? '#D97706' : '#FFF3D0',
                      color: clockMode === 'equal' ? '#FFFFFF' : '#78350F',
                      border: '1px solid #D4A017', cursor: 'pointer'
                    }}>
                    समान घटी
                  </button>
                </div>

                {/* Big Vedic Digital Display */}
                <div style={{ textAlign: 'center', margin: '14px 0 6px 0' }}>
                  <div style={{
                    fontSize: '3.1rem', fontWeight: 900, color: '#8B0000',
                    letterSpacing: '1px', lineHeight: 1, fontFamily: 'monospace'
                  }}>
                    {String(dispG).padStart(2, '0')}:
                    {String(dispP).padStart(2, '0')}:
                    <span style={{ fontSize: '2.5rem' }}>{String(dispV).padStart(2, '0')}</span>
                  </div>
                  <div style={{
                    fontSize: '0.9rem', fontWeight: 800, color: '#6B21A8',
                    borderBottom: '2px solid #B45309', display: 'inline-block',
                    paddingBottom: 2, marginTop: 6
                  }}>
                    {lang === 'hi' ? 'घटी : पल : विपल' : 'Ghati : Pal : Vipal'}
                  </div>
                </div>

                {/* Sunrise / Sunset Markers */}
                <div style={{
                  display: 'flex', justifyContent: 'space-between',
                  fontSize: '0.82rem', fontWeight: 700, color: '#78350F',
                  margin: '14px 0 10px 0'
                }}>
                  <span>Sunrise 🌅 {clockMode === '60' ? '00:00:00' : '00:00:00'}</span>
                  <span>Sunset 🌇 {clockMode === '60' ? '30:00:00' : '30:00:00'}</span>
                </div>

                {/* Classical Panchang Header */}
                <div style={{
                  textAlign: 'center', fontSize: '0.86rem', fontWeight: 700,
                  color: '#7F1D1D', padding: '8px 0', borderTop: '1px solid #D4A017',
                  borderBottom: '1px solid #D4A017', lineHeight: 1.4
                }}>
                  <div>{lang === 'hi' ? panchang.header_line_hi : panchang.header_line_en}</div>
                </div>

                {/* Gregorian Clock Section */}
                <div style={{ textAlign: 'center', marginTop: 14 }}>
                  <div style={{ fontSize: '0.85rem', fontWeight: 800, color: '#78350F' }}>
                    {lang === 'hi' ? 'आधुनिक ग्रेगोरियन समय' : 'Gregorian Time'}
                  </div>
                  <div style={{
                    fontSize: '2.4rem', fontWeight: 900, color: '#8B0000',
                    margin: '4px 0', fontFamily: 'monospace'
                  }}>
                    {currentHours}:{currentMinutes}:<span style={{ fontSize: '1.9rem' }}>{currentSeconds}</span>
                  </div>
                  <div style={{
                    fontSize: '0.8rem', fontWeight: 800, color: '#6B21A8',
                    borderBottom: '2px solid #B45309', display: 'inline-block',
                    paddingBottom: 2
                  }}>
                    {lang === 'hi' ? 'घंटे : मिनट : सेकंड' : 'Hours : Minutes : Seconds'}
                  </div>

                  <div style={{
                    display: 'flex', justifyContent: 'space-between',
                    fontSize: '0.8rem', fontWeight: 700, color: '#78350F',
                    marginTop: 10
                  }}>
                    <span>Sunrise 🌅 {astro.sunrise_short}</span>
                    <span>Sunset 🌇 {astro.sunset_short}</span>
                  </div>

                  <div style={{
                    fontSize: '0.78rem', fontWeight: 700, color: '#78350F',
                    marginTop: 6
                  }}>
                    {now.toLocaleDateString(lang === 'hi' ? 'hi-IN' : 'en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}
                  </div>
                </div>

                {/* Footer Link */}
                <div style={{ textAlign: 'right', marginTop: 12, borderTop: '1px solid #D4A017', paddingTop: 6 }}>
                  <button onClick={() => setActiveTab('calculator')}
                    style={{ fontSize: '0.75rem', fontWeight: 800, color: '#78350F', textDecoration: 'underline', background: 'none', border: 'none', cursor: 'pointer' }}>
                    {lang === 'hi' ? 'जन्मेष्टकाल साधन ➔' : 'CALCULATE ISHTAKALA ➔'}
                  </button>
                </div>
              </div>
            </div>
          </div>

          {/* Right Side: Active Prahara, Muhurta & Phase Progress */}
          <div className="lg:col-span-6 space-y-4">
            {/* Active Prahara Card */}
            <div className="card p-4 border-l-4 border-orange-500">
              <div className="flex justify-between items-start mb-2">
                <div>
                  <span className="text-[10px] font-bold uppercase tracking-wider text-orange-800">
                    {lang === 'hi' ? 'वर्तमान अष्ट प्रहर (Active Prahara)' : 'Current Prahara'}
                  </span>
                  <h3 className="font-extrabold text-lg text-gray-900 mt-0.5">
                    {clockData.active_prahara?.name_hi}
                  </h3>
                </div>
                <span className="text-xs px-2.5 py-1 rounded-full font-bold bg-orange-100 text-orange-900 border border-orange-300">
                  {clockData.active_prahara?.ghati_range}
                </span>
              </div>
              <p className="text-xs text-gray-700 leading-relaxed">
                {clockData.active_prahara?.desc_hi}
              </p>
              <div className="mt-2.5 pt-2 border-t border-gray-100 flex justify-between text-xs text-gray-600 font-semibold">
                <span>समय विस्तार: <strong>{clockData.active_prahara?.start}</strong> से <strong>{clockData.active_prahara?.end}</strong></span>
                <span>अवस्था: <strong>{astro.phase_hi}</strong></span>
              </div>
            </div>

            {/* Active 30-Muhurta Card */}
            <div className={`card p-4 border-l-4 ${clockData.active_muhurta?.nature === 'auspicious' ? 'border-green-500 bg-green-50/30' : 'border-amber-500 bg-amber-50/30'}`}>
              <div className="flex justify-between items-start mb-2">
                <div>
                  <span className="text-[10px] font-bold uppercase tracking-wider text-gray-500">
                    {lang === 'hi' ? 'वर्तमान त्रिंशन्मुहूर्त (Active Vedic Muhurta)' : 'Current Muhurta'}
                  </span>
                  <h3 className="font-extrabold text-lg text-gray-900 mt-0.5">
                    मुहूर्त: {clockData.active_muhurta?.name_hi} ({clockData.active_muhurta?.name_en})
                  </h3>
                </div>
                <span className={`text-xs px-2.5 py-1 rounded-full font-bold border ${clockData.active_muhurta?.nature === 'auspicious' ? 'bg-green-100 text-green-900 border-green-300' : 'bg-red-100 text-red-900 border-red-300'}`}>
                  {clockData.active_muhurta?.nature_hi}
                </span>
              </div>
              <div className="grid grid-cols-2 gap-2 text-xs text-gray-700">
                <div><strong>अधिष्ठाता देवता:</strong> {clockData.active_muhurta?.deity}</div>
                <div><strong>अवधि:</strong> {clockData.active_muhurta?.duration_minutes} मिनट</div>
                <div><strong>प्रारम्भ:</strong> {clockData.active_muhurta?.start}</div>
                <div><strong>समाप्ति:</strong> {clockData.active_muhurta?.end}</div>
              </div>
              <div className="mt-2 pt-2 border-t text-[11px] text-gray-600">
                शेष समय: <strong>{clockData.active_muhurta?.remaining_minutes} मिनट</strong>
              </div>
            </div>

            {/* Dinamana vs Ratrimana Ratio Card */}
            <div className="card p-4">
              <div className="text-xs font-bold text-gray-900 mb-2">
                {lang === 'hi' ? 'आज का दिनमान एवं रात्रिमान अनुपात' : 'Dinamana & Ratrimana Balance'}
              </div>
              <div className="grid grid-cols-2 gap-3 text-xs mb-3">
                <div className="bg-amber-50 p-2.5 rounded-lg border border-amber-200">
                  <span className="text-amber-900 block text-[10px] font-bold uppercase">दिनमान (Day Length)</span>
                  <span className="text-base font-extrabold text-amber-950 font-mono block mt-0.5">{astro.dinamana_hms}</span>
                  <span className="text-[11px] text-amber-800">{astro.dinamana_ghati_hi}</span>
                </div>
                <div className="bg-indigo-50 p-2.5 rounded-lg border border-indigo-200">
                  <span className="text-indigo-900 block text-[10px] font-bold uppercase">रात्रिमान (Night Length)</span>
                  <span className="text-base font-extrabold text-indigo-950 font-mono block mt-0.5">{astro.ratrimana_hms}</span>
                  <span className="text-[11px] text-indigo-800">{astro.ratrimana_ghati_hi}</span>
                </div>
              </div>

              {/* Progress bar */}
              <div>
                <div className="flex justify-between text-[11px] text-gray-600 font-semibold mb-1">
                  <span>वर्तमान चरण प्रगति ({astro.phase_hi})</span>
                  <span>{astro.phase_progress_pct}%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2.5 overflow-hidden">
                  <div className="bg-gradient-to-r from-orange-500 to-red-600 h-2.5 rounded-full transition-all duration-500"
                    style={{ width: `${astro.phase_progress_pct}%` }}></div>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ── TAB 2: BIRTH & EVENT ISHTAKALA CALCULATOR ── */}
      {activeTab === 'calculator' && (
        <div className="card p-5 space-y-5">
          <SectionHeader icon="🧮"
            title={lang === 'hi' ? 'जन्मेष्टकाल एवं घटना साधन कैलकुलेटर' : 'Birth & Event Ishtakala Calculator'}
            sub={lang === 'hi' ? 'सूर्योदय से जन्म समय का शुद्ध वैदिक इष्टकाल (घटी, पल, विपल) साधन' : 'Exact Vedic Ishtakala calculation for birth chart Lagna derivation'}/>

          <form onSubmit={handleCalculateIshtakala} className="grid grid-cols-1 sm:grid-cols-3 gap-4 items-end bg-orange-50/70 p-4 rounded-xl border border-orange-200">
            <div>
              <label className="form-label">📅 {lang === 'hi' ? 'जन्म / घटना दिनांक' : 'Date'}</label>
              <input type="date" value={calcDate} onChange={e => setCalcDate(e.target.value)}
                className="form-input"/>
            </div>

            <div>
              <label className="form-label">⏰ {lang === 'hi' ? 'जन्म समय (24 Hours HH:MM:SS)' : 'Time (HH:MM:SS)'}</label>
              <input type="text" value={calcTime} onChange={e => setCalcTime(e.target.value)}
                placeholder="14:30:00" className="form-input"/>
            </div>

            <div>
              <button type="submit" disabled={calcLoading}
                className="btn-primary-panchang w-full" style={{ padding: '9px 16px' }}>
                {calcLoading ? '⏳ गणना हो रही है...' : (lang === 'hi' ? 'इष्टकाल निकालें' : 'Calculate Ishtakala')}
              </button>
            </div>
          </form>

          {/* Calculator Results */}
          {calcResult && (
            <div className="space-y-4 fade-in">
              {/* Highlight Result Banner */}
              <div className="card p-5 border-l-4 border-amber-600 bg-amber-50/50">
                <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-amber-200">
                  <div>
                    <span className="text-[10px] font-bold uppercase tracking-wider text-amber-900">
                      {lang === 'hi' ? 'मानक ज्योतिषीय इष्टकाल (Standard Ishtakala for Horoscopy)' : 'Standard Ishtakala'}
                    </span>
                    <h2 className="text-3xl font-extrabold text-amber-950 font-mono mt-1">
                      {calcResult.standard_ishtakala?.formatted}
                    </h2>
                    <div className="text-xs font-bold text-amber-900 mt-1">
                      {calcResult.standard_ishtakala?.formatted_hi} ({calcResult.standard_ishtakala?.prana} प्राण)
                    </div>
                  </div>

                  <div className="text-right">
                    <span className="text-xs px-3 py-1 rounded-full font-bold bg-amber-200 text-amber-950 border border-amber-300">
                      दशमलव घटी: {calcResult.standard_ishtakala?.decimal_ghati} घटी
                    </span>
                    <div className="text-xs text-gray-600 mt-1.5">
                      जन्म अवस्था: <strong>{calcResult.birth_phase_hi}</strong>
                    </div>
                  </div>
                </div>

                <p className="text-xs text-gray-800 leading-relaxed font-medium mt-3">
                  {calcResult.guidance_hi}
                </p>
              </div>

              {/* 4 Cards Grid of Technical Metrics */}
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                <div className="bg-white p-3.5 rounded-xl border border-gray-200 shadow-2xs">
                  <span className="text-gray-500 block text-[10px] uppercase font-bold">सूर्योदय (Sunrise)</span>
                  <span className="text-lg font-extrabold text-gray-900 font-mono block mt-1">{calcResult.sunrise}</span>
                  <span className="text-[11px] text-gray-500">सूर्यास्त: {calcResult.sunset}</span>
                </div>

                <div className="bg-white p-3.5 rounded-xl border border-gray-200 shadow-2xs">
                  <span className="text-gray-500 block text-[10px] uppercase font-bold">सूर्योदय से बीता समय</span>
                  <span className="text-lg font-extrabold text-indigo-950 font-mono block mt-1">{calcResult.elapsed_hms}</span>
                  <span className="text-[11px] text-gray-500">कुल घंटे: {calcResult.elapsed_hours} h</span>
                </div>

                <div className="bg-white p-3.5 rounded-xl border border-gray-200 shadow-2xs">
                  <span className="text-gray-500 block text-[10px] uppercase font-bold">दिनमान (Dinamana)</span>
                  <span className="text-lg font-extrabold text-amber-950 font-mono block mt-1">{calcResult.dinamana?.hms}</span>
                  <span className="text-[11px] text-amber-800 font-semibold">{calcResult.dinamana?.ghati_hi}</span>
                </div>

                <div className="bg-white p-3.5 rounded-xl border border-gray-200 shadow-2xs">
                  <span className="text-gray-500 block text-[10px] uppercase font-bold">रात्रिमान (Ratrimana)</span>
                  <span className="text-lg font-extrabold text-blue-950 font-mono block mt-1">{calcResult.ratrimana?.hms}</span>
                  <span className="text-[11px] text-blue-800 font-semibold">{calcResult.ratrimana?.ghati_hi}</span>
                </div>
              </div>

              {/* Dinamana-scaled comparison */}
              <div className="bg-white p-4 rounded-xl border border-orange-200 text-xs space-y-1">
                <div className="font-bold text-orange-950 flex items-center gap-1.5">
                  <span>📜</span> <span>दिनमान-आनुपातिक इष्टकाल (Scaled Clock Ishtakala):</span>
                </div>
                <div className="text-gray-700">
                  घटी-पल-विपल: <strong>{calcResult.scaled_ishtakala?.formatted_hi}</strong> (दशमलव: {calcResult.scaled_ishtakala?.decimal_ghati} घटी)
                </div>
                <div className="text-[11px] text-gray-500">
                  (यह दिनमान को 30 घटी व रात्रिमान को 30 घटी मानकर सूर्यास्त-आधारित दिन/रात घड़ियों में प्रयुक्त होता है)।
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      {/* ── TAB 3: REVERSE ISHTAKALA CONVERTER ── */}
      {activeTab === 'reverse' && (
        <div className="card p-5 space-y-5">
          <SectionHeader icon="🔄"
            title={lang === 'hi' ? 'इष्टकाल से आधुनिक समय परिवर्तक' : 'Reverse Ishtakala to Clock Time Converter'}
            sub={lang === 'hi' ? 'प्राचीन हस्तलिखित कुण्डली का इष्टकाल दर्ज करें और आधुनिक घड़ी का समय (HH:MM:SS) प्राप्त करें' : 'Convert traditional Ghati:Pal:Vipal into exact modern 24-hr standard time'}/>

          <form onSubmit={handleReverseIshtakala} className="bg-amber-50/70 p-4 rounded-xl border border-amber-200 space-y-3">
            <div className="grid grid-cols-1 sm:grid-cols-4 gap-3 items-end">
              <div>
                <label className="form-label">📅 {lang === 'hi' ? 'दिनांक (Date)' : 'Date'}</label>
                <input type="date" value={revDate} onChange={e => setRevDate(e.target.value)}
                  className="form-input"/>
              </div>

              <div>
                <label className="form-label">घटी (Ghati 0–59)</label>
                <input type="number" min="0" max="59" value={revGhati} onChange={e => setRevGhati(e.target.value)}
                  className="form-input"/>
              </div>

              <div>
                <label className="form-label">पल (Pal 0–59)</label>
                <input type="number" min="0" max="59" value={revPal} onChange={e => setRevPal(e.target.value)}
                  className="form-input"/>
              </div>

              <div>
                <label className="form-label">विपल (Vipal 0–59)</label>
                <input type="number" min="0" max="59" value={revVipal} onChange={e => setRevVipal(e.target.value)}
                  className="form-input"/>
              </div>
            </div>

            <div className="flex flex-wrap items-center justify-between gap-3 pt-2">
              <label className="flex items-center gap-2 text-xs font-bold text-gray-800 cursor-pointer">
                <input type="checkbox" checked={revScaled} onChange={e => setRevScaled(e.target.checked)}
                  className="rounded text-orange-600 focus:ring-orange-500"/>
                <span>दिनमान-आनुपातिक घटी (Scaled Savana Ghati) का उपयोग करें</span>
              </label>

              <button type="submit" disabled={revLoading}
                className="btn-primary-panchang" style={{ padding: '8px 18px' }}>
                {revLoading ? '⏳ गणना हो रही है...' : (lang === 'hi' ? 'घड़ी का समय निकालें' : 'Convert to Clock Time')}
              </button>
            </div>
          </form>

          {/* Reverse Result Card */}
          {revResult && (
            <div className="card p-5 border-l-4 border-green-600 bg-green-50/40 fade-in">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div>
                  <span className="text-[10px] font-bold uppercase tracking-wider text-green-900">
                    {lang === 'hi' ? 'परिवर्तित मानक घड़ी का समय (Converted Clock Time)' : 'Resulting Clock Time'}
                  </span>
                  <h2 className="text-3xl font-extrabold text-green-950 font-mono mt-1">
                    {revResult.resulting_time}
                  </h2>
                  <div className="text-xs font-bold text-green-900 mt-1">
                    {revResult.resulting_display}
                  </div>
                </div>

                <div className="text-right text-xs text-gray-700 space-y-1">
                  <div>उस दिन का सूर्योदय: <strong>{revResult.sunrise}</strong></div>
                  <div>उस दिन का सूर्यास्त: <strong>{revResult.sunset}</strong></div>
                  {revResult.is_next_day && (
                    <span className="text-amber-800 font-bold bg-amber-100 px-2 py-0.5 rounded text-[11px]">
                      ⚠️ यह समय अगले दिन सूर्योदय से पूर्व का है
                    </span>
                  )}
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      {/* ── TAB 4: 30 VEDIC MUHURTAS COMPLETE DIRECTORY ── */}
      {activeTab === 'muhurta' && (
        <div className="card p-5 space-y-4">
          <SectionHeader icon="☸️"
            title={lang === 'hi' ? 'दैनिक 30 वैदिक मुहूर्त तालिका (त्रिंशन्मुहूर्त)' : '30 Daily Vedic Muhurtas Directory'}
            sub={lang === 'hi' ? 'सूर्य सिद्धान्त एवं तैत्तिरीय ब्राह्मण अनुसार दिन के 15 एवं रात्रि के 15 मुहूर्त व उनके अधिष्ठाता देवता' : 'Canonical 15 Day & 15 Night Muhurtas with ruling deities and nature'}/>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
            {/* Day Muhurtas */}
            <div className="space-y-2">
              <div className="font-extrabold text-sm text-amber-950 bg-amber-100/70 p-2.5 rounded-lg border border-amber-300 flex justify-between">
                <span>☀️ दिन के 15 मुहूर्त (Day Muhurtas)</span>
                <span>सूर्योदय से सूर्यास्त</span>
              </div>
              <div className="space-y-1.5 max-h-[550px] overflow-y-auto pr-1">
                {[
                  { index: 1, name: "रुद्र", deity: "भगवान शिव", nature: "अशुभ" },
                  { index: 2, name: "आहि", deity: "सर्प / भुजंग", nature: "अशुभ" },
                  { index: 3, name: "मित्र", deity: "मित्र देव (सूर्य)", nature: "शुभ" },
                  { index: 4, name: "पितृ", deity: "अर्यमा / पितृगण", nature: "अशुभ" },
                  { index: 5, name: "वसु", deity: "अष्ट वसु", nature: "शुभ" },
                  { index: 6, name: "वाराह", deity: "भगवान वराह", nature: "शुभ" },
                  { index: 7, name: "विश्वेदेवा", deity: "विश्वेदेवगण", nature: "शुभ" },
                  { index: 8, name: "विधि", deity: "विधाता / ब्रह्मा", nature: "शुभ" },
                  { index: 9, name: "सतमुखि", deity: "सरस्वती / वाणी", nature: "शुभ" },
                  { index: 10, name: "पुरुहूत", deity: "इन्द्र देव", nature: "अशुभ" },
                  { index: 11, name: "वाहिनी", deity: "अग्नि देव", nature: "अशुभ" },
                  { index: 12, name: "नक्तंचरा", deity: "राक्षस", nature: "अशुभ" },
                  { index: 13, name: "वरुण", deity: "वरुण देव (जल)", nature: "शुभ" },
                  { index: 14, name: "अर्यमा", deity: "अर्यमा", nature: "शुभ" },
                  { index: 15, name: "भग", deity: "भग देव", nature: "अशुभ" },
                ].map(m => {
                  const isCurrent = (clockData?.active_muhurta?.index === m.index);
                  return (
                    <div key={m.index} className={`p-2.5 rounded-lg border transition flex justify-between items-center ${
                      isCurrent ? 'bg-orange-100 border-orange-400 font-bold ring-2 ring-orange-400' : 'bg-white border-gray-200'
                    }`}>
                      <div>
                        <span className="text-gray-500 font-mono text-[10px] mr-1.5">{m.index}.</span>
                        <strong className="text-gray-900 text-sm">{m.name}</strong>
                        <span className="text-gray-500 text-[11px] ml-2">({m.deity})</span>
                      </div>
                      <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${
                        m.nature === 'शुभ' ? 'bg-green-100 text-green-900' : 'bg-red-100 text-red-900'
                      }`}>
                        {m.nature} {isCurrent ? '• सक्रिय' : ''}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Night Muhurtas */}
            <div className="space-y-2">
              <div className="font-extrabold text-sm text-indigo-950 bg-indigo-100/70 p-2.5 rounded-lg border border-indigo-300 flex justify-between">
                <span>🌙 रात्रि के 15 मुहूर्त (Night Muhurtas)</span>
                <span>सूर्यास्त से सूर्योदय</span>
              </div>
              <div className="space-y-1.5 max-h-[550px] overflow-y-auto pr-1">
                {[
                  { index: 16, name: "गिरिश", deity: "शिव / भूतनाथ", nature: "अशुभ" },
                  { index: 17, name: "अजैकपाद", deity: "अजैकपाद रुद्र", nature: "अशुभ" },
                  { index: 18, name: "अहिर्बुध्न्य", deity: "शेषनाग", nature: "शुभ" },
                  { index: 19, name: "पूषा", deity: "पूषा देव", nature: "शुभ" },
                  { index: 20, name: "अश्विनी", deity: "अश्विनीकुमार", nature: "शुभ" },
                  { index: 21, name: "यम", deity: "यमराज", nature: "अशुभ" },
                  { index: 22, name: "अग्नि", deity: "वैश्वानर अग्नि", nature: "अशुभ" },
                  { index: 23, name: "विधाता", deity: "विधाता / कुबेर", nature: "शुभ" },
                  { index: 24, name: "कण्ड", deity: "चन्द्रमा (सोम)", nature: "शुभ" },
                  { index: 25, name: "अदिति", deity: "देवमाता अदिति", nature: "शुभ" },
                  { index: 26, name: "जीव / अमृत", deity: "बृहस्पति (गुरु)", nature: "अति शुभ" },
                  { index: 27, name: "विष्णु", deity: "भगवान नारायण", nature: "परम शुभ" },
                  { index: 28, name: "द्युमद्गद्युति", deity: "उषा / प्रभा", nature: "शुभ" },
                  { index: 29, name: "ब्रह्मा (ब्रह्ममुहूर्त)", deity: "परब्रह्म परमात्मा", nature: "सर्वश्रेष्ठ" },
                  { index: 30, name: "समुद्र", deity: "समुद्र / जलनिधि", nature: "शुभ" },
                ].map(m => {
                  const isCurrent = (clockData?.active_muhurta?.index === m.index);
                  return (
                    <div key={m.index} className={`p-2.5 rounded-lg border transition flex justify-between items-center ${
                      isCurrent ? 'bg-orange-100 border-orange-400 font-bold ring-2 ring-orange-400' : 'bg-white border-gray-200'
                    }`}>
                      <div>
                        <span className="text-gray-500 font-mono text-[10px] mr-1.5">{m.index}.</span>
                        <strong className="text-gray-900 text-sm">{m.name}</strong>
                        <span className="text-gray-500 text-[11px] ml-2">({m.deity})</span>
                      </div>
                      <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${
                        m.nature.includes('शुभ') ? 'bg-green-100 text-green-900' : 'bg-red-100 text-red-900'
                      }`}>
                        {m.nature} {isCurrent ? '• सक्रिय' : ''}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ── TAB 5: VEDIC TIME MEASUREMENT UNITS DIRECTORY ── */}
      {activeTab === 'units' && (
        <div className="card p-5 space-y-4">
          <SectionHeader icon="📜"
            title={lang === 'hi' ? 'वैदिक काल गणना की प्राचीन इकाइयाँ (त्रुटि से कल्प तक)' : 'Ancient Vedic Time Measurement Scale'}
            sub={lang === 'hi' ? 'सूर्य सिद्धान्त एवं श्रीमद्भागवत अनुसार सूक्ष्मतम त्रुटि से लेकर ब्रह्मा के कल्प तक का विशद विवरण' : 'Surya Siddhanta & Vedic literature chronology hierarchy' }/>

          <div className="overflow-x-auto rounded-xl border border-gray-200">
            <table className="w-full text-left text-xs border-collapse">
              <thead className="bg-orange-500 text-white font-semibold">
                <tr>
                  <th className="p-3">वैदिक इकाई (Unit Name)</th>
                  <th className="p-3">आधुनिक समय समतुल्य (Modern Equivalent)</th>
                  <th className="p-3">शास्त्रीय परिभाषा व गणना (Definition)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100 bg-white">
                {(clockData?.units_reference || []).map((u, i) => (
                  <tr key={i} className="hover:bg-amber-50/60 transition">
                    <td className="p-3 font-bold text-gray-900">{u.unit_hi}</td>
                    <td className="p-3 font-mono text-orange-950 font-bold">{u.equivalent}</td>
                    <td className="p-3 text-gray-700">{u.definition}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
'''

# Replace VedicTimeView in index.html
with open('templates/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
start_marker = '// ─────────────────────────────────────────────\n// VEDIC TIME & ISHTAKALA VIEW'
end_marker = '// ─────────────────────────────────────────────\n// YEARLY PATRA VIEW'

idx1 = text.find(start_marker)
idx2 = text.find(end_marker)

assert idx1 != -1 and idx2 != -1, "Markers not found"

new_text = text[:idx1] + VEDIC_TIME_VIEW_CODE.strip() + '\n\n' + text[idx2:]

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(new_text)

print("Replaced VedicTimeView with rock-solid ticker in templates/index.html!")
