# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# ── 1. DailyRashiGocharCard: Add Rashi Akshar (नामाक्षर) ──
akshar_target = '''              {/* Header: Icon, Rashi, Swami & Status Badge */}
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
              </div>'''

akshar_replacement = '''              {/* Header: Icon, Rashi, Swami & Status Badge */}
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

              {/* Rashi Akshar / Name Syllables (नामाक्षर) */}
              {item.akshar && (
                <div className="text-[11px] bg-amber-50 text-amber-950 p-1.5 rounded-lg border border-amber-200/90 mb-2 font-medium flex items-center gap-1.5 flex-wrap">
                  <span className="font-bold text-red-900 shrink-0">🔤 {lang==='hi'?'नामाक्षर:':'Name Initials:'}</span>
                  <span className="font-bold text-gray-900 tracking-wide">{item.akshar}</span>
                </div>
              )}'''

if akshar_target in content:
    content = content.replace(akshar_target, akshar_replacement, 1)
    print("1. Added Rashi Akshar to DailyRashiGocharCard")
else:
    print("1. akshar_target not found")

# ── 2. DailyView: Add Google Calendar Sync Button to Today's Vrat/Fast banner ──
vrat_btn_target = '''            {d.vrat_info?.category && (
              <span className="text-xs font-bold px-3 py-1 rounded-full bg-green-200 text-green-900 border border-green-300">
                {d.vrat_info?.category}
              </span>
            )}'''

vrat_btn_replacement = '''            <div className="flex items-center gap-1.5 flex-wrap">
              {d.vrat_info?.category && (
                <span className="text-xs font-bold px-3 py-1 rounded-full bg-green-200 text-green-900 border border-green-300">
                  {d.vrat_info?.category}
                </span>
              )}
              {/* Google Calendar 1-Click Sync */}
              <a
                href={`https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(lang==='hi'?(d.vrat_info?.fast_name_hi||'सनातन व्रत'):(d.vrat_info?.fast_name_en||'Vedic Fast'))}&dates=${d.date.replace(/-/g, '')}/${d.date.replace(/-/g, '')}&details=${encodeURIComponent(d.vrat_info?.rules_hi||'सनातन पञ्चाङ्ग व्रत')}&location=${encodeURIComponent(city)}`}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-blue-600 hover:bg-blue-700 text-white text-[11px] font-bold px-2.5 py-1 rounded-lg border border-blue-400 flex items-center gap-1 transition no-underline shadow-xs cursor-pointer">
                <span>📅</span>
                <span>{lang==='hi'?'गूगल कैलेण्डर में जोड़ें':'Add to Google Calendar'}</span>
              </a>
            </div>'''

if vrat_btn_target in content:
    content = content.replace(vrat_btn_target, vrat_btn_replacement, 1)
    print("2. Added Google Calendar button to Today's Vrat Banner in DailyView")
else:
    print("2. vrat_btn_target not found")

# ── 3. VratsView: Add Google / Apple Calendar (.ICS) Sync button ──
vrats_header_target = '''          action={
            <div style={{position: 'relative', display: 'flex', alignItems: 'center'}}>
              <span style={{position: 'absolute', left: 10, fontSize: '0.85rem', pointerEvents: 'none', opacity: 0.6}}>🔍</span>
              <input type="text"
                placeholder={activeCategory === 'pure_rules' 
                  ? (lang==='hi'?'नियम खोजें (उदा: करवा, शिवरात्रि, एकादशी)...':'Search canonical rule...')
                  : (lang==='hi'?'व्रत या त्यौहार खोजें...':'Search fast/festival...')}
                value={searchTerm}
                onChange={e => setSearchTerm(e.target.value)}
                className="form-input" style={{paddingLeft: 30, fontSize: '0.8rem', width: 220}}/>
            </div>
          }'''

