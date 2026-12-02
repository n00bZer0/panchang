# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update cityName to use selectedCityLabel
target_cityname = 'const cityName  = isCustomLoc ? "Custom Location" : CITIES[cityIdx].name;'
replace_cityname = 'const cityName  = isCustomLoc ? selectedCityLabel : CITIES[cityIdx].name;'

if target_cityname in content:
    content = content.replace(target_cityname, replace_cityname, 1)
    print("1. Updated cityName calculation")
else:
    print("1. target_cityname not found")

# 2. Add .ICS download button to VratsView
target_vrats_act = '''action={
            <div style={{position: 'relative', display: 'flex', alignItems: 'center'}}>
              <span style={{position: 'absolute', left: 10, fontSize: '0.85rem', pointerEvents: 'none', opacity: 0.6}}>🔍</span>
              <input type="text"
                placeholder={activeCategory === 'pure_rules' 
                  ? (lang==='hi'?'नियम खोजें (उदा. करवा, शिवरात्रि)...':'Search rules...')
                  : (lang==='hi'?'व्रत खोजें (उदा. देवउठनी, करवा चौथ)...':'Search Vrat/Festival...')}
                value={searchTerm} onChange={e => setSearchTerm(e.target.value)}
                className="form-input"
                style={{paddingLeft: 30, paddingRight: 12, paddingTop: 6, paddingBottom: 6, fontSize: '0.78rem', width: 240}}/>
            </div>
          }'''

replace_vrats_act = '''action={
            <div style={{display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap'}}>
              <a href={`/api/calendar.ics?year=${year}`} download={`sanatan-panchang-${year}.ics`}
                className="bg-indigo-700 hover:bg-indigo-800 text-white font-bold px-3 py-1.5 rounded-xl shadow-md border border-indigo-400 text-xs flex items-center gap-1.5 transition no-underline cursor-pointer">
                <span>📅</span>
                <span>{lang==='hi'?'गूगल कैलेण्डर (.ICS) सिंक':'Sync Phone Calendar (.ICS)'}</span>
              </a>
              <div style={{position: 'relative', display: 'flex', alignItems: 'center'}}>
                <span style={{position: 'absolute', left: 10, fontSize: '0.85rem', pointerEvents: 'none', opacity: 0.6}}>🔍</span>
                <input type="text"
                  placeholder={activeCategory === 'pure_rules' 
                    ? (lang==='hi'?'नियम खोजें (उदा. करवा, शिवरात्रि)...':'Search rules...')
                    : (lang==='hi'?'व्रत खोजें (उदा. देवउठनी, करवा चौथ)...':'Search Vrat/Festival...')}
                  value={searchTerm} onChange={e => setSearchTerm(e.target.value)}
                  className="form-input"
                  style={{paddingLeft: 30, paddingRight: 12, paddingTop: 6, paddingBottom: 6, fontSize: '0.78rem', width: 220}}/>
              </div>
            </div>
          }'''

if target_vrats_act in content:
    content = content.replace(target_vrats_act, replace_vrats_act, 1)
    print("2. Added .ICS sync button to VratsView")
else:
    print("2. target_vrats_act not found")

# 3. Replace static city selector with Live City Search input
target_city_block = '''          {/* City / Location */}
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
                  className="form-input" style={{width:'33%'}}/>
              </div>
            )}
          </div>'''

replace_city_block = '''          {/* City / Location (Live Search for Any Indian City, Village or Pilgrimage) */}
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
                  className="form-input" style={{width:'33%'}}/>
              </div>
            )}
          </div>'''

if target_city_block in content:
    content = content.replace(target_city_block, replace_city_block, 1)
    print("3. Replaced static city selector with Live City Search input")
else:
    print("3. target_city_block not found")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updates applied successfully!")
