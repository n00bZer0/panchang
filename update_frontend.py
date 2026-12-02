import re

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update DailyView festival card to show vyapti badge and logic explanation
old_fest_banner = """            {specialDays.map((fest, idx) => (
              <div key={idx} className="bg-white border border-yellow-300 shadow-sm rounded-lg px-3 py-1.5 flex items-center gap-2">
                <span className="text-xl">{fest.icon || '🌸'}</span>
                <div>
                  <div className="font-bold text-sm text-red-800">
                    {lang === 'hi' ? fest.hi : fest.en}
                  </div>
                  {fest.category && (
                    <span className="text-[10px] bg-red-100 text-red-700 px-1.5 py-0.2 rounded font-semibold">
                      {fest.category}
                    </span>
                  )}
                </div>
              </div>
            ))}"""

new_fest_banner = """            {specialDays.map((fest, idx) => (
              <div key={idx} className="bg-white border border-yellow-300 shadow-sm rounded-xl p-2.5 flex flex-col gap-1.5 max-w-md">
                <div className="flex items-center gap-2">
                  <span className="text-xl">{fest.icon || '🌸'}</span>
                  <div className="flex-1">
                    <div className="font-bold text-sm text-red-900 leading-tight">
                      {lang === 'hi' ? fest.hi : fest.en}
                    </div>
                    {fest.category && (
                      <span className="text-[10px] bg-red-100 text-red-800 px-1.5 py-0.5 rounded font-semibold inline-block mt-0.5">
                        {fest.category}
                      </span>
                    )}
                  </div>
                  {fest.vyapti && (
                    <span className="text-[10px] bg-orange-100 text-orange-900 border border-orange-300 px-2 py-0.5 rounded-full font-bold self-start">
                      {fest.vyapti === 'udaya' ? '🌅 उदया' :
                       fest.vyapti === 'pradosha' ? '🌆 प्रदोष' :
                       fest.vyapti === 'nishitha' ? '🌙 निशीथ' :
                       fest.vyapti === 'madhyahna' ? '🌞 मध्याह्न' :
                       fest.vyapti === 'aparahna' ? '🌤️ अपराह्न' :
                       fest.vyapti === 'purvahna' ? '☀️ पूर्वाह्न' :
                       fest.vyapti === 'arunodaya' ? '🌄 अरुणोदय' :
                       fest.vyapti === 'chandrodaya' ? '🌝 चन्द्रोदय' :
                       fest.vyapti === 'sankranti' ? '⚡ संक्रांति' : fest.vyapti}
                    </span>
                  )}
                </div>
                {fest.logic && (
                  <div className="text-[11px] text-gray-700 bg-yellow-50/80 p-1.5 rounded-lg border border-yellow-200/80 leading-snug">
                    <span className="font-semibold text-orange-950">📜 {lang==='hi'?'शास्त्रोक्त नियम: ':'Rule: '}</span>
                    {fest.logic}
                  </div>
                )}
              </div>
            ))}"""

if old_fest_banner in content:
    content = content.replace(old_fest_banner, new_fest_banner, 1)
    print("Successfully replaced festival banner in DailyView!")
else:
    print("Warning: old_fest_banner not found verbatim, checking normalized...")

# 2. Replace VratsView with the comprehensive Master Rules Directory
vrats_pattern = re.compile(r'// ───+\s*// VRATS & FESTIVALS FULL CALENDAR VIEW\s*// ───+\s*function VratsView\(\{ data, lang, year, onSelectDay \}\) \{[\s\S]*?\n\}\n\n// ───+\s*// DISHA SHOOL', re.MULTILINE)