vrats_header_replacement = '''          action={
            <div style={{display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap'}}>
              {/* .ICS Calendar Download Button */}
              <a href={`/api/calendar.ics?year=${year}`} download={`sanatan-panchang-${year}.ics`}
                className="bg-indigo-700 hover:bg-indigo-800 text-white font-bold px-3 py-1.5 rounded-xl shadow-md border border-indigo-400 text-xs flex items-center gap-1.5 transition no-underline cursor-pointer">
                <span>📅</span>
                <span>{lang==='hi'?'गूगल कैलेण्डर (.ICS) सिंक':'Sync Google Calendar (.ICS)'}</span>
              </a>
              <div style={{position: 'relative', display: 'flex', alignItems: 'center'}}>
                <span style={{position: 'absolute', left: 10, fontSize: '0.85rem', pointerEvents: 'none', opacity: 0.6}}>🔍</span>
                <input type="text"
                  placeholder={activeCategory === 'pure_rules' 
                    ? (lang==='hi'?'नियम खोजें (उदा: करवा, शिवरात्रि, एकादशी)...':'Search canonical rule...')
                    : (lang==='hi'?'व्रत या त्यौहार खोजें...':'Search fast/festival...')}
                  value={searchTerm}
                  onChange={e => setSearchTerm(e.target.value)}
                  className="form-input" style={{paddingLeft: 30, fontSize: '0.8rem', width: 200}}/>
              </div>
            </div>
          }'''

if vrats_header_target in content:
    content = content.replace(vrats_header_target, vrats_header_replacement, 1)
    print("3. Added Google Calendar (.ICS) button to VratsView")
else:
    print("3. vrats_header_target not found")

# ── 4. App(): Add Live City Geocoding & Holy Pilgrimages Search Component ──
# Find Location selector in App()
app_city_target = '''          {/* City / Location */}
          <div>
            <div className="form-label" style={{justifyContent:'space-between'}}>
              <span>📍 {lang==='hi'?'स्थान':'Location'}</span>
              <button onClick={() => setIsCustomLoc(!isCustomLoc)}
                style={{fontSize:'0.68rem', color:'#E06010', fontWeight:600, background:'none', border:'none', cursor:'pointer'}}>
                {isCustomLoc ? (lang==='hi'?'सूची चुनें':'Use List') : (lang==='hi'?'GPS कस्टम':'Custom GPS')}
              </button>
            </div>
            {!isCustomLoc ? (
              <select className="form-select"
                value={cityIdx} onChange={e => setCityIdx(parseInt(e.target.value))}>
                {CITIES.map((c, i) => (
                  <option key={i} value={i}>{c.name}</option>
                ))}
              </select>
            ) : (
              <div style={{display:'flex', gap:6}}>
                <input type="number" step="0.0001" placeholder="Lat" value={customLat}
                  onChange={e => setCustomLat(parseFloat(e.target.value)||0)}
                  className="form-input" style={{width:'33%'}}/>
                <input type="number" step="0.0001" placeholder="Lon" value={customLon}
                  onChange={e => setCustomLon(parseFloat(e.target.value)||0)}
                  className="form-input" style={{width:'33%'}}/>
                <input type="text" placeholder="Timezone" value={customTz}
                  onChange={e => setCustomTz(e.target.value)}
                  className="form-input" style={{width:'34%'}}/>
              </div>
            )}
          </div>'''

