
// ─────────────────────────────────────────────
// 1. VEDIC SANKALPA CARD
// ─────────────────────────────────────────────
function SankalpaCard({ sankalpa, lang }) {
  const [copied, setCopied] = useState(false);
  const [showMeaning, setShowMeaning] = useState(false);

  if (!sankalpa) return null;

  const handleCopy = () => {
    navigator.clipboard.writeText(sankalpa.sanskrit);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  return (
    <div className="card p-4 border-2 border-yellow-400 bg-gradient-to-r from-amber-50 via-yellow-50 to-orange-50 shadow-md">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-yellow-300 pb-2.5 mb-3">
        <div className="flex items-center gap-2">
          <span className="text-2xl">🪷</span>
          <div>
            <h3 className="font-bold text-base text-red-950">
              {lang==='hi'?'दैनिक वैदिक संकल्प मंत्र':'Daily Vedic Sankalpa Mantra'}
            </h3>
            <p className="text-[11px] text-gray-600">
              {lang==='hi'?'देश, काल, संवत्सर, तिथि व वार अनुसार शुद्ध संस्कृत संकल्प':'Authentic Sanskrit Sankalpa for Puja, Rituals & Fasting'}
            </p>
          </div>
        </div>
        <div className="flex items-center gap-2">
          <button onClick={() => setShowMeaning(!showMeaning)}
            className="text-xs bg-yellow-100 hover:bg-yellow-200 text-yellow-900 font-bold px-2.5 py-1 rounded-lg border border-yellow-300 transition shadow-sm">
            📜 {showMeaning ? (lang==='hi'?'भावार्थ छिपाएं':'Hide Meaning') : (lang==='hi'?'सरल हिन्दी भावार्थ':'View Meaning')}
          </button>
          <button onClick={handleCopy}
            className="text-xs bg-orange-600 hover:bg-orange-700 text-white font-bold px-3 py-1 rounded-lg transition shadow-sm flex items-center gap-1">
            {copied ? '✅ कॉपी हो गया!' : '📋 संकल्प कॉपी करें'}
          </button>
        </div>
      </div>

      {/* Sanskrit Text Box */}
      <div className="bg-white/90 p-3.5 rounded-xl border border-yellow-300 shadow-inner font-serif text-sm md:text-base leading-relaxed text-red-950 font-medium select-all">
        {sankalpa.sanskrit}
      </div>

      {/* Meaning Accordion */}
      {showMeaning && (
        <div className="mt-3 p-3 bg-amber-100/70 border border-amber-300 rounded-xl text-xs text-amber-950 leading-relaxed fade-in">
          <span className="font-bold text-amber-900 block mb-1">📖 सरल हिन्दी भावार्थ (Meaning):</span>
          {sankalpa.hindi}
        </div>
      )}

      {/* Elements Badges */}
      {sankalpa.elements && (
        <div className="flex flex-wrap gap-1.5 mt-3 pt-2.5 border-t border-yellow-200 text-[11px]">
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            📍 {sankalpa.elements.city}
          </span>
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            विक्रम संवत्: {sankalpa.elements.samvat}
          </span>
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            मास: {sankalpa.elements.masa} ({sankalpa.elements.paksha})
          </span>
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            तिथि: {sankalpa.elements.tithi}
          </span>
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            वार: {sankalpa.elements.vara}
          </span>
          <span className="bg-white/80 px-2 py-0.5 rounded border border-yellow-300 font-semibold text-gray-800">
            नक्षत्र: {sankalpa.elements.nakshatra}
          </span>
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────
// 2. BHADRA DETAILED CARD
// ─────────────────────────────────────────────
function BhadraDetailedCard({ bhadra, lang }) {
  if (!bhadra) return null;

  return (
    <div className={`card p-4 border-l-4 ${bhadra.is_active && bhadra.is_inauspicious_on_earth ? 'border-red-600 bg-red-50/50' : (bhadra.is_active ? 'border-blue-500 bg-blue-50/40' : 'border-green-600 bg-green-50/40')}`}>
      <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
        <div className="flex items-center gap-2">
          <span className="text-xl">🛡️</span>
          <h3 className="font-bold text-sm md:text-base text-gray-900">
            {lang==='hi'?'भद्रा विचार एवं वास (Bhadra Analysis)':'Bhadra Analysis & Loka'}
          </h3>
        </div>
        <div className="flex items-center gap-2">
          {bhadra.is_active ? (
            <span className={`text-xs px-2.5 py-0.5 rounded-full font-bold border ${bhadra.loka_badge}`}>
              वास: {bhadra.nivasa_loka}
            </span>
          ) : (
            <span className="text-xs bg-green-100 text-green-800 px-2.5 py-0.5 rounded-full font-bold border border-green-300">
              भद्रा नहीं है (दोषरहित)
            </span>
          )}
        </div>
      </div>

      <div className="text-xs text-gray-800 leading-relaxed">
        {bhadra.is_active ? (
          <div className="space-y-2">
            <div className="bg-white/90 p-2.5 rounded-lg border border-gray-200">
              <span className="font-bold text-gray-900 block mb-0.5">🌐 भद्रा का वास विचार:</span>
              {bhadra.nivasa_desc}
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
              <div className="bg-red-50 p-2 rounded border border-red-200 text-red-900">
                <strong>⚠️ भद्रा मुख:</strong> {bhadra.mukha_desc}
              </div>
              <div className="bg-green-50 p-2 rounded border border-green-200 text-green-900">
                <strong>✨ भद्रा पुच्छ:</strong> {bhadra.puchha_desc}
              </div>
            </div>
            <div className="font-semibold text-red-950 bg-yellow-100/70 p-2 rounded border border-yellow-300">
              {bhadra.general_advice} (समाप्ति: {bhadra.ends || 'तय समय'})
            </div>
          </div>
        ) : (
          <div className="text-gray-700 bg-white/80 p-2 rounded-lg border border-green-200">
            आज विष्टि करण (भद्रा) सक्रिय नहीं है। सभी शुभ कार्य (विवाह, मुंडन, गृह प्रवेश, रक्षाबंधन, नवीन व्यापार) निर्विघ्न किए जा सकते हैं।
          </div>
        )}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// 3. AUSPICIOUS MUHURATS (VIVAH, GRIHA PRAVESH, VAHAN, PROPERTY)
// ─────────────────────────────────────────────
function AuspiciousMuhuratsCard({ muhurats, lang }) {
  if (!muhurats) return null;

  const items = [
    { key: 'vivah', icon: '💍', nameHi: 'विवाह मुहूर्त', nameEn: 'Vivah (Marriage)', data: muhurats.vivah },
    { key: 'griha_pravesh', icon: '🏡', nameHi: 'गृह प्रवेश', nameEn: 'Griha Pravesh', data: muhurats.griha_pravesh },
    { key: 'vahan', icon: '🚗', nameHi: 'वाहन क्रय मुहूर्त', nameEn: 'Vehicle Purchase', data: muhurats.vahan },
    { key: 'property', icon: '🏢', nameHi: 'संपत्ति / भूमि क्रय', nameEn: 'Property Registry', data: muhurats.property },
  ];

  return (
    <div className="card p-4">
      <SectionHeader icon="✨"
        title={lang==='hi'?'शुभ संस्कार एवं कार्य मुहूर्त':'Auspicious Samskara & Action Muhurats'}
        sub={lang==='hi'?'विवाह, गृह प्रवेश, वाहन क्रय एवं भूमि रजिस्ट्री हेतु दिन की अनुकूलता':'Day-wise Suitability for Marriage, House Warming, Vehicle & Property'}/>

      {muhurats.is_kharmas && (
        <div className="mb-3 bg-red-100 text-red-900 text-xs p-2 rounded-lg border border-red-300 font-bold flex items-center gap-2">
          <span>⚠️</span>
          <span>{muhurats.kharmas_desc}</span>
        </div>
      )}

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        {items.map(it => {
          const d = it.data || {};
          const isFav = d.is_favorable;
          return (
            <div key={it.key} className={`p-3 rounded-xl border flex flex-col justify-between transition ${isFav ? 'bg-green-50/80 border-green-300 shadow-sm' : 'bg-gray-50 border-gray-200'}`}>
              <div>
                <div className="flex items-center justify-between gap-1 mb-2">
                  <div className="flex items-center gap-1.5 font-bold text-sm text-gray-900">
                    <span className="text-xl">{it.icon}</span>
                    <span>{lang==='hi'?it.nameHi:it.nameEn}</span>
                  </div>
                  <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${isFav ? 'bg-green-600 text-white' : 'bg-gray-200 text-gray-700'}`}>
                    {isFav ? 'शुभ योग' : 'सामान्य'}
                  </span>
                </div>
                <div className="text-xs font-semibold text-gray-800 mb-1">
                  {d.status_hi}
                </div>
                <div className="text-[11px] text-gray-600 leading-snug">
                  {d.reason}
                </div>
              </div>

              {d.best_lagna && (
                <div className="mt-2 pt-2 border-t border-gray-200/70 text-[11px]">
                  <span className="text-gray-500 font-medium">अनुशंसित लग्न: </span>
                  <span className="font-bold text-indigo-900">{d.best_lagna}</span>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// 4. 24-HOUR LAGNA TABLE (लग्न सारणी)
// ─────────────────────────────────────────────
function LagnaTableCard({ lagnas, lang }) {
  if (!lagnas || lagnas.length === 0) return null;

  return (
    <div className="card p-4">
      <SectionHeader icon="🏛️"
        title={lang==='hi'?'24 घंटे की लग्न उदय सारणी':'24-Hour Lagna (Ascendant) Table'}
        sub={lang==='hi'?'सूर्योदय से अगले सूर्योदय तक 12 लग्नों का उदय एवं समाप्ति समय (Drik Sidereal Houses)':'Complete Daily Sidereal Ascendant Transitions & Durations'}/>

      <div className="overflow-x-auto text-xs">
        <table className="min-w-full divide-y divide-gray-200 border rounded-lg overflow-hidden">
          <thead className="bg-gradient-to-r from-orange-500 to-amber-600 text-white">
            <tr>
              <th className="p-2 text-center w-10">#</th>
              <th className="p-2 text-left">लग्न राशि (Ascendant Sign)</th>
              <th className="p-2 text-left">प्रकृति (Nature)</th>
              <th className="p-2 text-left">प्रारम्भ समय</th>
              <th className="p-2 text-left">समाप्ति समय</th>
              <th className="p-2 text-left">अवधि (Duration)</th>
              <th className="p-2 text-left">शुभता व उपयोग</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100 font-medium">
            {lagnas.map((l, idx) => (
              <tr key={idx} className={idx % 2 === 0 ? 'bg-white hover:bg-yellow-50' : 'bg-gray-50 hover:bg-yellow-50'}>
                <td className="p-2 text-center font-mono text-gray-500">{idx + 1}</td>
                <td className="p-2 font-bold text-sm text-red-950">
                  {l.rashi_hi} <span className="text-xs font-normal text-gray-500">({l.rashi_en})</span>
                </td>
                <td className="p-2">
                  <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${l.is_sthira ? 'bg-green-100 text-green-800 border border-green-300' : (l.is_chara ? 'bg-blue-100 text-blue-800 border border-blue-300' : 'bg-yellow-100 text-yellow-800 border border-yellow-300')}`}>
                    {l.nature_hi}
                  </span>
                </td>
                <td className="p-2 font-mono font-bold text-gray-800">{l.start}</td>
                <td className="p-2 font-mono font-bold text-gray-800">{l.end}</td>
                <td className="p-2 font-mono text-gray-600">{l.duration_min} मिनट</td>
                <td className="p-2 text-[11px] text-gray-700">
                  {l.is_sthira ? 'गृह प्रवेश, विवाह व स्थायी निवेश हेतु सर्वोत्तम' : (l.is_chara ? 'यात्रा, वाहन क्रय व गतिमान कार्य हेतु उत्तम' : 'विद्यारम्भ व सामान्य कार्य')}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// 5. 24-HOUR HORA TABLE (होरा चक्र)
// ─────────────────────────────────────────────
function HoraTableCard({ horas, lang }) {
  const [period, setPeriod] = useState('day'); // 'day' or 'night'

  if (!horas || horas.length === 0) return null;

  const filtered = horas.filter(h => h.period === period);

  return (
    <div className="card p-4">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-yellow-200 pb-2 mb-3">
        <SectionHeader icon="⏱️"
          title={lang==='hi'?'दैनिक 24 होरा चक्र':'24-Hour Hora Table'}
          sub={lang==='hi'?'दिन व रात्रि की 24 होराओं का सटीक समय व कार्य सिद्धि मार्गदर्शन':'Planetary Hours & Auspicious Task Guidance'}/>
        <div className="flex bg-gray-100 p-1 rounded-xl border border-gray-200 text-xs">
          <button onClick={() => setPeriod('day')}
            className={`px-3 py-1 font-bold rounded-lg transition ${period==='day'?'bg-orange-500 text-white shadow':'text-gray-600'}`}>
            ☀️ {lang==='hi'?'दिन की होरा (12)':'Day Horas (12)'}
          </button>
          <button onClick={() => setPeriod('night')}
            className={`px-3 py-1 font-bold rounded-lg transition ${period==='night'?'bg-orange-500 text-white shadow':'text-gray-600'}`}>
            🌙 {lang==='hi'?'रात्रि की होरा (12)':'Night Horas (12)'}
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-2.5 text-xs">
        {filtered.map(h => (
          <div key={h.num} className={`p-2.5 rounded-xl border flex flex-col justify-between ${h.is_shubh ? 'bg-amber-50/50 border-amber-200 hover:bg-amber-100/50' : 'bg-gray-50 border-gray-200 hover:bg-gray-100'}`}>
            <div>
              <div className="flex items-center justify-between mb-1.5">
                <div className="flex items-center gap-1.5 font-bold text-sm text-gray-900">
                  <span className="text-lg">{h.icon}</span>
                  <span>{h.lord_hi} होरा</span>
                </div>
                <span className={`text-[10px] px-1.5 py-0.2 rounded font-bold ${h.is_shubh ? 'bg-green-100 text-green-800' : 'bg-gray-200 text-gray-700'}`}>
                  {h.is_shubh ? 'शुभ' : 'मध्यम'}
                </span>
              </div>
              <div className="text-[11px] font-mono font-bold text-orange-950 mb-1">
                ⏱️ {h.start} – {h.end}
              </div>
              <div className="text-[10px] text-gray-500 mb-1">
                प्रकृति: {h.nature}
              </div>
            </div>
            <div className="text-[10px] text-gray-700 bg-white/70 p-1.5 rounded border border-gray-100 mt-1">
              <strong>उपयुक्त:</strong> {h.suitable}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// 6. PERSONALIZED TARABALA & CHANDRABALA CALCULATOR
// ─────────────────────────────────────────────
function TarabalaCard({ transitNak, transitRashi, lang }) {
  const [birthNak, setBirthNak] = useState(0); // Ashwini
  const [birthRashi, setBirthRashi] = useState(0); // Mesha
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const NAKSHATRAS = [
    "1. अश्विनी (Ashwini)", "2. भरणी (Bharani)", "3. कृत्तिका (Krittika)", "4. रोहिणी (Rohini)",
    "5. मृगशिरा (Mrigashira)", "6. आर्द्रा (Ardra)", "7. पुनर्वसु (Punarvasu)", "8. पुष्य (Pushya)",
    "9. आश्लेषा (Ashlesha)", "10. मघा (Magha)", "11. पूर्वाफाल्गुनी (Purva Phalguni)", "12. उत्तराफाल्गुनी (Uttara Phalguni)",
    "13. हस्त (Hasta)", "14. चित्रा (Chitra)", "15. स्वाती (Swati)", "16. विशाखा (Vishakha)",
    "17. अनुराधा (Anuradha)", "18. ज्येष्ठा (Jyeshtha)", "19. मूल (Mula)", "20. पूर्वाषाढ़ा (Purva Ashadha)",
    "21. उत्तराषाढ़ा (Uttara Ashadha)", "22. श्रवण (Shravana)", "23. धनिष्ठा (Dhanishta)", "24. शतभिषा (Shatabhisha)",
    "25. पूर्वाभाद्रपद (Purva Bhadrapada)", "26. उत्तराभाद्रपद (Uttara Bhadrapada)", "27. रेवती (Revati)"
  ];

  const RASHIS = [
    "1. मेष (Aries)", "2. वृषभ (Taurus)", "3. मिथुन (Gemini)", "4. कर्क (Cancer)",
    "5. सिंह (Leo)", "6. कन्या (Virgo)", "7. तुला (Libra)", "8. वृश्चिक (Scorpio)",
    "9. धनु (Sagittarius)", "10. मकर (Capricorn)", "11. कुम्भ (Aquarius)", "12. मीन (Pisces)"
  ];

  const handleCompute = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/tarabala-chandrabala', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          birth_nak_idx: birthNak,
          birth_rashi_idx: birthRashi,
          transit_nak_idx: transitNak?.index || 0,
          transit_rashi_idx: transitRashi?.rashi_index || 0,
        })
      });
      const json = await res.json();
      if (json.success) setResult(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card p-4 border-l-4 border-purple-500 bg-purple-50/20">
      <SectionHeader icon="🌟"
        title={lang==='hi'?'व्यक्तिगत ताराबल एवं चन्द्रबल कैलकुलेटर':'Personalized Tarabala & Chandrabala'}
        sub={lang==='hi'?'अपने जन्म नक्षत्र एवं जन्म राशि के अनुसार आज के दिन की अनुकूलता जांचें':'Check today’s astrological suitability for your birth star & moon sign'}/>

      {/* Selectors Row */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 items-end mb-3 text-xs">
        <div>
          <label className="font-bold text-gray-700 block mb-1">
            ⭐ {lang==='hi'?'आपका जन्म नक्षत्र (Birth Star):':'Birth Nakshatra:'}
          </label>
          <select value={birthNak} onChange={e => setBirthNak(parseInt(e.target.value))}
            className="w-full bg-white border border-gray-300 rounded-lg p-2 text-xs">
            {NAKSHATRAS.map((n, i) => (
              <option key={i} value={i}>{n}</option>
            ))}
          </select>
        </div>

        <div>
          <label className="font-bold text-gray-700 block mb-1">
            🌙 {lang==='hi'?'आपकी जन्म राशि (Birth Moon Sign):':'Birth Moon Sign:'}
          </label>
          <select value={birthRashi} onChange={e => setBirthRashi(parseInt(e.target.value))}
            className="w-full bg-white border border-gray-300 rounded-lg p-2 text-xs">
            {RASHIS.map((r, i) => (
              <option key={i} value={i}>{r}</option>
            ))}
          </select>
        </div>

        <div>
          <button onClick={handleCompute} disabled={loading}
            className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold py-2 rounded-lg text-xs shadow transition">
            {loading ? '⏳ गणना हो रही है...' : '🔍 अनुकूलता जांचें (Check)'}
          </button>
        </div>
      </div>

      {/* Result Card */}
      {result && (
        <div className="bg-white p-3.5 rounded-xl border border-purple-200 space-y-3 fade-in text-xs">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-gray-200 pb-2">
            <span className="font-bold text-sm text-gray-900">
              🎯 समग्र फलादेश (Overall Verdict):
            </span>
            <span className={`text-xs px-3 py-1 rounded-full ${result.overall_badge}`}>
              {result.overall_verdict}
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {/* Tarabala */}
            <div className="p-3 bg-gray-50 rounded-lg border border-gray-200">
              <div className="flex items-center justify-between mb-1.5">
                <span className="font-bold text-gray-900">⭐ ताराबल: {result.tarabala.name_hi}</span>
                <span className={`text-[10px] px-2 py-0.5 rounded font-bold ${result.tarabala.badge}`}>
                  {result.tarabala.nature}
                </span>
              </div>
              <p className="text-[11px] text-gray-700 leading-snug">
                {result.tarabala.desc}
              </p>
            </div>

            {/* Chandrabala */}
            <div className="p-3 bg-gray-50 rounded-lg border border-gray-200">
              <div className="flex items-center justify-between mb-1.5">
                <span className="font-bold text-gray-900">🌙 चन्द्रबल: भाव {result.chandrabala.house_num}</span>
                <span className={`text-[10px] px-2 py-0.5 rounded font-bold border ${result.chandrabala.badge}`}>
                  {result.chandrabala.status_hi}
                </span>
              </div>
              <p className="text-[11px] text-gray-700 leading-snug">
                {result.chandrabala.desc}
              </p>
            </div>
          </div>

          {result.remedy && (
            <div className="p-2.5 bg-yellow-50 text-yellow-950 rounded-lg border border-yellow-200 text-[11px] font-medium leading-relaxed">
              {result.remedy}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────
// 7. SOLAR & LUNAR ECLIPSES VIEW (tab === 'eclipses')
// ─────────────────────────────────────────────
function EclipsesView({ year, lat, lon, tz, lang }) {
  const [eclipses, setEclipses] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    fetch('/api/eclipses', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ year, lat, lon, timezone: tz })
    })
      .then(r => r.json())
      .then(res => {
        if (res.success) setEclipses(res.eclipses || []);
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [year, lat, lon, tz]);

  if (loading) {
    return (
      <div className="card p-8 text-center text-gray-500 font-semibold">
        ⏳ {lang==='hi'?'ग्रहण एवं सूतक काल गणना जारी है...':'Computing Eclipses & Sutak Kaal...'}
      </div>
    );
  }

  return (
    <div className="fade-in space-y-4">
      <div className="card p-4">
        <SectionHeader icon="🌒"
          title={`${year} ${lang==='hi'?'सूर्य एवं चन्द्र ग्रहण एवं सूतक काल':'Solar & Lunar Eclipses Calendar'}`}
          sub={lang==='hi'?'खगोलीय दृश्यता, सूतक समय, स्पर्श, मध्य एवं मोक्ष विवरण (Swiss Ephemeris Drik Ganita)':'Local Visibility, Sutak Windows & Religious Rules'}/>

        {eclipses.length === 0 ? (
          <div className="p-8 text-center text-gray-500">
            {lang==='hi'?'इस वर्ष कोई प्रमुख ग्रहण नहीं है।':'No major eclipses this year.'}
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {eclipses.map((e, idx) => (
              <div key={idx} className={`card p-4 border-t-4 ${e.is_visible_locally ? 'border-amber-500 bg-amber-50/20' : 'border-gray-400 bg-gray-50/40'}`}>
                <div className="flex items-center justify-between gap-2 mb-2">
                  <div className="flex items-center gap-2">
                    <span className="text-2xl">{e.icon}</span>
                    <div>
                      <h3 className="font-bold text-base text-gray-900">
                        {e.type_hi} ({e.category_hi})
                      </h3>
                      <p className="text-xs text-gray-500 font-mono">
                        📅 {e.date_display} • ⏱️ परमग्रास (Max): {e.time_max}
                      </p>
                    </div>
                  </div>
                  <span className={`text-xs px-2.5 py-1 rounded-full font-bold ${e.is_visible_locally ? 'bg-orange-600 text-white shadow' : 'bg-gray-200 text-gray-700'}`}>
                    {e.is_visible_locally ? 'स्थानीय दृश्य' : 'अदृश्य'}
                  </span>
                </div>

                <div className="space-y-2 text-xs text-gray-800">
                  <div className="bg-white p-2.5 rounded-lg border border-gray-200">
                    <span className="font-bold block mb-0.5">🔭 स्थानीय दृश्यता (Local Visibility):</span>
                    {e.visibility_desc}
                  </div>

                  <div className={`p-2.5 rounded-lg border text-xs ${e.sutak_applicable ? 'bg-red-50 text-red-950 border-red-200' : 'bg-gray-100 text-gray-600 border-gray-200'}`}>
                    <div className="font-bold mb-1 flex items-center gap-1.5">
                      <span>🛑</span>
                      <span>सूतक काल (Sutak Kaal): {e.sutak_applicable ? 'सक्रिय व मान्य' : 'लागू नहीं'}</span>
                    </div>
                    {e.sutak_applicable ? (
                      <div>
                        सूतक प्रारम्भ: <strong>{e.sutak_start}</strong> | मोक्ष: <strong>{e.sutak_end}</strong>
                      </div>
                    ) : (
                      <div>
                        चूँकि यह ग्रहण आपके स्थान पर दृश्य नहीं है, अतः धर्मशास्त्र अनुसार सूतक एवं यम-नियम मान्य नहीं होंगे।
                      </div>
                    )}
                  </div>

                  <div className="text-[11px] text-gray-600 bg-white/70 p-2 rounded border border-gray-200">
                    📜 <strong>धार्मिक नियम: </strong> {e.rules}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
