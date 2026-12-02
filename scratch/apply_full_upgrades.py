# -*- coding: utf-8 -*-
import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Define the new UnifiedChandraTaraBalamCard and DailyRashiGocharCard and QuickFestivalSearchBar
components_code = '''
// ─────────────────────────────────────────────
// UNIFIED CHANDRABALAM & TARABALAM CARD (DEDUPLICATED)
// ─────────────────────────────────────────────
function UnifiedChandraTaraBalamCard({ cbTb, transitNak, transitRashi, lang }) {
  const [activeTab, setActiveTab] = React.useState('daily'); // 'daily' | 'personal'
  const [birthNak, setBirthNak] = React.useState(0); // Ashwini
  const [birthRashi, setBirthRashi] = React.useState(0); // Mesha
  const [result, setResult] = React.useState(null);
  const [loading, setLoading] = React.useState(false);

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
    <div className="card p-4 border border-amber-300 bg-amber-50/30 shadow-sm">
      <div className="flex flex-wrap justify-between items-center gap-2 mb-3 pb-2 border-b border-amber-200">
        <div className="flex items-center gap-2">
          <span className="text-2xl">⭐</span>
          <div>
            <h3 className="font-bold text-base text-amber-950">
              {lang==='hi'?'चन्द्रबलम एवं ताराबलम (दैनिक स्थिति व व्यक्तिगत परीक्षण)':'Daily Chandrabalam & Tarabalam Insights'}
            </h3>
            <p className="text-xs text-amber-800/80">
              {lang==='hi'?'दिन के प्रथम व द्वितीय प्रहर की शुभ राशियाँ अथवा अपने जन्म नक्षत्र अनुसार शुभाशुभ जांचें':'Day-wise auspicious Moon/Star strength and personalized birth calculation'}
            </p>
          </div>
        </div>

        {/* Tab Toggle */}
        <div className="flex gap-1 bg-amber-200/60 p-1 rounded-xl">
          <button
            onClick={() => setActiveTab('daily')}
            className={`px-3 py-1 text-xs font-bold rounded-lg transition cursor-pointer ${
              activeTab === 'daily'
                ? 'bg-amber-600 text-white shadow-sm'
                : 'text-amber-950 hover:bg-amber-200'
            }`}>
            📅 {lang==='hi'?'आज की उत्तम राशियाँ':'Daily Auspicious Lists'}
          </button>
          <button
            onClick={() => setActiveTab('personal')}
            className={`px-3 py-1 text-xs font-bold rounded-lg transition cursor-pointer ${
              activeTab === 'personal'
                ? 'bg-purple-700 text-white shadow-sm'
                : 'text-amber-950 hover:bg-amber-200'
            }`}>
            🎯 {lang==='hi'?'व्यक्तिगत कैलकुलेटर':'Personal Calculator'}
          </button>
        </div>
      </div>

      {activeTab === 'daily' ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs md:text-sm fade-in">
          <div className="bg-white p-3.5 rounded-xl border border-amber-200 space-y-2 shadow-2xs">
            <h5 className="font-bold text-amber-950 mb-1 flex items-center gap-1.5 text-sm">
              <span>🌙</span> {lang==='hi'?'उत्तम चन्द्रबलम वाली राशियां (शुभ कार्य हेतु)':'Auspicious Chandrabalam Rashis'}
            </h5>
            <div className="p-2.5 rounded-lg bg-green-50 border border-green-200 text-xs">
              <span className="font-bold text-green-950 block mb-1">
                {lang==='hi'?'• सूर्योदय से चन्द्र संचरण तक:':'• Sunrise until Moon Transit:'}
              </span>
              <span className="text-green-900 font-semibold">{cbTb?.part1_chandrabalam?.shubh_rashis?.join(', ') || '—'}</span>
              <div className="text-[11px] text-red-800 font-medium mt-1">
                ⚠️ {cbTb?.part1_chandrabalam?.ashtama_warning_hi}
              </div>
            </div>
            {cbTb?.part2_chandrabalam && (
              <div className="p-2.5 rounded-lg bg-green-50 border border-green-200 text-xs">
                <span className="font-bold text-green-950 block mb-1">
                  {lang==='hi'?'• चन्द्र संचरण के उपरान्त:':'• After Moon Transit:'}
                </span>
                <span className="text-green-900 font-semibold">{cbTb?.part2_chandrabalam?.shubh_rashis?.join(', ') || '—'}</span>
                <div className="text-[11px] text-red-800 font-medium mt-1">
                  ⚠️ {cbTb?.part2_chandrabalam?.ashtama_warning_hi}
                </div>
              </div>
            )}
          </div>

          <div className="bg-white p-3.5 rounded-xl border border-amber-200 space-y-2 shadow-2xs">
            <h5 className="font-bold text-amber-950 mb-1 flex items-center gap-1.5 text-sm">
              <span>✨</span> {lang==='hi'?'उत्तम ताराबलम वाले नक्षत्र':'Auspicious Tarabalam Nakshatras'}
            </h5>
            <div className="p-2.5 rounded-lg bg-amber-50/80 border border-amber-200 text-xs">
              <span className="font-bold text-amber-950 block mb-1">
                {lang==='hi'?'• वर्तमान नक्षत्र काल में:':'• During Current Nakshatra:'}
              </span>
              <p className="text-gray-800 leading-relaxed font-medium">
                {cbTb?.part1_tarabalam?.shubh_nakshatras?.join(', ') || '—'}
              </p>
            </div>
            {cbTb?.part2_tarabalam && (
              <div className="p-2.5 rounded-lg bg-amber-50/80 border border-amber-200 text-xs">
                <span className="font-bold text-amber-950 block mb-1">
                  {lang==='hi'?'• परवर्ती नक्षत्र काल में:':'• During Next Nakshatra:'}
                </span>
                <p className="text-gray-800 leading-relaxed font-medium">
                  {cbTb?.part2_tarabalam?.shubh_nakshatras?.join(', ') || '—'}
                </p>
              </div>
            )}
          </div>
        </div>
      ) : (
        <div className="space-y-3 fade-in text-xs">
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 items-end">
            <div>
              <label className="font-bold text-gray-700 block mb-1">
                ⭐ {lang==='hi'?'आपका जन्म नक्षत्र:':'Birth Nakshatra:'}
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
                🌙 {lang==='hi'?'आपकी जन्म राशि:':'Birth Moon Sign:'}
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
                className="w-full bg-gradient-to-r from-purple-700 to-indigo-700 hover:from-purple-800 hover:to-indigo-800 text-white font-bold py-2 rounded-lg text-xs shadow transition cursor-pointer">
                {loading ? '⏳ गणना हो रही है...' : '🔍 अनुकूलता जांचें (Check)'}
              </button>
            </div>
          </div>

          {result && (
            <div className="bg-white p-3.5 rounded-xl border border-purple-200 space-y-3 fade-in">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-gray-200 pb-2">
                <span className="font-bold text-sm text-gray-900">
                  🎯 समग्र फलादेश (Overall Verdict):
                </span>
                <span className={`text-xs px-3 py-1 rounded-full font-bold ${result.overall_badge}`}>
                  {result.overall_verdict}
                </span>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                <div className="p-3 bg-purple-50/50 rounded-lg border border-purple-100">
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

                <div className="p-3 bg-purple-50/50 rounded-lg border border-purple-100">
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
                  💡 {result.remedy}
                </div>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────
// DAILY 12-RASHI CHANDRA GOCHAR PHAL CARD
// ─────────────────────────────────────────────
function DailyRashiGocharCard({ gocharList, lang }) {
  const [selectedRashi, setSelectedRashi] = React.useState('all');
  if (!gocharList || gocharList.length === 0) return null;

  const filtered = selectedRashi === 'all' 
    ? gocharList 
    : gocharList.filter(g => g.rashi_hi === selectedRashi);

  return (
    <div className="card p-4 border-l-4 border-amber-500 bg-gradient-to-r from-amber-50/40 via-orange-50/20 to-yellow-50/40 shadow-sm">
      <SectionHeader icon="🪐"
        title={lang==='hi'?'दैनिक चन्द्र राशि गोचर फल (12 Rashis Moon Transit Insights)':'Daily Moon Transit Horoscope (12 Signs)'}
        sub={lang==='hi'?'आज के चन्द्र संचरण के आधार पर सभी 12 राशियों का शास्त्रीय दैनिक प्रभाव, शुभ रंग, अंक व उपाय':'Classical Vedic Daily Transit Results, Auspicious Colors, Numbers & Remedies'}
      />

      {/* Rashi Filter Buttons Row */}
      <div className="flex flex-wrap items-center gap-1.5 mb-3.5 pb-2.5 border-b border-amber-200">
        <span className="text-xs font-bold text-amber-900 mr-1 flex items-center gap-1">
          <span>🎯</span> {lang==='hi'?'मेरी राशि:':'Select Sign:'}
        </span>
        <button
          onClick={() => setSelectedRashi('all')}
          className={`px-2.5 py-1 text-xs font-bold rounded-lg transition cursor-pointer ${
            selectedRashi === 'all'
              ? 'bg-amber-700 text-white shadow-xs'
              : 'bg-white border border-amber-200 text-amber-900 hover:bg-amber-100'
          }`}>
          {lang==='hi'?'सभी 12 राशियां':'All 12 Signs'}
        </button>
        {gocharList.map((g, idx) => (
          <button
            key={idx}
            onClick={() => setSelectedRashi(g.rashi_hi)}
            className={`px-2 py-1 text-xs font-semibold rounded-lg transition cursor-pointer flex items-center gap-1 ${
              selectedRashi === g.rashi_hi
                ? 'bg-amber-700 text-white shadow-xs font-bold ring-2 ring-amber-400'
                : g.is_ashtama
                ? 'bg-red-50 text-red-900 border border-red-200 hover:bg-red-100'
                : 'bg-white border border-amber-200 text-gray-800 hover:bg-amber-50'
            }`}>
            <span>{g.icon}</span>
            <span>{lang==='hi'?g.rashi_hi:g.rashi_en}</span>
          </button>
        ))}
      </div>

      {/* Grid of Rashi Predictions */}
      <div className={`grid gap-3 ${selectedRashi === 'all' ? 'grid-cols-1 md:grid-cols-2 lg:grid-cols-3' : 'grid-cols-1 max-w-xl mx-auto'}`}>
        {filtered.map((item, idx) => (
          <div key={idx} className={`p-3.5 rounded-xl border flex flex-col justify-between transition shadow-2xs ${
            item.is_ashtama 
              ? 'bg-red-50/70 border-red-300 ring-1 ring-red-300' 
              : item.status.includes('अति') || item.status.includes('सर्वोत्तम')
              ? 'bg-green-50/60 border-green-300'
              : 'bg-white border-amber-200/90'
          }`}>
            <div>
              {/* Header: Icon, Rashi, Swami & Status Badge */}
              <div className="flex justify-between items-start gap-2 mb-2 pb-1.5 border-b border-gray-100">
                <div className="flex items-center gap-2">
                  <span className="text-2xl filter drop-shadow-xs">{item.icon}</span>
                  <div>
                    <h4 className="font-extrabold text-sm text-gray-900 leading-tight">
                      {lang==='hi'?item.rashi_hi:item.rashi_en}
                    </h4>
                    <span className="text-[10px] text-gray-500 font-medium">
                      स्वामी: {item.lord} • {item.house_desc_hi}
                    </span>
                  </div>
                </div>
                <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold border ${item.status_class}`}>
                  {item.status}
                </span>
              </div>

              {/* Prediction Text */}
              <p className="text-xs text-gray-800 font-medium leading-relaxed mb-2.5">
                {lang==='hi'?item.phal_hi:item.phal_en}
              </p>
            </div>

            {/* Footer: Color, Number, Remedy */}
            <div className="pt-2 border-t border-gray-100/80 space-y-1 text-[11px]">
              <div className="flex justify-between items-center text-gray-600">
                <span>🎨 <strong>शुभ रंग:</strong> {item.lucky_color}</span>
                <span>🔢 <strong>शुभ अंक:</strong> {item.lucky_no}</span>
              </div>
              <div className="text-amber-950 bg-amber-50/80 p-1.5 rounded-md border border-amber-200/70 leading-snug">
                <strong>उपाय:</strong> {item.remedy}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// QUICK FESTIVAL & MUHURAT SEARCH BAR
// ─────────────────────────────────────────────
function QuickFestivalSearchBar({ lang, onSelectFestivalDate }) {
  const [query, setQuery] = React.useState('');
  const [results, setResults] = React.useState([]);
  const [showDropdown, setShowDropdown] = React.useState(false);

  const QUICK_FESTS = [
    { label: '🪔 दीपावली', q: 'दीपावली' },
    { label: '🌙 करवा चौथ', q: 'करवा चौथ' },
    { label: '🔱 महाशिवरात्रि', q: 'महाशिवरात्रि' },
    { label: '🎨 होली', q: 'होली' },
    { label: '🌿 निर्जला एकादशी', q: 'निर्जला' },
    { label: '🌸 नवरात्रि', q: 'नवरात्रि' },
    { label: '🏹 राम नवमी', q: 'राम नवमी' },
    { label: '🪁 मकर संक्रांति', q: 'मकर संक्रांति' },
    { label: '🐘 गणेश चतुर्थी', q: 'गणेश चतुर्थी' },
    { label: '🪢 रक्षाबंधन', q: 'रक्षाबंधन' }
  ];

  const handleSearch = async (val) => {
    setQuery(val);
    if (!val || val.trim().length === 0) {
      setResults([]);
      setShowDropdown(false);
      return;
    }
    try {
      const res = await fetch(`/api/search-festivals?q=${encodeURIComponent(val)}&year=2026`);
      const json = await res.json();
      if (json.success) {
        setResults(json.festivals || []);
        setShowDropdown(true);
      }
    } catch (e) {
      console.error(e);
    }
  };

  const handleSelect = (fest) => {
    if (fest && fest.date) {
      onSelectFestivalDate(fest.date);
      setQuery('');
      setShowDropdown(false);
    }
  };

  const handleQuickClick = async (qText) => {
    try {
      const res = await fetch(`/api/search-festivals?q=${encodeURIComponent(qText)}&year=2026`);
      const json = await res.json();
      if (json.success && json.festivals && json.festivals.length > 0) {
        onSelectFestivalDate(json.festivals[0].date);
      }
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="relative z-30 my-2">
      <div className="bg-gradient-to-r from-amber-100/95 via-orange-50 to-yellow-100/95 p-2.5 rounded-xl border border-amber-300 shadow-xs flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex items-center gap-2 flex-1 min-w-[280px]">
          <span className="text-xl">🔍</span>
          <input
            type="text"
            value={query}
            onChange={e => handleSearch(e.target.value)}
            onFocus={() => { if (results.length > 0) setShowDropdown(true); }}
            placeholder={lang==='hi'?'त्यौहार या व्रत खोजें (जैसे: दीपावली, करवा चौथ, महाशिवरात्रि, एकादशी...)' : 'Search festival or vrat (e.g. Diwali, Karwa Chauth, Shivratri)...'}
            className="form-input flex-1 text-xs md:text-sm bg-white border border-amber-300 focus:border-amber-600 focus:ring-1 focus:ring-amber-500 rounded-lg p-2"
          />
        </div>

        {/* Quick shortcut pills */}
        <div className="flex items-center gap-1.5 flex-wrap">
          <span className="text-[11px] font-bold text-amber-900 hidden sm:inline">त्वरित पर्व:</span>
          {QUICK_FESTS.map((f, idx) => (
            <button
              key={idx}
              onClick={() => handleQuickClick(f.q)}
              className="text-[11px] bg-white/90 hover:bg-amber-600 hover:text-white text-amber-950 font-bold px-2 py-0.5 rounded-full border border-amber-300/80 transition cursor-pointer shadow-2xs">
              {f.label}
            </button>
          ))}
        </div>
      </div>

      {/* Floating Auto-complete Results Box */}
      {showDropdown && results.length > 0 && (
        <div className="absolute left-0 right-0 top-full mt-1 bg-white rounded-xl shadow-xl border-2 border-amber-400 p-2 max-h-72 overflow-y-auto space-y-1">
          <div className="text-[11px] text-gray-500 font-bold px-2 py-1 flex justify-between items-center border-b border-gray-100">
            <span>{results.length} पर्व/व्रत मिले (क्लिक करके पञ्चाङ्ग देखें):</span>
            <button onClick={() => setShowDropdown(false)} className="text-red-600 hover:underline">✕ बन्द करें</button>
          </div>
          {results.map((fest, fIdx) => (
            <div
              key={fIdx}
              onClick={() => handleSelect(fest)}
              className="p-2 rounded-lg hover:bg-amber-50 border border-transparent hover:border-amber-200 transition cursor-pointer flex items-center justify-between gap-3 text-xs">
              <div className="flex items-center gap-2">
                <span className="text-xl">{fest.icon}</span>
                <div>
                  <div className="font-bold text-amber-950 text-sm">{fest.name_hi}</div>
                  <div className="text-[11px] text-gray-600">{fest.desc_hi}</div>
                </div>
              </div>
              <div className="shrink-0 text-right">
                <span className="bg-amber-100 text-amber-900 font-bold font-mono px-2 py-1 rounded-md border border-amber-300 text-xs">
                  📅 {fest.date}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
'''

# Insert components_code before DailyView
idx_daily = content.find("function DailyView({ data, lang, city, onNavigateToTravel }) {")
if idx_daily != -1:
    content = content[:idx_daily] + components_code + "\n\n" + content[idx_daily:]

# Write back
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added new components successfully!")