app_city_replacement = '''          {/* City / Location (Live Search for Any Indian City, Village or Pilgrimage) */}
          <div className="relative">
            <div className="form-label" style={{justifyContent:'space-between'}}>
              <span>📍 {lang==='hi'?'स्थान (शहर/गाँव खोजें)':'Location (Search City/Village)'}</span>
              <button onClick={() => setIsCustomLoc(!isCustomLoc)}
                style={{fontSize:'0.68rem', color:'#E06010', fontWeight:600, background:'none', border:'none', cursor:'pointer'}}>
                {isCustomLoc ? (lang==='hi'?'सूची/सर्च':'Search City') : (lang==='hi'?'GPS अंक':'GPS Lat/Lon')}
              </button>
            </div>

            {!isCustomLoc ? (
              <div className="relative">
                <input
                  type="text"
                  value={citySearchQuery !== '' ? citySearchQuery : selectedCityLabel}
                  onChange={e => handleCitySearch(e.target.value)}
                  onFocus={() => { setCitySearchQuery(''); handleCitySearch(''); }}
                  placeholder={lang==='hi'?'कोई भी शहर, तीर्थ या गाँव खोजें (उदा: अयोध्या, वृन्दावन, काशी)...':'Search any city, pilgrimage or village...'}
                  className="form-input w-full font-bold text-xs md:text-sm bg-white"
                />

                {/* Autocomplete Dropdown */}
                {showCityDropdown && (
                  <div className="absolute left-0 right-0 top-full mt-1 bg-white rounded-xl shadow-2xl border-2 border-amber-400 p-2 max-h-72 overflow-y-auto space-y-1 z-50">
                    <div className="text-[11px] text-gray-500 font-bold px-2 py-1 flex justify-between items-center border-b border-gray-100">
                      <span>{lang==='hi'?'तीर्थ व शहर सूची (क्लिक करके चुनें):':'Select City / Town:'}</span>
                      <button onClick={() => setShowCityDropdown(false)} className="text-red-600 hover:underline">✕ बन्द करें</button>
                    </div>
                    {citySearchResults.map((item, idx) => (
                      <div
                        key={idx}
                        onClick={() => selectCustomCity(item)}
                        className="p-2 rounded-lg hover:bg-amber-50 border border-transparent hover:border-amber-200 transition cursor-pointer flex items-center justify-between text-xs">
                        <div className="font-bold text-amber-950 flex items-center gap-1.5">
                          <span>📍</span>
                          <span>{item.name}</span>
                        </div>
                        <span className="text-[10px] text-gray-500 font-mono">
                          {item.lat.toFixed(2)}°, {item.lon.toFixed(2)}°
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ) : (
              <div style={{display:'flex', gap:6}}>
                <input type="number" step="0.0001" placeholder="Lat" value={customLat}
                  onChange={e => setCustomLat(parseFloat(e.target.value)||0)}
                  className="form-input" style={{width:'33%'}}/>
                <input type="number" step="0.0001" placeholder="Lon" value={customLon}
                  onChange={e => setCustomLon(parseFloat(e.target.value)||0)}
                  className="form-input" style={{width:'33%'}}/>
                <input type="text" placeholder="Timezone" value={customTz}
                  onChange={e => setCustomTz(e.target.value)}
                  className="form-input" style={{width:'34%'}}/>
              </div>
            )}
          </div>'''

if app_city_target in content:
    content = content.replace(app_city_target, app_city_replacement, 1)
    print("4. Replaced static city selector with Live City Search input")
else:
    print("4. app_city_target not found")

# ── 5. App(): Add states and handlers for Live City Search ──
app_state_target = '''  const [customLat, setCustomLat] = useState(28.6139);
  const [customLon, setCustomLon] = useState(77.2090);
  const [customTz, setCustomTz] = useState('Asia/Kolkata');
  const [isCustomLoc, setIsCustomLoc] = useState(false);'''

app_state_replacement = '''  const [customLat, setCustomLat] = useState(28.6139);
  const [customLon, setCustomLon] = useState(77.2090);
  const [customTz, setCustomTz] = useState('Asia/Kolkata');
  const [isCustomLoc, setIsCustomLoc] = useState(false);
  const [citySearchQuery, setCitySearchQuery] = useState('');
  const [citySearchResults, setCitySearchResults] = useState([]);
  const [showCityDropdown, setShowCityDropdown] = useState(false);
  const [selectedCityLabel, setSelectedCityLabel] = useState('New Delhi');

  const handleCitySearch = async (val) => {
    setCitySearchQuery(val);
    try {
      const res = await fetch(`/api/geocode?q=${encodeURIComponent(val)}`);
      const json = await res.json();
      if (json.success && json.results) {
        setCitySearchResults(json.results);
        setShowCityDropdown(true);
      }
    } catch (e) {
      console.error(e);
    }
  };

  const selectCustomCity = (item) => {
    setSelectedCityLabel(item.name);
    setCustomLat(item.lat);
    setCustomLon(item.lon);
    setCustomTz(item.tz || 'Asia/Kolkata');
    setIsCustomLoc(true);
    setCitySearchQuery('');
    setShowCityDropdown(false);
  };'''

if app_state_target in content:
    content = content.replace(app_state_target, app_state_replacement, 1)
    print("5. Added Live City Search states and handlers in App()")
else:
    print("5. app_state_target not found")

# ── 6. App(): Update cityName calculation to use selectedCityLabel when isCustomLoc ──
city_name_target = '''  const cityName = isCustomLoc
    ? `${customLat.toFixed(2)}°, ${customLon.toFixed(2)}°`
    : CITIES[cityIdx].name;'''

city_name_replacement = '''  const cityName = isCustomLoc
    ? selectedCityLabel
    : CITIES[cityIdx].name;'''

if city_name_target in content:
    content = content.replace(city_name_target, city_name_replacement, 1)
    print("6. Updated cityName to use selectedCityLabel")
else:
    print("6. city_name_target not found")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("All new frontend features applied successfully to templates/index.html!")