new_vrats_view = """// ─────────────────────────────────────────────
// VRATS & FESTIVALS FULL CALENDAR & 93 PURE RULES VIEW
// ─────────────────────────────────────────────
function VratsView({ data, lang, year, onSelectDay }) {
  const [activeCategory, setActiveCategory] = useState('ekadashi');
  const [searchTerm, setSearchTerm] = useState('');
  const [pureRules, setPureRules] = useState([]);
  const [pureLoading, setPureLoading] = useState(false);
  const [filterMonth, setFilterMonth] = useState('all');
  const [filterPaksha, setFilterPaksha] = useState('all');
  const [filterVyapti, setFilterVyapti] = useState('all');

  useEffect(() => {
    if (activeCategory === 'pure_rules' && pureRules.length === 0) {
      setPureLoading(true);
      fetch('/api/pure-rules-master')
        .then(r => r.json())
        .then(res => {
          if (res && res.rules) setPureRules(res.rules);
        })
        .catch(err => console.error(err))
        .finally(() => setPureLoading(false));
    }
  }, [activeCategory]);

  if (!data) return (
    <div className="card p-8 text-center text-gray-500 font-semibold">
      ⏳ {lang==='hi'?'व्रत एवं त्यौहार सूची लोड हो रही है...':'Loading Vrats & Festivals...'}
    </div>
  );

  const VYAPTI_MAP = {
    udaya: { labelHi: '🌅 उदया तिथि (Sunrise)', labelEn: 'Sunrise (Udaya)', color: 'bg-blue-100 text-blue-900 border-blue-300' },
    purvahna: { labelHi: '☀️ पूर्वाह्न व्यापिनी', labelEn: 'Morning (Purvahna)', color: 'bg-teal-100 text-teal-900 border-teal-300' },
    madhyahna: { labelHi: '🌞 मध्याह्न व्यापिनी', labelEn: 'Noon (Madhyahna)', color: 'bg-orange-100 text-orange-900 border-orange-300' },
    aparahna: { labelHi: '🌤️ अपराह्न व्यापिनी', labelEn: 'Afternoon (Aparahna)', color: 'bg-amber-100 text-amber-900 border-amber-300' },
    pradosha: { labelHi: '🌆 प्रदोष व्यापिनी', labelEn: 'Twilight (Pradosha)', color: 'bg-indigo-100 text-indigo-900 border-indigo-300' },
    sayamkaal: { labelHi: '🌇 सायंकाल व्यापिनी', labelEn: 'Evening (Sayam)', color: 'bg-indigo-100 text-indigo-900 border-indigo-300' },
    nishitha: { labelHi: '🌙 निशीथ व्यापिनी', labelEn: 'Midnight (Nishitha)', color: 'bg-purple-100 text-purple-900 border-purple-300' },
    arunodaya: { labelHi: '🌄 अरुणोदय व्यापिनी', labelEn: 'Pre-dawn (Arunodaya)', color: 'bg-sky-100 text-sky-900 border-sky-300' },
    chandrodaya: { labelHi: '🌝 चन्द्रोदय व्यापिनी', labelEn: 'Moonrise (Chandrodaya)', color: 'bg-pink-100 text-pink-900 border-pink-300' },
    sankranti: { labelHi: '⚡ संक्रांति काल', labelEn: 'Solar Transit (Sankranti)', color: 'bg-emerald-100 text-emerald-900 border-emerald-300' },
  };

  const TITHI_NAMES = {
    1: 'प्रतिपदा (1)', 2: 'द्वितीया (2)', 3: 'तृतीया (3)', 4: 'चतुर्थी (4)',
    5: 'पञ्चमी (5)', 6: 'षष्ठी (6)', 7: 'सप्तमी (7)', 8: 'अष्टमी (8)',
    9: 'नवमी (9)', 10: 'दशमी (10)', 11: 'एकादशी (11)', 12: 'द्वादशी (12)',
    13: 'त्रयोदशी (13)', 14: 'चतुर्दशी (14)', 15: 'पूर्णिमा (15)', 30: 'अमावस्या (30)'
  };

  const getFilteredList = () => {
    let list = [];
    if (activeCategory === 'ekadashi') list = data.ekadashis || [];
    else if (activeCategory === 'pradosh') list = data.pradoshs || [];
    else if (activeCategory === 'sankashti') list = data.sankashtis || [];
    else if (activeCategory === 'purnima_amavasya') {
      const p = (data.purnimas || []).map(x => ({ ...x, type: 'Purnima' }));
      const a = (data.amavasyas || []).map(x => ({ ...x, type: 'Amavasya' }));
      list = [...p, ...a].sort((a,b) => a.date.localeCompare(b.date));
    }
    else if (activeCategory === 'festivals') list = data.major_festivals || [];

    if (!searchTerm.trim()) return list;
    const term = searchTerm.toLowerCase();
    return list.filter(item =>
      (item.name_hi && item.name_hi.toLowerCase().includes(term)) ||
      (item.name_en && item.name_en.toLowerCase().includes(term)) ||
      (item.date && item.date.includes(term))
    );
  };

  const getFilteredPureRules = () => {
    let list = pureRules;
    if (filterMonth !== 'all') {
      list = list.filter(r => r.month === filterMonth);
    }
    if (filterPaksha !== 'all') {
      list = list.filter(r => r.paksha === filterPaksha);
    }
    if (filterVyapti !== 'all') {
      list = list.filter(r => r.vyapti === filterVyapti);
    }
    if (searchTerm.trim()) {
      const term = searchTerm.toLowerCase();
      list = list.filter(r =>
        (r.name_hi && r.name_hi.toLowerCase().includes(term)) ||
        (r.name_en && r.name_en.toLowerCase().includes(term)) ||
        (r.logic && r.logic.toLowerCase().includes(term)) ||
        (r.month && r.month.toLowerCase().includes(term))
      );
    }
    return list;
  };

  const list = getFilteredList();
  const pureList = getFilteredPureRules();

  return (
    <div className="fade-in space-y-4">
      {/* ── HEADER CARD ── */}
      <div className="card p-4">
        <div className="flex flex-wrap justify-between items-center gap-3 border-b border-yellow-200 pb-3 mb-3">
          <SectionHeader icon="🌿"
            title={activeCategory === 'pure_rules' 
              ? (lang==='hi'?'पंचांग टूल हेतु शुद्ध नियम मास्टर डायरेक्टरी (93 Pure Rules)':'Vedic Master Rules Table (93 Pure Rules)')
              : `${year} ${lang==='hi'?'सम्पूर्ण व्रत एवं त्यौहार तालिका':'Complete Vrats & Festivals Calendar'}`}
            sub={activeCategory === 'pure_rules'
              ? (lang==='hi'?'निर्णयसिन्धु एवं धर्मसिन्धु अनुसार 93 व्रत-त्यौहारों के प्रामाणिक व्याप्ति काल व विद्धा नियम':'Canonical Dharmashastra Rules with Exact Vyapti Windows & Viddha Conditions')
              : (lang==='hi'?'एकादशी, प्रदोष, संकष्टी, पूर्णिमा, अमावस्या एवं सभी प्रमुख पर्व':'Ekadashi, Pradosh, Sankashti, Purnima, Amavasya & Festivals')}/>
          <div className="flex items-center gap-2">
            <input type="text"
              placeholder={activeCategory === 'pure_rules' 
                ? (lang==='hi'?'नियम खोजें (उदा. करवा, शिवरात्रि, एकादशी, रोहिणी)...':'Search rules (e.g. Karwa, Shivaratri, Ekadashi)...')
                : (lang==='hi'?'व्रत खोजें (उदा. देवउठनी, करवा चौथ)...':'Search Vrat/Festival...')}
              value={searchTerm} onChange={e => setSearchTerm(e.target.value)}
              className="border border-gray-300 rounded-lg px-3 py-1.5 text-xs w-64 focus:ring-2 focus:ring-orange-400"/>
          </div>
        </div>

        {/* Category Pill Buttons */}
        <div className="flex flex-wrap gap-2 mb-4">
          {[
            { id: 'ekadashi', labelHi: `🌿 एकादशी व्रत (${data.ekadashis?.length || 24})`, labelEn: `🌿 Ekadashis (${data.ekadashis?.length || 24})` },
            { id: 'pradosh', labelHi: `🕉️ प्रदोष व्रत (${data.pradoshs?.length || 24})`, labelEn: `🕉️ Pradosh (${data.pradoshs?.length || 24})` },
            { id: 'sankashti', labelHi: `🐘 संकष्टी चतुर्थी (${data.sankashtis?.length || 12})`, labelEn: `🐘 Sankashti (${data.sankashtis?.length || 12})` },
            { id: 'purnima_amavasya', labelHi: `🌕 पूर्णिमा व 🌑 अमावस्या (${(data.purnimas?.length||0)+(data.amavasyas?.length||0)})`, labelEn: `🌕 Purnima & Amavasya` },
            { id: 'festivals', labelHi: `🪔 प्रमुख त्यौहार (${data.major_festivals?.length || 0})`, labelEn: `🪔 Major Festivals` },
            { id: 'pure_rules', labelHi: `📜 शुद्ध नियम मास्टर डायरेक्टरी (93 Rules)`, labelEn: `📜 93 Pure Rules Directory` },
          ].map(c => (
            <button key={c.id} onClick={() => setActiveCategory(c.id)}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold transition ${activeCategory === c.id ? 'bg-orange-500 text-white shadow-md' : 'bg-yellow-50 text-yellow-900 border border-yellow-200 hover:bg-yellow-100'}`}>
              {lang==='hi' ? c.labelHi : c.labelEn}
            </button>
          ))}
        </div>

        {/* ── 93 PURE RULES DIRECTORY TABLE ── */}
        {activeCategory === 'pure_rules' ? (
          <div className="space-y-4">
            {/* Filters Row */}
            <div className="flex flex-wrap items-center gap-3 bg-orange-50/70 p-3 rounded-xl border border-orange-200 text-xs">
              <div className="flex items-center gap-1.5">
                <span className="font-bold text-orange-950">मास (Month):</span>
                <select value={filterMonth} onChange={e => setFilterMonth(e.target.value)}
                  className="bg-white border border-orange-300 rounded-lg px-2 py-1 text-xs">
                  <option value="all">सभी मास (All Months)</option>
                  {['चैत्र', 'वैशाख', 'ज्येष्ठ', 'आषाढ़', 'श्रावण', 'भाद्रपद', 'आश्विन', 'कार्तिक', 'मार्गशीर्ष', 'पौष', 'माघ', 'फाल्गुन', 'प्रत्येक मास', 'अधिक मास', 'सौर'].map(m => (
                    <option key={m} value={m}>{m}</option>
                  ))}
                </select>
              </div>

              <div className="flex items-center gap-1.5">
                <span className="font-bold text-orange-950">पक्ष (Paksha):</span>
                <select value={filterPaksha} onChange={e => setFilterPaksha(e.target.value)}
                  className="bg-white border border-orange-300 rounded-lg px-2 py-1 text-xs">
                  <option value="all">सभी पक्ष (All Paksha)</option>
                  <option value="shukla">शुक्ल पक्ष (Shukla)</option>
                  <option value="krishna">कृष्ण पक्ष (Krishna)</option>
                  <option value="both">दोनों पक्ष (Both)</option>
                  <option value="solar">सौर (Solar)</option>
                </select>
              </div>

              <div className="flex items-center gap-1.5">
                <span className="font-bold text-orange-950">व्याप्ति काल (Vyapti):</span>
                <select value={filterVyapti} onChange={e => setFilterVyapti(e.target.value)}
                  className="bg-white border border-orange-300 rounded-lg px-2 py-1 text-xs">
                  <option value="all">सभी काल (All Windows)</option>
                  <option value="udaya">🌅 उदया तिथि (Sunrise)</option>
                  <option value="purvahna">☀️ पूर्वाह्न व्यापिनी (Morning)</option>
                  <option value="madhyahna">🌞 मध्याह्न व्यापिनी (Noon)</option>
                  <option value="aparahna">🌤️ अपराह्न व्यापिनी (Afternoon)</option>
                  <option value="pradosha">🌆 प्रदोष व्यापिनी (Twilight)</option>
                  <option value="nishitha">🌙 निशीथ व्यापिनी (Midnight)</option>
                  <option value="arunodaya">🌄 अरुणोदय व्यापिनी (Pre-dawn)</option>
                  <option value="chandrodaya">🌝 चन्द्रोदय व्यापिनी (Moonrise)</option>
                  <option value="sankranti">⚡ संक्रांति काल (Transit)</option>
                </select>
              </div>

              <div className="ml-auto text-xs font-semibold text-gray-600">
                {lang==='hi'?`कुल नियम: ${pureList.length} / 93`:`Showing: ${pureList.length} of 93`}
              </div>
            </div>

            {pureLoading ? (
              <div className="p-8 text-center text-gray-500 font-semibold">
                ⏳ {lang==='hi'?'मास्टर नियम लोड हो रहे हैं...':'Loading Master Rules...'}
              </div>
            ) : (
              <div className="overflow-x-auto text-xs">
                <table className="min-w-full divide-y divide-gray-200 border rounded-lg overflow-hidden">
                  <thead className="bg-gradient-to-r from-orange-600 to-red-600 text-white">
                    <tr>
                      <th className="p-2.5 text-center w-12">क्र.सं.</th>
                      <th className="p-2.5 text-left">व्रत / त्यौहार (Festival & Vrat)</th>
                      <th className="p-2.5 text-left">मास (पूर्णिमांत)</th>
                      <th className="p-2.5 text-left">पक्ष व तिथि</th>
                      <th className="p-2.5 text-left">व्याप्ति काल (Trigger Window)</th>
                      <th className="p-2.5 text-left">पंचांग लॉजिक एवं नियम (Viddha & Dharmashastra Condition)</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-100 font-medium">
                    {pureList.map((rule, idx) => {
                      const vy = VYAPTI_MAP[rule.vyapti] || { labelHi: rule.vyapti, color: 'bg-gray-100 text-gray-800' };
                      return (
                        <tr key={rule.id} className={idx % 2 === 0 ? 'bg-white hover:bg-yellow-50' : 'bg-orange-50/20 hover:bg-yellow-50'}>
                          <td className="p-2.5 text-center font-mono font-bold text-gray-600">
                            {rule.id}
                          </td>
                          <td className="p-2.5">
                            <div className="flex items-center gap-2">
                              <span className="text-xl">{rule.icon || '🌸'}</span>
                              <div>
                                <div className="font-bold text-sm text-red-950">{rule.name_hi}</div>
                                <div className="text-[11px] text-gray-500">{rule.name_en}</div>
                                {rule.category && (
                                  <span className="text-[9px] bg-red-100 text-red-700 px-1.5 py-0.2 rounded font-semibold inline-block mt-0.5">
                                    {rule.category}
                                  </span>
                                )}
                              </div>
                            </div>
                          </td>
                          <td className="p-2.5 font-bold text-gray-800">
                            {rule.month}
                          </td>
                          <td className="p-2.5">
                            <div className="font-semibold text-gray-800">
                              {rule.paksha === 'solar' ? (
                                <span className="text-amber-800 font-bold">सौर स्थिति</span>
                              ) : rule.paksha === 'shukla' ? (
                                <span className="text-orange-700">शुक्ल पक्ष</span>
                              ) : rule.paksha === 'krishna' ? (
                                <span className="text-blue-800">कृष्ण पक्ष</span>
                              ) : (
                                <span className="text-purple-800">उभय पक्ष</span>
                              )}
                            </div>
                            <div className="text-[11px] text-gray-600 font-mono">
                              {rule.tithi_num ? (TITHI_NAMES[rule.tithi_num] || `तिथि ${rule.tithi_num}`) : 'संक्रांति/विशेष'}
                            </div>
                          </td>
                          <td className="p-2.5">
                            <span className={`text-[11px] font-bold px-2 py-1 rounded-md border inline-block ${vy.color}`}>
                              {lang==='hi' ? vy.labelHi : vy.labelEn}
                            </span>
                          </td>
                          <td className="p-2.5 text-gray-800 leading-snug max-w-md">
                            {rule.logic}
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}

            {/* Reference Box on Dinamana / Ratrimana */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4 pt-4 border-t border-yellow-200">
              <div className="bg-amber-50/80 p-3.5 rounded-xl border border-amber-200 text-xs">
                <div className="font-bold text-sm text-amber-950 mb-2 flex items-center gap-1.5">
                  <span>🌞</span>
                  <span>दिनमान के 5 भाग (5 Daytime Divisions)</span>
                </div>
                <div className="space-y-1.5 text-gray-700 leading-snug">
                  <div><strong>1. प्रातःकाल (Pratah):</strong> सूर्योदय से 1/5 दिनमान (सूर्य नमस्कार, नित्यकर्म)</div>
                  <div><strong>2. सङ्गव / पूर्वाह्न (Purvahna):</strong> 1/5 से 2/5 दिनमान (अक्षय तृतीया, नान्दी श्राद्ध)</div>
                  <div><strong>3. मध्याह्न काल (Madhyahna):</strong> 2/5 से 3/5 दिनमान (रामनवमी, गणेश चतुर्थी)</div>
                  <div><strong>4. अपराह्न काल (Aparahna):</strong> 3/5 से 4/5 दिनमान (पितृ कार्य, वट सावित्री, गणगौर)</div>
                  <div><strong>5. सायंकाल (Sayankal):</strong> 4/5 दिनमान से सूर्यास्त तक (संध्या वंदन)</div>
                </div>
              </div>

              <div className="bg-indigo-50/80 p-3.5 rounded-xl border border-indigo-200 text-xs">
                <div className="font-bold text-sm text-indigo-950 mb-2 flex items-center gap-1.5">
                  <span>🌙</span>
                  <span>रात्रिमान एवं विशेष काल (Night & Special Divisions)</span>
                </div>
                <div className="space-y-1.5 text-gray-700 leading-snug">
                  <div><strong>• प्रदोष काल (Pradosha):</strong> सूर्यास्त से उपरांत 1/5 रात्रिमान (~2 घंटे 24 मिनट, प्रदोष व्रत, धनतेरस, लक्ष्मी पूजन)</div>
                  <div><strong>• निशीथ काल (Nishitha):</strong> रात्रि का 8वाँ मुहूर्त (~23:45 से 00:35, जन्माष्टमी, महाशिवरात्रि, कालभैरव)</div>
                  <div><strong>• अरुणोदय काल (Arunodaya):</strong> सूर्योदय से 4 घटी (1 घंटा 36 मिनट) पूर्व (एकादशी दशमी-वेध परिहार, छठ उषा अर्घ्य)</div>
                  <div><strong>• चन्द्रोदय व्यापिनी (Chandrodaya):</strong> चंद्रोदय समय पर तिथि होना अनिवार्य (करवा चौथ, संकष्टी चतुर्थी)</div>
                </div>
              </div>
            </div>
          </div>
        ) : (
          /* Standard Vrat Tables (Ekadashi, Pradosh, Sankashti, etc.) */
          <div className="overflow-x-auto text-xs">
            <table className="min-w-full divide-y divide-gray-200 border rounded-lg overflow-hidden">
              <thead className="bg-gradient-to-r from-orange-500 to-red-600 text-white">
                <tr>
                  <th className="p-2.5 text-left">दिनांक (Date)</th>
                  <th className="p-2.5 text-left">वार (Day)</th>
                  <th className="p-2.5 text-left">व्रत / पर्व का नाम (Vrat / Festival Name)</th>
                  {activeCategory === 'ekadashi' && <th className="p-2.5 text-left">मास व पक्ष</th>}
                  {activeCategory === 'ekadashi' && <th className="p-2.5 text-left">पारण दिनांक व समय (Parana Time)</th>}
                  {activeCategory === 'pradosh' && <th className="p-2.5 text-left">पूजा मुहूर्त (Pradosha Kaal)</th>}
                  {activeCategory === 'sankashti' && <th className="p-2.5 text-left">चन्द्र दर्शन व अर्घ्य समय (Moonrise)</th>}
                  {activeCategory === 'purnima_amavasya' && <th className="p-2.5 text-left">प्रकार / चन्द्रोदय</th>}
                  <th className="p-2.5 text-center">कार्रवाई</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100 font-medium">
                {list.map((row, i) => (
                  <tr key={i} className={i % 2 === 0 ? 'bg-white hover:bg-yellow-50' : 'bg-gray-50 hover:bg-yellow-50'}>
                    <td className="p-2.5 font-mono font-bold text-gray-800">{row.date}</td>
                    <td className="p-2.5 text-gray-700">{lang==='hi'?row.day_hi:row.day_en}</td>
                    <td className="p-2.5">
                      <div className="flex items-center gap-2">
                        <span className="text-base">{row.icon || (activeCategory==='ekadashi'?'🌿':activeCategory==='pradosh'?'🕉️':activeCategory==='sankashti'?'🐘':'🌕')}</span>
                        <div>
                          <div className="font-bold text-sm text-red-900">{row.name_hi}</div>
                          <div className="text-[11px] text-gray-500">{row.name_en}</div>
                        </div>
                      </div>
                    </td>
                    {activeCategory === 'ekadashi' && (
                      <td className="p-2.5 text-gray-700">
                        {row.month} • {row.paksha} पक्ष
                      </td>
                    )}
                    {activeCategory === 'ekadashi' && (
                      <td className="p-2.5">
                        <div className="bg-yellow-100 text-yellow-900 px-2 py-1 rounded text-[11px] font-bold border border-yellow-300 inline-block">
                          📅 {row.parana_date} &bull; ⏱️ {row.parana_window}
                        </div>
                      </td>
                    )}
                    {activeCategory === 'pradosh' && (
                      <td className="p-2.5">
                        <span className="bg-indigo-50 text-indigo-900 px-2 py-1 rounded text-[11px] font-bold border border-indigo-200">
                          ⏱️ {row.puja_window}
                        </span>
                      </td>
                    )}
                    {activeCategory === 'sankashti' && (
                      <td className="p-2.5">
                        <span className="bg-purple-100 text-purple-900 px-2 py-1 rounded text-[11px] font-bold border border-purple-200">
                          🌝 {row.arghya_timing}
                        </span>
                      </td>
                    )}
                    {activeCategory === 'purnima_amavasya' && (
                      <td className="p-2.5 text-gray-700 font-semibold">
                        {row.moonrise ? `🌝 चन्द्रोदय: ${row.moonrise}` : '🌑 अमावस्या (अर्घ्य व दान)'}
                      </td>
                    )}
                    <td className="p-2.5 text-center">
                      <button onClick={() => onSelectDay(row.date)}
                        className="bg-orange-100 hover:bg-orange-500 hover:text-white text-orange-800 text-[11px] font-bold px-2.5 py-1 rounded-lg border border-orange-300 transition shadow-sm">
                        📅 {lang==='hi'?'पञ्चाङ्ग देखें':'View Panchang'}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// DISHA SHOOL"""

# Perform replacement
if vrats_pattern.search(content):
    content = vrats_pattern.sub(new_vrats_view, content)
    print("Successfully replaced VratsView with 93 Pure Rules view!")
else:
    print("Error: Could not match vrats_pattern!")

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated templates/index.html written successfully.")
