
const { useState, useEffect, useRef } = React;

// ─────────────────────────────────────────────
// PRE-LOADED MAJOR CITIES DATABASE (56 CITIES)
// ─────────────────────────────────────────────
const CITIES = [
  // Sacred & Pilgrimage
  {name:"New Delhi",          lat:28.6139,  lon:77.2090,   tz:"Asia/Kolkata"},
  {name:"Varanasi (Kashi)",   lat:25.3176,  lon:82.9739,   tz:"Asia/Kolkata"},
  {name:"Ujjain (Mahakal)",   lat:23.1765,  lon:75.7885,   tz:"Asia/Kolkata"},
  {name:"Haridwar",           lat:29.9457,  lon:78.1642,   tz:"Asia/Kolkata"},
  {name:"Rishikesh",          lat:30.0869,  lon:78.2676,   tz:"Asia/Kolkata"},
  {name:"Ayodhya",            lat:26.7922,  lon:82.1998,   tz:"Asia/Kolkata"},
  {name:"Mathura",            lat:27.4924,  lon:77.6737,   tz:"Asia/Kolkata"},
  {name:"Vrindavan",          lat:27.5806,  lon:77.7006,   tz:"Asia/Kolkata"},
  {name:"Prayagraj (Allahabad)",lat:25.4358,lon:81.8463,   tz:"Asia/Kolkata"},
  {name:"Puri (Jagannath)",   lat:19.8135,  lon:85.8312,   tz:"Asia/Kolkata"},
  {name:"Tirupati (Balaji)",  lat:13.6288,  lon:79.4192,   tz:"Asia/Kolkata"},
  {name:"Dwarka",             lat:22.2442,  lon:68.9685,   tz:"Asia/Kolkata"},
  {name:"Somnath",            lat:20.8880,  lon:70.4010,   tz:"Asia/Kolkata"},
  {name:"Badrinath",          lat:30.7433,  lon:79.4938,   tz:"Asia/Kolkata"},
  {name:"Kedarnath",          lat:30.7352,  lon:79.0669,   tz:"Asia/Kolkata"},
  {name:"Rameswaram",         lat:9.2876,   lon:79.3129,   tz:"Asia/Kolkata"},
  {name:"Madurai (Meenakshi)",lat:9.9252,   lon:78.1198,   tz:"Asia/Kolkata"},
  {name:"Shirdi",             lat:19.7645,  lon:74.4762,   tz:"Asia/Kolkata"},
  {name:"Nashik (Trimbak)",   lat:19.9975,  lon:73.7898,   tz:"Asia/Kolkata"},
  {name:"Kanchipuram",        lat:12.8342,  lon:79.7036,   tz:"Asia/Kolkata"},
  // Metros & State Capitals
  {name:"Mumbai",             lat:19.0760,  lon:72.8777,   tz:"Asia/Kolkata"},
  {name:"Bangalore",          lat:12.9716,  lon:77.5946,   tz:"Asia/Kolkata"},
  {name:"Chennai",            lat:13.0827,  lon:80.2707,   tz:"Asia/Kolkata"},
  {name:"Kolkata",            lat:22.5726,  lon:88.3639,   tz:"Asia/Kolkata"},
  {name:"Hyderabad",          lat:17.3850,  lon:78.4867,   tz:"Asia/Kolkata"},
  {name:"Ahmedabad",          lat:23.0225,  lon:72.5714,   tz:"Asia/Kolkata"},
  {name:"Pune",               lat:18.5204,  lon:73.8567,   tz:"Asia/Kolkata"},
  {name:"Jaipur",             lat:26.9124,  lon:75.7873,   tz:"Asia/Kolkata"},
  {name:"Lucknow",            lat:26.8467,  lon:80.9462,   tz:"Asia/Kolkata"},
  {name:"Patna",              lat:25.5941,  lon:85.1376,   tz:"Asia/Kolkata"},
  {name:"Bhopal",             lat:23.2599,  lon:77.4126,   tz:"Asia/Kolkata"},
  {name:"Indore",             lat:22.7196,  lon:75.8577,   tz:"Asia/Kolkata"},
  {name:"Nagpur",             lat:21.1458,  lon:79.0882,   tz:"Asia/Kolkata"},
  {name:"Surat",              lat:21.1702,  lon:72.8311,   tz:"Asia/Kolkata"},
  {name:"Chandigarh",         lat:30.7333,  lon:76.7794,   tz:"Asia/Kolkata"},
  {name:"Amritsar",           lat:31.6340,  lon:74.8723,   tz:"Asia/Kolkata"},
  {name:"Dehradun",           lat:30.3165,  lon:78.0322,   tz:"Asia/Kolkata"},
  {name:"Jammu",              lat:32.7266,  lon:74.8570,   tz:"Asia/Kolkata"},
  {name:"Srinagar",           lat:34.0837,  lon:74.7973,   tz:"Asia/Kolkata"},
  {name:"Shimla",             lat:31.1048,  lon:77.1734,   tz:"Asia/Kolkata"},
  {name:"Guwahati",           lat:26.1445,  lon:91.7362,   tz:"Asia/Kolkata"},
  {name:"Ranchi",             lat:23.3441,  lon:85.3096,   tz:"Asia/Kolkata"},
  {name:"Raipur",             lat:21.2514,  lon:81.6296,   tz:"Asia/Kolkata"},
  {name:"Bhubaneswar",        lat:20.2961,  lon:85.8245,   tz:"Asia/Kolkata"},
  {name:"Kochi",              lat:9.9312,   lon:76.2673,   tz:"Asia/Kolkata"},
  {name:"Thiruvananthapuram", lat:8.5241,   lon:76.9366,   tz:"Asia/Kolkata"},
  // Global
  {name:"Kathmandu",          lat:27.7172,  lon:85.3240,   tz:"Asia/Kathmandu"},
  {name:"Dubai",              lat:25.2048,  lon:55.2708,   tz:"Asia/Dubai"},
  {name:"London",             lat:51.5074,  lon:-0.1278,   tz:"Europe/London"},
  {name:"New York",           lat:40.7128,  lon:-74.0060,  tz:"America/New_York"},
  {name:"San Francisco",      lat:37.7749,  lon:-122.4194, tz:"America/Los_Angeles"},
  {name:"Toronto",            lat:43.6532,  lon:-79.3832,  tz:"America/Toronto"},
  {name:"Singapore",          lat:1.3521,   lon:103.8198,  tz:"Asia/Singapore"},
  {name:"Sydney",             lat:-33.8688, lon:151.2093,  tz:"Australia/Sydney"},
  {name:"Nairobi",            lat:-1.2921,  lon:36.8219,   tz:"Africa/Nairobi"},
];

const WEEKDAYS_EN = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
const WEEKDAYS_HI = ["रवि","सोम","मंगल","बुध","गुरु","शुक्र","शनि"];
const MONTH_NAMES = ["January","February","March","April","May","June","July","August","September","October","November","December"];
const MONTH_NAMES_HI = ["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितम्बर","अक्टूबर","नवम्बर","दिसम्बर"];

function pct(frac) {
  if (frac === undefined || frac === null) return 0;
  return Math.min(100, Math.max(0, Math.round(frac * 100)));
}

// ─────────────────────────────────────────────
// ANGA CARD COMPONENT
// ─────────────────────────────────────────────
function AngaCard({ icon, labelEn, labelHi, valueEn, valueHi, ends, fraction, badge, lang, subDetail, extraBadge }) {
  return (
    <div className="anga-card flex flex-col justify-between">
      <div>
        <div className="flex items-start justify-between mb-1">
          <span className="text-xl">{icon}</span>
          <div className="flex items-center gap-1 flex-wrap justify-end">
            {extraBadge && (
              <span className="text-[10px] bg-red-100 text-red-800 border border-red-300 px-1.5 py-0.2 rounded font-bold">
                {extraBadge}
              </span>
            )}
            {badge && (
              <span className={`text-xs px-2 py-0.5 rounded-full font-semibold ${badge === 'Shukla' ? 'badge-shukla' : 'badge-krishna'}`}>
                {lang === 'hi' ? (badge === 'Shukla' ? 'शुक्ल पक्ष' : 'कृष्ण पक्ष') : `${badge} Paksha`}
              </span>
            )}
          </div>
        </div>
        <div className="text-xs font-semibold text-gray-500 uppercase tracking-wide">
          {lang === 'hi' ? labelHi : labelEn}
        </div>
        <div className="font-bold text-base mt-0.5 leading-snug" style={{color:"#8B0000"}}>
          {lang === 'hi' ? <span className="devanagari">{valueHi}</span> : valueEn}
        </div>
        {subDetail && (
          <div className="mt-1.5 p-1.5 bg-yellow-50 rounded-lg border border-yellow-200">
            {subDetail}
          </div>
        )}
      </div>
      <div>
        {fraction !== undefined && (
          <div className="mt-2">
            <div className="flex justify-between text-xs text-gray-400 mb-0.5">
              <span>{lang === 'hi' ? 'प्रगति' : 'Progress'}</span>
              <span>{pct(fraction)}%</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-1.5 overflow-hidden">
              <div className="h-1.5 rounded-full" style={{width: `${pct(fraction)}%`, background:'linear-gradient(90deg,#FF9933,#FFD700)'}}/>
            </div>
          </div>
        )}
        {ends && ends !== '—' && (
          <div className="mt-2 text-xs text-gray-600 flex items-center gap-1 font-medium bg-yellow-50 px-2 py-1 rounded">
            <span>⏱</span>
            <span>{lang === 'hi' ? 'समाप्ति' : 'Ends'}: <strong className="text-gray-800">{ends}</strong></span>
          </div>
        )}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// TIMING PILL
// ─────────────────────────────────────────────
function TimingPill({ icon, label, time }) {
  return (
    <div className="timing-pill flex-1 flex flex-col items-center gap-0.5 min-w-[100px]">
      <span className="text-lg">{icon}</span>
      <span className="text-xs text-gray-500 font-medium">{label}</span>
      <span className="font-bold text-sm" style={{color:"#8B0000"}}>{time || '—'}</span>
    </div>
  );
}

// ─────────────────────────────────────────────
// SECTION HEADER
// ─────────────────────────────────────────────
function SectionHeader({ icon, title, sub }) {
  return (
    <div className="flex items-center gap-2 mb-3 pb-2 border-b border-yellow-200">
      <span className="text-xl">{icon}</span>
      <div>
        <h2 className="font-bold text-base text-gray-800 leading-tight">{title}</h2>
        {sub && <p className="text-xs text-gray-500 leading-tight">{sub}</p>}
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// DAILY PANCHANG VIEW
// ─────────────────────────────────────────────
function DailyView({ data, lang, city, onNavigateToTravel }) {
  const [choghadiyaTab, setChoghadiyaTab] = useState('day');
  if (!data) return null;
  const d = data;

  const headerDate = (() => {
    const dt = new Date(d.date + 'T12:00:00');
    return dt.toLocaleDateString(lang === 'hi' ? 'hi-IN' : 'en-IN', {
      weekday: 'long', year: 'numeric', month: 'long', day: 'numeric'
    });
  })();

  const specialDays = d.special_days || [];

  return (
    <div className="fade-in space-y-4">
      {/* ── MAIN HEADER CARD ── */}
      <div className="card">
        <div className="header-gradient px-6 py-5 text-white">
          <div className="flex flex-wrap justify-between items-start gap-4">
            <div>
              <div className="text-xs font-semibold tracking-wider opacity-90 mb-1 flex items-center gap-1">
                <span>🕉️</span> <span>{lang==='hi'?'दृक पञ्चाङ्ग':'DRIK PANCHANG'}</span>
              </div>
              <h1 className="text-3xl font-extrabold">{city}</h1>
              <div className="text-sm opacity-95 mt-1 font-medium">{headerDate}</div>
              <div className="devanagari text-sm font-semibold opacity-90 mt-0.5">
                {d.vara?.hi} • {d.tithi?.paksha_hi} पक्ष • {d.tithi?.hi}
              </div>
            </div>
            <div className="text-right space-y-1">
              <div className="text-xs opacity-85">विक्रम संवत् / Vikram Samvat</div>
              <div className="font-bold text-2xl tracking-wide">{d.samvat?.vikram}</div>
              <div className="text-xs opacity-85">शक संवत् / Shaka: {d.samvat?.shaka}</div>
              <div className="mt-2 inline-block bg-white bg-opacity-20 backdrop-filter backdrop-blur-sm px-3 py-1 rounded-full text-xs font-semibold">
                📍 {d.location?.lat.toFixed(4)}°, {d.location?.lon.toFixed(4)}° ({d.location?.timezone})
              </div>
            </div>
          </div>
        </div>

        {/* ── MASA / RITU / AYANA ── */}
        <div className="px-6 py-3 flex flex-wrap gap-x-6 gap-y-2 bg-gradient-to-r from-orange-50 via-yellow-50 to-orange-50 border-b border-yellow-200 text-sm">
          <div>
            <span className="text-gray-500 font-medium">{lang==='hi'?'मास: ':'Month: '}</span>
            <strong style={{color:'#8B0000'}} className="font-bold">
              {lang==='hi' ? d.masa?.hi : d.masa?.en}
            </strong>
          </div>
          <div>
            <span className="text-gray-500 font-medium">{lang==='hi'?'ऋतु: ':'Ritu: '}</span>
            <strong style={{color:'#8B0000'}}>
              {lang==='hi' ? d.ritu?.hi : `${d.ritu?.en} (${d.ritu?.en2})`}
            </strong>
          </div>
          <div>
            <span className="text-gray-500 font-medium">{lang==='hi'?'अयन: ':'Ayana: '}</span>
            <strong style={{color:'#8B0000'}}>
              {lang==='hi' ? d.ayana?.hi : d.ayana?.en}
            </strong>
          </div>
          <div>
            <span className="text-gray-500 font-medium">JD: </span>
            <strong className="text-gray-700">{d.jd}</strong>
          </div>
        </div>
      </div>

      {/* ── TODAY'S FASTING & VRAT GUIDE (PROMINENT CARD) ── */}
      {(d.vrat_info?.is_fast_day || d.vrat_info?.is_parana_day) && (
        <div className={`card p-4 border-l-4 ${d.vrat_info?.is_fast_day ? 'border-green-600 bg-gradient-to-r from-green-50 via-yellow-50 to-orange-50' : 'border-yellow-600 bg-gradient-to-r from-yellow-50 via-orange-50 to-yellow-50'}`}>
          <div className="flex flex-wrap justify-between items-start gap-2 mb-2">
            <div className="flex items-center gap-2">
              <span className="text-3xl">{d.vrat_info?.is_fast_day ? '🌿' : '🌾'}</span>
              <div>
                <span className="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-white bg-opacity-90 border border-yellow-300 text-yellow-900">
                  {d.vrat_info?.is_fast_day ? (lang==='hi'?'आज का मुख्य व्रत':'Today\'s Fasting Day') : (lang==='hi'?'व्रत पारण दिवस':'Fasting Completion / Parana')}
                </span>
                <h2 className="font-extrabold text-xl text-red-900 mt-0.5">
                  {lang === 'hi'
                    ? (d.vrat_info?.is_fast_day ? d.vrat_info?.fast_name_hi : d.vrat_info?.parana_for_hi)
                    : (d.vrat_info?.is_fast_day ? d.vrat_info?.fast_name_en : d.vrat_info?.parana_for_hi)}
                </h2>
              </div>
            </div>
            {d.vrat_info?.category && (
              <span className="text-xs font-bold px-3 py-1 rounded-full bg-green-200 text-green-900 border border-green-300">
                {d.vrat_info?.category}
              </span>
            )}
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2 text-xs">
            <div className="bg-white p-3 rounded-lg border border-yellow-200 shadow-sm">
              <span className="font-bold text-gray-700 block mb-1">
                📜 {lang==='hi'?'व्रत नियम व विधि:':'Fasting Rules & Guidelines:'}
              </span>
              <p className="text-gray-600 leading-relaxed font-medium">
                {lang === 'hi' ? d.vrat_info?.rules_hi : d.vrat_info?.rules_en}
              </p>
            </div>

            <div className="bg-white p-3 rounded-lg border border-yellow-200 shadow-sm space-y-1.5">
              {d.vrat_info?.fast_timing_hi && (
                <div className="flex justify-between items-center bg-red-50 p-2 rounded-lg border border-red-200">
                  <span className="font-semibold text-red-950">⏱️ {lang==='hi'?'व्रत काल:':'Fast Duration:'}</span>
                  <span className="font-bold text-red-900 font-mono text-[11px]">{lang==='hi'?d.vrat_info.fast_timing_hi:d.vrat_info.fast_timing_en}</span>
                </div>
              )}
              {d.vrat_info?.ekadashi_ended_at_hi && (
                <div className="flex justify-between items-center bg-blue-50 p-2 rounded-lg border border-blue-200">
                  <span className="font-semibold text-blue-950">ℹ️ {lang==='hi'?'पूर्व एकादशी स्थिति:':'Prior Ekadashi:'}</span>
                  <span className="font-bold text-blue-900 text-[11px]">{d.vrat_info.ekadashi_ended_at_hi}</span>
                </div>
              )}
              {d.vrat_info?.is_parana_day && d.vrat_info?.parana_window && (
                <div className="flex justify-between items-center bg-yellow-100 p-2 rounded-lg border border-yellow-300">
                  <span className="font-bold text-yellow-900">⏱️ {lang==='hi'?'पारण समय':'Parana Window'}:</span>
                  <span className="font-mono font-extrabold text-sm text-red-900">{d.vrat_info?.parana_window}</span>
                </div>
              )}
              {d.vrat_info?.puja_time && (
                <div className="flex justify-between items-center bg-green-50 p-2 rounded-lg border border-green-200">
                  <span className="font-semibold text-green-900">🕉️ {lang==='hi'?'पूजा समय':'Puja Muhurat'}:</span>
                  <span className="font-bold text-green-900">{d.vrat_info?.puja_time}</span>
                </div>
              )}
              {d.vrat_info?.chandra_arghya && (
                <div className="flex justify-between items-center bg-purple-50 p-2 rounded-lg border border-purple-200">
                  <span className="font-semibold text-purple-900">🌝 {lang==='hi'?'चन्द्र अर्घ्य समय':'Chandra Arghya'}:</span>
                  <span className="font-bold text-purple-900">{d.vrat_info?.chandra_arghya}</span>
                </div>
              )}
              <div className="text-[11px] text-gray-500 italic">
                {lang==='hi'?'शास्त्रानुसार व्रत का संकल्प व नियम निष्ठापूर्वक पालन करें।':'Follow traditional Vedic fasting observance with purity.'}
              </div>
            </div>
          </div>

          {/* Tithi Span & Confusion Clarifier Banner */}
          {(d.vrat_info?.tithi_clarification_hi || d.tithi?.explanation_hi) && (
            <div className="mt-3 p-3 bg-amber-50 rounded-lg border border-amber-300 text-xs text-amber-950">
              <div className="font-bold flex items-center justify-between mb-1.5 pb-1 border-b border-amber-200">
                <div className="flex items-center gap-1.5 text-amber-900">
                  <span>💡</span>
                  <span>{lang==='hi'?'तिथि कालक्रम एवं व्रत का समय (संशय निवारण):':'Tithi Span & Fasting Guidance:'}</span>
                </div>
                <div className="flex items-center gap-1">
                  {d.tithi?.is_kshaya && (
                    <span className="bg-red-600 text-white text-[10px] px-2 py-0.5 rounded-full font-bold">
                      {lang==='hi'?'⚠️ क्षय तिथि':'⚠️ Kshaya Tithi'}
                    </span>
                  )}
                  {d.tithi?.is_vriddhi && (
                    <span className="bg-blue-600 text-white text-[10px] px-2 py-0.5 rounded-full font-bold">
                      {lang==='hi'?'📅 वृद्धि तिथि':'📅 Vriddhi Tithi'}
                    </span>
                  )}
                </div>
              </div>
              <p className="leading-relaxed font-medium">
                {lang==='hi' ? (d.vrat_info?.tithi_clarification_hi || d.tithi?.explanation_hi) : (d.vrat_info?.tithi_clarification_en || d.tithi?.explanation_en)}
              </p>

              {/* Tithi Steps Timeline */}
              {d.tithi?.timeline && d.tithi.timeline.length > 0 && (
                <div className="mt-2.5 pt-2 border-t border-amber-200 grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2">
                  {d.tithi.timeline.map((step, sIdx) => (
                    <div key={sIdx} className="bg-white p-2 rounded-lg border border-amber-200 shadow-xs flex flex-col justify-between">
                      <div className="flex justify-between items-center text-[11px]">
                        <span className="font-bold text-red-900">{lang==='hi'?step.name_hi:step.name_en}</span>
                        <span className={`text-[9px] px-1.5 py-0.5 rounded font-semibold ${step.is_kshaya ? 'bg-red-100 text-red-800' : 'bg-amber-100 text-amber-900'}`}>
                          {step.badge}
                        </span>
                      </div>
                      <div className="text-[11px] text-gray-700 font-mono mt-1">
                        ⏱️ {lang==='hi'?step.span_hi:step.span_en}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
          </div>
        </div>
      )}

      {/* ── FESTIVAL & VRAT PROMINENT BANNER (IF ANY) ── */}
      {specialDays.length > 0 && (
        <div className="card p-4 bg-gradient-to-r from-red-50 via-yellow-50 to-orange-50 border-l-4 border-yellow-500">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-2xl">🎉</span>
            <h2 className="font-bold text-base text-red-900">
              {lang === 'hi' ? 'आज के प्रमुख व्रत एवं त्यौहार' : "Today's Festivals & Vrats"}
            </h2>
          </div>
          <div className="flex flex-wrap gap-2">
            {specialDays.map((fest, idx) => (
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
            ))}
          </div>
        </div>
      )}

      {/* ── PANCHA ANGA (5 LIMBS + SUN & MOON RASHI) ── */}
      <div className="card p-4">
        <SectionHeader icon="🪬"
          title={lang==='hi'?"पञ्चाङ्ग पाँच मुख्य अंग":"Pancha Anga (Five Limbs of the Day)"}
          sub={lang==='hi'?"तिथि, वार, नक्षत्र, योग, करण एवं राशि विस्तार":"Tithi, Vara, Nakshatra, Yoga, Karana & Rashis"}/>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
          <AngaCard icon="📅" labelEn="Vara (Day)" labelHi="वार"
            valueEn={d.vara?.en_weekday} valueHi={d.vara?.hi} lang={lang}/>
          <AngaCard icon="🌙" labelEn="Tithi" labelHi="तिथि"
            valueEn={d.tithi?.en} valueHi={d.tithi?.hi}
            ends={d.tithi?.ends} fraction={d.tithi?.fraction}
            badge={d.tithi?.paksha_en} lang={lang}
            extraBadge={d.tithi?.is_kshaya ? (lang==='hi'?'⚠️ क्षय तिथि':'⚠️ Kshaya') : (d.tithi?.is_vriddhi ? (lang==='hi'?'📅 वृद्धि तिथि':'📅 Vriddhi') : null)}
            subDetail={
              d.tithi?.next_tithi ? (
                <div className="text-[11px]">
                  <span className="font-bold text-red-900 block">
                    {lang==='hi'?'तदुपरान्त:':'Next:'} {lang==='hi'?d.tithi.next_tithi.hi:d.tithi.next_tithi.en}
                  </span>
                  <span className="text-[10px] text-gray-600 font-mono block">
                    {d.tithi.next_tithi.starts} → {d.tithi.next_tithi.ends}
                  </span>
                </div>
              ) : (d.tithi?.prev_tithi ? (
                <div className="text-[11px]">
                  <span className="font-bold text-gray-700 block">
                    {lang==='hi'?'पूर्व तिथि:':'Prior:'} {lang==='hi'?d.tithi.prev_tithi.hi:d.tithi.prev_tithi.en}
                  </span>
                  <span className="text-[10px] text-gray-500 font-mono block">
                    {lang==='hi'?`प्रातः ${d.tithi.prev_tithi.ends} तक`:`Until ${d.tithi.prev_tithi.ends}`}
                  </span>
                </div>
              ) : null)
            }
          />
          <AngaCard icon="⭐" labelEn="Nakshatra" labelHi="नक्षत्र"
            valueEn={`${d.nakshatra?.en} (Pada ${d.nakshatra?.pada})`}
            valueHi={`${d.nakshatra?.hi} (पाद ${d.nakshatra?.pada})`}
            ends={d.nakshatra?.ends} fraction={d.nakshatra?.fraction} lang={lang}/>
          <AngaCard icon="🔮" labelEn="Yoga" labelHi="योग"
            valueEn={d.yoga?.en} valueHi={d.yoga?.hi}
            ends={d.yoga?.ends} fraction={d.yoga?.fraction} lang={lang}/>
          <AngaCard icon="⚖️" labelEn="Karana" labelHi="करण"
            valueEn={d.karana?.en} valueHi={d.karana?.hi}
            ends={d.karana?.ends} fraction={d.karana?.fraction} lang={lang}/>
          <AngaCard icon="☀️" labelEn="Sun Rashi" labelHi="सूर्य राशि"
            valueEn={`${d.sun?.rashi_en} (${d.sun?.rashi_west})`}
            valueHi={d.sun?.rashi_hi} lang={lang}/>
          <AngaCard icon="🌕" labelEn="Moon Rashi" labelHi="चन्द्र राशि"
            valueEn={`${d.moon?.rashi_en} (${d.moon?.rashi_west})`}
            valueHi={d.moon?.rashi_hi}
            ends={d.moon?.transit} lang={lang}/>
          {/* Quick Disha Shool Card */}
          <div className="anga-card bg-orange-50 border border-orange-200 flex flex-col justify-between">
            <div>
              <div className="flex items-center justify-between mb-1">
                <span className="text-xl">🧭</span>
                <span className="text-xs bg-red-100 text-red-700 px-2 py-0.5 rounded-full font-bold">दिशाशूल</span>
              </div>
              <div className="text-xs font-semibold text-gray-500 uppercase">
                {lang==='hi'?'आज का दिशाशूल':'Disha Shool'}
              </div>
              <div className="font-bold text-base text-red-800 mt-0.5">
                {lang==='hi'?d.disha_shool?.direction_hi:d.disha_shool?.direction_en}
              </div>
              <div className="text-xs text-gray-600 mt-1 line-clamp-2">
                {lang==='hi'?d.disha_shool?.remedy_hi:d.disha_shool?.remedy_en}
              </div>
            </div>
            <button onClick={onNavigateToTravel}
              className="mt-2 text-xs font-semibold text-yellow-800 hover:text-yellow-900 underline flex items-center gap-1">
              <span>{lang==='hi'?'यात्रा कैलकुलेटर देखें':'Check Travel Route'}</span> ➔
            </button>
          </div>
        </div>
      </div>

      {/* ── 24-HR TITHI TIMELINE & CLARIFICATION CARD (When multiple tithis or Kshaya/Vriddhi) ── */}
      {d.tithi && (d.tithi.next_tithi || d.tithi.prev_tithi || d.tithi.is_kshaya || d.tithi.is_vriddhi) && !d.vrat_info?.is_fast_day && !d.vrat_info?.is_parana_day && (
        <div className="card p-4 border-l-4 border-amber-500 bg-amber-50 bg-opacity-30">
          <SectionHeader icon="🌙"
            title={lang==='hi'?"तिथि कालक्रम व स्थिति (24-Hour Multi-Tithi Span)":"Day's Complete Tithi Timeline"}
            sub={lang==='hi'?"सूर्योदय, दिन एवं रात्रि में गतिमान समस्त तिथियों का स्पष्ट विवरण":"Chronological Timeline of Tithis, Transitions & Kshaya/Vriddhi Status"}/>
          <div className="text-xs text-gray-800 mb-2 leading-relaxed font-medium">
            {lang==='hi' ? d.tithi.explanation_hi : d.tithi.explanation_en}
          </div>
          {d.tithi.timeline && (
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2 mt-2">
              {d.tithi.timeline.map((step, sIdx) => (
                <div key={sIdx} className="bg-white p-2.5 rounded-lg border border-amber-200 shadow-xs flex flex-col justify-between">
                  <div className="flex justify-between items-center text-xs">
                    <span className="font-bold text-red-950">{lang==='hi'?step.name_hi:step.name_en}</span>
                    <span className={`text-[10px] px-2 py-0.5 rounded-full font-bold ${step.is_kshaya ? 'bg-red-100 text-red-800 border border-red-300' : 'bg-amber-100 text-amber-900'}`}>
                      {step.badge}
                    </span>
                  </div>
                  <div className="text-xs text-gray-700 font-mono mt-1.5">
                    ⏱️ {lang==='hi'?step.span_hi:step.span_en}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* ── TIMINGS ROW ── */}
      <div className="card p-4">
        <SectionHeader icon="⏰"
          title={lang==='hi'?"सूर्योदय, सूर्यास्त एवं चन्द्र स्थिति":"Day & Night Timings"}
          sub={lang==='hi'?"स्थान-आधारित सटीक दृश्य समय":"Location-based Precise Topocentric Timings"}/>
        <div className="flex flex-wrap gap-3">
          <TimingPill icon="🌅" label={lang==='hi'?"सूर्योदय":"Sunrise"} time={d.timings?.sunrise}/>
          <TimingPill icon="🌇" label={lang==='hi'?"सूर्यास्त":"Sunset"}  time={d.timings?.sunset}/>
          <TimingPill icon="🌝" label={lang==='hi'?"चन्द्रोदय":"Moonrise"} time={d.timings?.moonrise}/>
          <TimingPill icon="🌚" label={lang==='hi'?"चन्द्रास्त":"Moonset"}  time={d.timings?.moonset}/>
        </div>
      </div>

      {/* ── AUSPICIOUS & INAUSPICIOUS MUHURATS ── */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Shubh Muhurats */}
        <div className="card p-4 border-t-4 border-green-500">
          <SectionHeader icon="✨"
            title={lang==='hi'?"शुभ मुहूर्त":"Auspicious Muhurats"}
            sub={lang==='hi'?"पूजा, व्यापार, यात्रा व नवीन कार्य हेतु":"Best for Auspicious Activities"}/>
          <div className="space-y-2 text-sm">
            {[
              { labelEn: "Abhijit Muhurat", labelHi: "अभिजित मुहूर्त", range: d.muhurats?.auspicious?.abhijit, tag: "सर्वश्रेष्ठ" },
              { labelEn: "Brahma Muhurat", labelHi: "ब्रह्म मुहूर्त", range: d.muhurats?.auspicious?.brahma, tag: "ईश्वर ध्यान" },
              { labelEn: "Amrit Kaal", labelHi: "अमृत काल", range: d.muhurats?.auspicious?.amrit, tag: "शुभ सिद्धि" },
              { labelEn: "Vijaya Muhurat", labelHi: "विजय मुहूर्त", range: d.muhurats?.auspicious?.vijaya, tag: "कार्य विजय" },
              { labelEn: "Godhuli Muhurat", labelHi: "गोधूलि मुहूर्त", range: d.muhurats?.auspicious?.godhuli, tag: "संध्या पूजा" },
              { labelEn: "Pratah Sandhya", labelHi: "प्रातः संध्या", range: d.muhurats?.auspicious?.pratah_sandhya },
              { labelEn: "Sayahna Sandhya", labelHi: "सायंकाल संध्या", range: d.muhurats?.auspicious?.sayahna_sandhya },
              { labelEn: "Nishita Muhurat", labelHi: "निशीथ काल (मध्यरात्रि)", range: d.muhurats?.auspicious?.nishita, tag: "शिव/काली पूजा" },
            ].map((m, idx) => (
              <div key={idx} className="flex justify-between items-center py-1.5 px-2.5 rounded bg-green-50 hover:bg-green-100 transition">
                <div className="flex items-center gap-1.5">
                  <span className="font-semibold text-gray-800">{lang==='hi'?m.labelHi:m.labelEn}</span>
                  {m.tag && <span className="text-[10px] bg-green-200 text-green-800 px-1.5 py-0.5 rounded font-bold">{m.tag}</span>}
                </div>
                <div className="font-mono font-bold text-green-900">
                  {m.range?.start || '—'} – {m.range?.end || '—'}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Ashubh Muhurats */}
        <div className="card p-4 border-t-4 border-red-500">
          <SectionHeader icon="⚠️"
            title={lang==='hi'?"अशुभ काल व वर्जित समय":"Inauspicious Periods"}
            sub={lang==='hi'?"शुभ कार्य व नवीन शुरुआत इसमें त्याज्य हैं":"Avoid Starting New Tasks in These Times"}/>
          <div className="space-y-2 text-sm">
            {[
              { labelEn: "Rahu Kaal", labelHi: "राहु काल", range: d.muhurats?.inauspicious?.rahu, tag: "पूर्णतः वर्जित" },
              { labelEn: "Yamaganda", labelHi: "यमगण्ड", range: d.muhurats?.inauspicious?.yamaganda, tag: "अशुभ" },
              { labelEn: "Gulika Kaal", labelHi: "गुलिका काल", range: d.muhurats?.inauspicious?.gulika, tag: "अशुभ" },
              { labelEn: "Varjyam", labelHi: "वर्ज्यम्", range: d.muhurats?.inauspicious?.varjyam, tag: "त्याज्य काल" },
            ].map((m, idx) => (
              <div key={idx} className="flex justify-between items-center py-1.5 px-2.5 rounded bg-red-50 hover:bg-red-100 transition">
                <div className="flex items-center gap-1.5">
                  <span className="font-semibold text-gray-800">{lang==='hi'?m.labelHi:m.labelEn}</span>
                  {m.tag && <span className="text-[10px] bg-red-200 text-red-800 px-1.5 py-0.5 rounded font-bold">{m.tag}</span>}
                </div>
                <div className="font-mono font-bold text-red-900">
                  {m.range?.start || '—'} – {m.range?.end || '—'}
                </div>
              </div>
            ))}

            {/* Durmuhurtam slots */}
            {d.muhurats?.inauspicious?.durmuhurta && d.muhurats?.inauspicious?.durmuhurta.map((slot, i) => (
              <div key={i} className="flex justify-between items-center py-1.5 px-2.5 rounded bg-red-50 hover:bg-red-100 transition">
                <span className="font-semibold text-gray-800">
                  {lang==='hi'?`दुर्मुहूर्त (खंड ${i+1})`:`Durmuhurtam (Slot ${i+1})`}
                </span>
                <span className="font-mono font-bold text-red-900">
                  {slot.start} – {slot.end}
                </span>
              </div>
            ))}
          </div>

          {/* Bhadra Status */}
          <div className="mt-4 pt-3 border-t border-red-200">
            <div className={`p-2.5 rounded-lg text-xs flex justify-between items-center ${d.muhurats?.bhadra?.is_active ? 'bg-red-100 text-red-900 border border-red-300' : 'bg-gray-100 text-gray-600'}`}>
              <div>
                <span className="font-bold">🛡️ {lang==='hi'?'भद्रा विचार: ':'Bhadra Status: '}</span>
                <span>{d.muhurats?.bhadra?.is_active ? (lang==='hi'?'भद्रा उपस्थित है (विष्टि करण)':'Bhadra is Active') : (lang==='hi'?'भद्रा नहीं है (शुभ)':'No Bhadra')}</span>
              </div>
              {d.muhurats?.bhadra?.is_active && (
                <div className="text-right">
                  <span className="font-bold text-red-900 block">{lang==='hi'?d.muhurats?.bhadra?.vaas_hi:d.muhurats?.bhadra?.vaas_en}</span>
                  <span className="text-[10px] text-gray-600 block">{d.muhurats?.bhadra?.mukha} | {d.muhurats?.bhadra?.puchha}</span>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* ── SHUBH YOGAS CARD (IF ANY ACTIVE) ── */}
      {d.shubh_yogas && d.shubh_yogas.length > 0 && (
        <div className="card p-4 bg-gradient-to-r from-yellow-50 via-amber-50 to-orange-50 border-l-4 border-yellow-500">
          <SectionHeader icon="👑"
            title={lang==='hi'?"आज के विशिष्ट शुभ योग":"Auspicious Astronomical Yogas"}
            sub={lang==='hi'?"सर्वार्थ सिद्धि, अमृत सिद्धि, त्रिपुष्कर अथवा पुष्य महायोग":"Auspicious Timings for Prosperity and Success"}/>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            {d.shubh_yogas.map((y, idx) => (
              <div key={idx} className="bg-white p-3 rounded-lg border border-yellow-300 shadow-sm flex items-start gap-2.5">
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

      {/* ── PANCHAK & GANDMOOL DEDICATED CARDS (WITH EXACT TIMINGS) ── */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* 1. PANCHAK CARD */}
        <div className={`card p-4 border-t-4 ${d.panchak?.is_active ? 'border-red-600 bg-red-50 bg-opacity-20' : 'border-green-600 bg-green-50 bg-opacity-20'}`}>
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

                <div className="bg-white p-2.5 rounded-lg border border-red-200">
                  <span className="font-bold text-red-900 block mb-1">
                    ⚠️ {lang==='hi'?'पञ्चक में 5 वर्जित कर्म:':'5 Prohibited Actions in Panchak:'}
                  </span>
                  <ul className="list-disc list-inside text-gray-700 space-y-0.5">
                    {d.panchak?.prohibited && d.panchak.prohibited.map((item, idx) => (
                      <li key={idx} className="leading-snug">{item}</li>
                    ))}
                  </ul>
                </div>

                {d.panchak?.remedy_hi && (
                  <div className="text-[11px] text-gray-600 bg-yellow-50 p-2 rounded border border-yellow-200 italic">
                    💡 <strong>{lang==='hi'?'परिहार / उपाय:':'Remedy:'}</strong> {d.panchak.remedy_hi}
                  </div>
                )}
              </>
            ) : (
              <div className="bg-white p-3 rounded-lg border border-green-200 space-y-2">
                <p className="text-green-800 font-semibold">
                  {lang==='hi'?'आज पञ्चक का कोई दोष नहीं है। समस्त शुभ कार्य, छत निर्माण, यात्रा आदि निर्विघ्न किए जा सकते हैं।':'No Panchak today. All auspicious activities and construction permitted.'}
                </p>
                {d.panchak?.next_start_time && (
                  <div className="text-xs text-gray-600 border-t pt-2">
                    ⏱️ {lang==='hi'?'आगामी पञ्चक प्रारम्भ:':'Next Panchak Starts:'} <strong className="text-red-800 font-mono">{d.panchak.next_start_time}</strong>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* 2. GANDMOOL NAKSHATRA CARD */}
        <div className={`card p-4 border-t-4 ${d.gandmool?.is_active ? 'border-purple-600 bg-purple-50 bg-opacity-20' : 'border-green-600 bg-green-50 bg-opacity-20'}`}>
          <div className="flex justify-between items-start mb-2 pb-2 border-b border-gray-200">
            <div className="flex items-center gap-2">
              <span className="text-2xl">🌿</span>
              <div>
                <h2 className="font-bold text-base text-gray-900 leading-tight">
                  {lang==='hi'?'गण्डमूल नक्षत्र विचार':'Gandmool Nakshatra Analysis'}
                </h2>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full inline-block mt-0.5 ${d.gandmool?.is_active ? 'bg-purple-200 text-purple-900' : 'bg-green-200 text-green-900'}`}>
                  {lang==='hi'?d.gandmool?.status_hi:d.gandmool?.status_en}
                </span>
              </div>
            </div>
            {d.gandmool?.is_active && (
              <div className="text-right">
                <span className="text-xs font-bold px-2 py-1 rounded bg-purple-100 text-purple-900 border border-purple-300 block">
                  {d.gandmool?.nakshatra_hi}
                </span>
                <span className="text-[10px] text-gray-500 mt-0.5 block">{d.gandmool?.lord}</span>
              </div>
            )}
          </div>

          <div className="space-y-2 text-xs">
            {d.gandmool?.is_active ? (
              <>
                <div className="grid grid-cols-2 gap-2 bg-white p-2.5 rounded-lg border border-purple-200">
                  <div>
                    <span className="text-gray-500 font-medium block">{lang==='hi'?'प्रारम्भ समय':'Start Time'}</span>
                    <strong className="text-purple-900 font-mono text-xs">{d.gandmool?.start_time}</strong>
                  </div>
                  <div>
                    <span className="text-gray-500 font-medium block">{lang==='hi'?'समाप्ति समय':'End Time'}</span>
                    <strong className="text-green-800 font-mono text-xs">{d.gandmool?.end_time}</strong>
                  </div>
                </div>

                <div className="bg-white p-2.5 rounded-lg border border-purple-200">
                  <div className="flex justify-between items-center mb-1">
                    <span className="font-bold text-purple-950">
                      🔮 {lang==='hi'?`चरण फल (पाद ${d.gandmool?.current_pada}):`:`Charan Impact (Pada ${d.gandmool?.current_pada}):`}
                    </span>
                  </div>
                  <p className="text-gray-700 leading-relaxed font-semibold">
                    {d.gandmool?.pada_phal}
                  </p>
                </div>

                {d.gandmool?.shanti_hi && (
                  <div className="text-[11px] text-gray-600 bg-purple-50 p-2 rounded border border-purple-200">
                    🙏 <strong>{lang==='hi'?'मूल शान्ति पूजा विधि:':'Mool Shanti Remedy:'}</strong> {d.gandmool.shanti_hi}
                  </div>
                )}
              </>
            ) : (
              <div className="bg-white p-3 rounded-lg border border-green-200 space-y-2">
                <p className="text-green-800 font-semibold">
                  {lang==='hi'?'आज कोई भी गण्डमूल नक्षत्र (अश्विनी, आश्लेषा, मघा, ज्येष्ठा, मूल, रेवती) सक्रिय नहीं है। जन्म व शुभ कार्यों हेतु उत्तम समय है।':'No Gandmool nakshatra active today. Highly auspicious.'}
                </p>
                <div className="text-[11px] text-gray-500">
                  {lang==='hi'?'गण्डमूल नक्षत्र केवल 6 नक्षत्रों (केतु व बुध के नक्षत्रों) में मान्य होता है।':'Gandmool is confined to the 6 junction nakshatras of Ketu and Mercury.'}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* ── NAVAGRAHA POSITION TABLE (नवग्रह गोचर व स्पष्ट स्थिति) ── */}
      {d.navagraha && d.navagraha.length > 0 && (
        <div className="card p-4">
          <SectionHeader icon="🪐"
            title={lang==='hi'?"नवग्रह स्पष्ट स्थिति व गोचर (Navagraha Planetary Positions)":"Planetary Ephemeris & Retrograde Status"}
            sub={lang==='hi'?"दृक सिद्ध निरयण स्पष्ट अंश, राशि, नक्षत्र, पाद एवं मार्गी/वक्री गति":"Nirayana Longitudes, Rashi, Nakshatra, Pada & Motion"}/>
          <div className="overflow-x-auto text-xs">
            <table className="min-w-full divide-y divide-gray-200 border rounded-lg overflow-hidden">
              <thead className="bg-gradient-to-r from-red-800 to-orange-700 text-white font-semibold">
                <tr>
                  <th className="p-2.5 text-left">ग्रह (Planet)</th>
                  <th className="p-2.5 text-left">राशि (Rashi / Sign)</th>
                  <th className="p-2.5 text-left">स्पष्ट अंश (Exact Degree)</th>
                  <th className="p-2.5 text-left">नक्षत्र व पाद (Nakshatra & Pada)</th>
                  <th className="p-2.5 text-center">गति (Motion)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100 font-medium">
                {d.navagraha.map((g, idx) => (
                  <tr key={idx} className={idx % 2 === 0 ? 'bg-white hover:bg-yellow-50' : 'bg-gray-50 hover:bg-yellow-50'}>
                    <td className="p-2.5 font-bold text-red-950 flex items-center gap-1.5">
                      <span>{g.name_en === 'Surya' ? '☀️' : g.name_en === 'Chandra' ? '🌙' : g.name_en === 'Mangala' ? '🔴' : g.name_en === 'Budha' ? '🟢' : g.name_en === 'Guru' ? '🟡' : g.name_en === 'Shukra' ? '⚪' : g.name_en === 'Shani' ? '🪐' : '🐉'}</span>
                      <span>{lang==='hi'?g.name_hi:g.name_en}</span>
                    </td>
                    <td className="p-2.5 font-semibold text-gray-800">
                      {lang==='hi'?g.rashi_hi:g.rashi_en}
                    </td>
                    <td className="p-2.5 font-mono text-gray-700 font-bold">
                      {g.degree_formatted}
                    </td>
                    <td className="p-2.5 text-gray-700">
                      {lang==='hi'?g.nakshatra_hi:g.nakshatra_en} (पाद {g.pada})
                    </td>
                    <td className="p-2.5 text-center">
                      <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${g.is_retrograde ? 'bg-red-100 text-red-800 border border-red-300' : 'bg-green-100 text-green-800 border border-green-300'}`}>
                        {lang==='hi'?g.motion_hi:g.motion_en}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* ── CHOGHADIYA (दिन और रात का चौघड़िया) ── */}
      <div className="card p-4">
        <div className="flex flex-wrap justify-between items-center mb-3 pb-2 border-b border-yellow-200 gap-2">
          <div className="flex items-center gap-2">
            <span className="text-xl">⏱️</span>
            <div>
              <h2 className="font-bold text-base text-gray-800 leading-tight">
                {lang==='hi'?'चौघड़िया (दिन व रात्रि)':'Choghadiya Muhurat (Day & Night)'}
              </h2>
              <p className="text-xs text-gray-500">
                {lang==='hi'?'शुभ, लाभ, अमृत, चर (शुभ) तथा उद्वेग, काल, रोग (अशुभ)':'Auspicious and Inauspicious Muhurat Slots'}
              </p>
            </div>
          </div>
          <div className="flex gap-1 bg-yellow-100 p-1 rounded-lg">
            <button
              onClick={() => setChoghadiyaTab('day')}
              className={`px-3 py-1 text-xs font-bold rounded-md transition ${choghadiyaTab==='day' ? 'bg-orange-500 text-white shadow' : 'text-gray-700 hover:bg-yellow-200'}`}>
              ☀️ {lang==='hi'?'दिन का चौघड़िया':'Day Choghadiya'}
            </button>
            <button
              onClick={() => setChoghadiyaTab('night')}
              className={`px-3 py-1 text-xs font-bold rounded-md transition ${choghadiyaTab==='night' ? 'bg-indigo-900 text-white shadow' : 'text-gray-700 hover:bg-yellow-200'}`}>
              🌙 {lang==='hi'?'रात का चौघड़िया':'Night Choghadiya'}
            </button>
          </div>
        </div>

        {/* Choghadiya Table */}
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
              <div key={i} className={`p-2.5 rounded-lg border ${bgClass} flex flex-col justify-between shadow-sm`}>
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

      {/* ── PLANETARY DEGREES (PATRA VERIFICATION) ── */}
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
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// MONTHLY CALENDAR VIEW (WITH 1-CLICK DRILLDOWN)
// ─────────────────────────────────────────────
function MonthlyView({ data, lang, year, month, onSelectDay }) {
  const [selectedCell, setSelectedCell] = useState(null);
  if (!data || !data.days) return null;

  const firstDate = new Date(year, month - 1, 1);
  const startDow = firstDate.getDay(); // 0=Sun
  const cells = [];
  for (let i = 0; i < startDow; i++) cells.push(null);
  data.days.forEach(d => cells.push(d));

  function tithiBadgeColor(idx) {
    if (idx < 15) return { bg:'#FFF3CD', color:'#856404', border:'#FFEAA7' };
    return { bg:'#E8EEFF', color:'#1a237e', border:'#C5CAE9' };
  }

  const weekdays = lang === 'hi' ? WEEKDAYS_HI : WEEKDAYS_EN;

  return (
    <div className="fade-in space-y-4">
      <div className="card p-4">
        <div className="flex flex-wrap justify-between items-center mb-3 pb-2 border-b border-yellow-200 gap-2">
          <SectionHeader icon="📆"
            title={`${lang==='hi'?MONTH_NAMES_HI[month-1]:MONTH_NAMES[month-1]} ${year}`}
            sub={lang==='hi'?"किसी भी तिथि पर क्लिक करके विस्तृत पञ्चाङ्ग देखें":"Click any date box to view complete day details"}/>
          <div className="text-xs font-semibold text-gray-500 bg-yellow-50 px-3 py-1.5 rounded-lg border border-yellow-200">
            💡 {lang==='hi'?'तारीख पर क्लिक करें ➔ पूरा पञ्चाङ्ग खुलेगा':'Click any date to see full Panchang'}
          </div>
        </div>

        {/* Weekday headers */}
        <div className="grid grid-cols-7 gap-1 mb-2">
          {weekdays.map((w, idx) => (
            <div key={idx} className="text-center text-xs font-bold py-1.5 rounded text-white"
                 style={{background: idx === 0 ? '#B22222' : '#FF9933'}}>
              {w}
            </div>
          ))}
        </div>

        {/* Calendar grid */}
        <div className="grid grid-cols-7 gap-1">
          {cells.map((cell, idx) => {
            if (!cell) {
              return <div key={idx} className="bg-gray-50 rounded-lg opacity-40 min-h-[86px]"/>;
            }
            const isToday = (() => {
              const today = new Date();
              return today.getFullYear() === year && (today.getMonth()+1) === month && today.getDate() === cell.day;
            })();

            const bc = tithiBadgeColor(cell.tithi_index);
            const hasFestivals = cell.special && cell.special.length > 0;

            return (
              <div key={idx}
                onClick={() => setSelectedCell(cell)}
                className={`calendar-cell p-1.5 rounded-lg border text-left flex flex-col justify-between ${
                  isToday ? 'bg-orange-50 border-orange-400 ring-2 ring-orange-300' : 'bg-white border-gray-200 hover:bg-yellow-50'
                }`}>
                {/* Day number & fast / festival badge */}
                <div>
                  <div className="flex justify-between items-start">
                    <span className={`font-bold text-sm ${isToday ? 'text-orange-600' : 'text-gray-800'}`}>
                      {cell.day}
                    </span>
                    {cell.vrat_info?.is_fast_day ? (
                      <span className="text-[10px] bg-green-100 text-green-900 border border-green-300 px-1 rounded font-bold">🌿 व्रत</span>
                    ) : cell.vrat_info?.is_parana_day ? (
                      <span className="text-[10px] bg-yellow-100 text-yellow-900 border border-yellow-300 px-1 rounded font-bold">🌾 पारण</span>
                    ) : hasFestivals ? (
                      <span className="text-xs" title={cell.special.map(s => lang==='hi'?s.hi:s.en).join(', ')}>
                        {cell.special[0].icon || '🌸'}
                      </span>
                    ) : null}
                  </div>

                  {/* Panchak & Gandmool Indicators */}
                  {(cell.panchak?.is_active || cell.gandmool?.is_active) && (
                    <div className="flex gap-1 mt-0.5">
                      {cell.panchak?.is_active && (
                        <span className="text-[9px] bg-yellow-100 text-yellow-900 border border-yellow-300 px-1 rounded font-bold">🌀 पञ्चक</span>
                      )}
                      {cell.gandmool?.is_active && (
                        <span className="text-[9px] bg-purple-100 text-purple-900 border border-purple-300 px-1 rounded font-bold">🌿 मूल</span>
                      )}
                    </div>
                  )}

                  {/* Tithi badge */}
                  <div className="my-0.5">
                    <span className="text-[11px] px-1 py-0.5 rounded font-semibold block truncate"
                          style={{background: bc.bg, color: bc.color, border: `1px solid ${bc.border}`}}>
                      {lang==='hi' ? cell.tithi_hi : cell.tithi_en}
                      {cell.is_kshaya && <span className="ml-1 text-[9px] text-red-700 font-extrabold">(क्षय)</span>}
                      {cell.is_vriddhi && <span className="ml-1 text-[9px] text-blue-700 font-extrabold">(वृद्धि)</span>}
                    </span>
                  </div>
                </div>

                {/* Festival / Vrat name or Nakshatra */}
                <div>
                  {cell.vrat_info?.is_fast_day ? (
                    <div className="text-[10px] font-bold text-green-900 truncate">
                      {cell.vrat_info?.fast_name_hi}
                    </div>
                  ) : hasFestivals ? (
                    <div className="text-[10px] font-semibold text-red-800 truncate">
                      {cell.special[0].hi}
                    </div>
                  ) : (
                    <div className="text-[10px] text-gray-500 truncate">
                      {lang==='hi' ? cell.nak_hi : cell.nak_en}
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>

        {/* Legend */}
        <div className="flex flex-wrap gap-4 mt-4 pt-3 border-t border-gray-200 text-xs text-gray-600">
          <span className="flex items-center gap-1.5">
            <span className="w-3 h-3 rounded" style={{background:'#FFF3CD', border:'1px solid #FFEAA7'}}/>
            <span>{lang==='hi'?'शुक्ल पक्ष तिथि':'Shukla Paksha'}</span>
          </span>
          <span className="flex items-center gap-1.5">
            <span className="w-3 h-3 rounded" style={{background:'#E8EEFF', border:'1px solid #C5CAE9'}}/>
            <span>{lang==='hi'?'कृष्ण पक्ष तिथि':'Krishna Paksha'}</span>
          </span>
          <span className="flex items-center gap-1">
            <span>🌕 पूर्णिमा</span> &bull; <span>🌑 अमावस्या</span> &bull; <span>🌿 एकादशी</span> &bull; <span>🕉️ प्रदोष</span>
          </span>
        </div>
      </div>

      {/* ── POPUP MODAL FOR CLICKED DATE ── */}
      {selectedCell && (
        <div className="fixed inset-0 modal-overlay z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl max-w-lg w-full p-5 shadow-2xl border-2 border-yellow-400 fade-in">
            <div className="flex justify-between items-start border-b border-yellow-200 pb-3 mb-3">
              <div>
                <span className="text-xs font-bold text-orange-600 uppercase tracking-wider">
                  {lang==='hi'?'पञ्चाङ्ग त्वरित विवरण':'Quick Panchang View'}
                </span>
                <h3 className="text-xl font-bold text-red-900 mt-0.5">
                  {selectedCell.date} ({lang==='hi'?selectedCell.vara_hi:selectedCell.vara_en})
                </h3>
              </div>
              <button onClick={() => setSelectedCell(null)}
                className="text-gray-400 hover:text-red-600 font-bold text-xl px-2">
                ✕
              </button>
            </div>

            <div className="space-y-2.5 text-sm">
              <div className="grid grid-cols-2 gap-2">
                <div className="p-2 rounded bg-yellow-50 border border-yellow-200">
                  <div className="text-xs text-gray-500 font-medium flex justify-between items-center">
                    <span>{lang==='hi'?'तिथि':'Tithi'}</span>
                    {selectedCell.is_kshaya && <span className="text-[9px] bg-red-100 text-red-800 font-bold px-1 rounded">क्षय तिथि</span>}
                    {selectedCell.is_vriddhi && <span className="text-[9px] bg-blue-100 text-blue-800 font-bold px-1 rounded">वृद्धि तिथि</span>}
                  </div>
                  <div className="font-bold text-red-800">
                    {lang==='hi'?`${selectedCell.paksha_hi} ${selectedCell.tithi_hi}`:`${selectedCell.paksha_en} ${selectedCell.tithi_en}`}
                  </div>
                  <div className="text-xs text-gray-600">{lang==='hi'?'समाप्ति':'Ends'}: {selectedCell.tithi_ends}</div>
                  {selectedCell.next_tithi && (
                    <div className="text-[10px] text-red-900 mt-1 pt-1 border-t border-yellow-200 font-medium">
                      तदुपरान्त: <strong>{selectedCell.next_tithi.hi}</strong> ({selectedCell.next_tithi.starts} से {selectedCell.next_tithi.ends}) {selectedCell.next_tithi.is_kshaya ? '⚠️ क्षय' : ''}
                    </div>
                  )}
                  {selectedCell.prev_tithi && (
                    <div className="text-[10px] text-gray-600 mt-1 pt-1 border-t border-yellow-200">
                      पूर्व तिथि: <strong>{selectedCell.prev_tithi.hi}</strong> (प्रातः {selectedCell.prev_tithi.ends} तक)
                    </div>
                  )}
                </div>

                <div className="p-2 rounded bg-blue-50 border border-blue-200">
                  <div className="text-xs text-gray-500 font-medium">{lang==='hi'?'नक्षत्र':'Nakshatra'}</div>
                  <div className="font-bold text-blue-900">{lang==='hi'?selectedCell.nak_hi:selectedCell.nak_en}</div>
                </div>

                <div className="p-2 rounded bg-purple-50 border border-purple-200">
                  <div className="text-xs text-gray-500 font-medium">{lang==='hi'?'योग':'Yoga'}</div>
                  <div className="font-bold text-purple-900">{lang==='hi'?selectedCell.yoga_hi:selectedCell.yoga_en}</div>
                </div>

                <div className="p-2 rounded bg-red-50 border border-red-200">
                  <div className="text-xs text-gray-500 font-medium">{lang==='hi'?'दिशाशूल':'Disha Shool'}</div>
                  <div className="font-bold text-red-900">{selectedCell.disha_shool || '—'}</div>
                  {selectedCell.disha_shool_remedy && (
                    <div className="text-[10px] text-gray-600 mt-0.5 truncate">{selectedCell.disha_shool_remedy}</div>
                  )}
                </div>
              </div>

              {/* Tithi Explanation in Modal */}
              {selectedCell.tithi_explanation_hi && (
                <div className="p-2 rounded bg-amber-50 border border-amber-200 text-xs text-amber-950 font-medium leading-relaxed">
                  💡 <strong>{lang==='hi'?'तिथि स्थिति:':'Tithi Note:'}</strong> {selectedCell.tithi_explanation_hi}
                </div>
              )}

              {/* Sun & Moon Timings */}
              <div className="flex flex-wrap justify-between items-center bg-gray-50 p-2.5 rounded border border-gray-200 text-xs">
                <span>🌅 {lang==='hi'?'सूर्योदय':'Sunrise'}: <strong>{selectedCell.sunrise}</strong></span>
                <span>🌇 {lang==='hi'?'सूर्यास्त':'Sunset'}: <strong>{selectedCell.sunset}</strong></span>
                <span>🌝 {lang==='hi'?'चन्द्रोदय':'Moonrise'}: <strong>{selectedCell.moonrise || '—'}</strong></span>
                <span>🧭 {lang==='hi'?'चन्द्र वास':'Chandra'}: <strong>{selectedCell.chandra_nivas || '—'}</strong></span>
              </div>

              {/* Vrat & Fasting Info in Modal */}
              {(selectedCell.vrat_info?.is_fast_day || selectedCell.vrat_info?.is_parana_day) && (
                <div className={`p-2.5 rounded-lg border text-xs ${selectedCell.vrat_info?.is_fast_day ? 'bg-green-50 border-green-300' : 'bg-yellow-50 border-yellow-300'}`}>
                  <div className="flex items-center gap-1.5 font-bold text-sm mb-1 text-gray-900">
                    <span>{selectedCell.vrat_info?.is_fast_day ? '🌿' : '🌾'}</span>
                    <span>
                      {selectedCell.vrat_info?.is_fast_day
                        ? selectedCell.vrat_info?.fast_name_hi
                        : selectedCell.vrat_info?.parana_for_hi}
                    </span>
                  </div>
                  {selectedCell.vrat_info?.rules_hi && (
                    <p className="text-gray-700 mb-1 leading-relaxed">
                      {selectedCell.vrat_info?.rules_hi}
                    </p>
                  )}
                  <div className="flex flex-wrap gap-2 mt-1">
                    {selectedCell.vrat_info?.parana_window && (
                      <div className="bg-white p-1 rounded font-bold text-red-800 border border-yellow-200">
                        ⏱️ पारण: {selectedCell.vrat_info?.parana_window}
                      </div>
                    )}
                    {selectedCell.vrat_info?.chandra_arghya && (
                      <div className="bg-white p-1 rounded font-bold text-purple-900 border border-purple-200">
                        🌝 {selectedCell.vrat_info?.chandra_arghya}
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* Festivals in Modal */}
              {selectedCell.special && selectedCell.special.length > 0 && (
                <div className="bg-orange-50 border border-orange-200 p-2.5 rounded">
                  <div className="font-bold text-xs text-orange-900 mb-1">
                    🎉 {lang==='hi'?'त्यौहार व पर्व:':'Festivals & Occasions:'}
                  </div>
                  {selectedCell.special.map((s, idx) => (
                    <div key={idx} className="text-xs font-semibold text-red-800 flex items-center gap-1.5">
                      <span>{s.icon || '🌸'}</span> <span>{lang==='hi'?s.hi:s.en}</span>
                    </div>
                  ))}
                </div>
              )}

              {/* Panchak & Gandmool in Modal */}
              <div className="grid grid-cols-2 gap-2 text-xs">
                {/* Panchak */}
                <div className={`p-2.5 rounded-lg border ${selectedCell.panchak?.is_active ? 'bg-red-50 border-red-300' : 'bg-gray-50 border-gray-200'}`}>
                  <span className="font-bold block text-gray-900">
                    🌀 {lang==='hi'?'पञ्चक: ':'Panchak: '}
                    <span className={selectedCell.panchak?.is_active ? 'text-red-900 font-extrabold' : 'text-green-800'}>
                      {selectedCell.panchak?.is_active ? selectedCell.panchak.type_hi : (lang==='hi'?'नहीं है (शुभ)':'None')}
                    </span>
                  </span>
                  {selectedCell.panchak?.is_active && (
                    <div className="text-[11px] text-gray-700 mt-1 space-y-0.5">
                      <div>प्रारम्भ: <strong className="font-mono">{selectedCell.panchak.start_time}</strong></div>
                      <div>समाप्ति: <strong className="font-mono text-red-800">{selectedCell.panchak.end_time}</strong></div>
                    </div>
                  )}
                </div>

                {/* Gandmool */}
                <div className={`p-2.5 rounded-lg border ${selectedCell.gandmool?.is_active ? 'bg-purple-50 border-purple-300' : 'bg-gray-50 border-gray-200'}`}>
                  <span className="font-bold block text-gray-900">
                    🌿 {lang==='hi'?'गण्डमूल: ':'Gandmool: '}
                    <span className={selectedCell.gandmool?.is_active ? 'text-purple-900 font-extrabold' : 'text-green-800'}>
                      {selectedCell.gandmool?.is_active ? `${selectedCell.gandmool.nakshatra_hi} (पाद ${selectedCell.gandmool.current_pada})` : (lang==='hi'?'नहीं है (शुभ)':'None')}
                    </span>
                  </span>
                  {selectedCell.gandmool?.is_active && (
                    <div className="text-[11px] text-gray-700 mt-1 space-y-0.5">
                      <div>समाप्ति: <strong className="font-mono text-purple-900">{selectedCell.gandmool.end_time}</strong></div>
                      <div className="text-[10px] text-gray-600 truncate">{selectedCell.gandmool.pada_phal}</div>
                    </div>
                  )}
                </div>
              </div>
            </div>

            <div className="mt-4 pt-3 border-t border-gray-200 flex justify-end gap-2">
              <button onClick={() => setSelectedCell(null)}
                className="px-3 py-1.5 rounded-lg text-xs font-semibold text-gray-600 bg-gray-100 hover:bg-gray-200">
                {lang==='hi'?'बंद करें':'Close'}
              </button>
              <button onClick={() => {
                const d = selectedCell.date;
                setSelectedCell(null);
                onSelectDay(d);
              }}
                className="px-4 py-1.5 rounded-lg text-xs font-bold text-white bg-gradient-to-r from-orange-500 to-red-600 hover:from-orange-600 hover:to-red-700 shadow">
                {lang==='hi'?'पूरा दैनिक पञ्चाङ्ग देखें ➔':'View Full Daily Panchang ➔'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────
// VRATS & FESTIVALS FULL CALENDAR VIEW
// ─────────────────────────────────────────────
function VratsView({ data, lang, year, onSelectDay }) {
  const [activeCategory, setActiveCategory] = useState('ekadashi');
  const [searchTerm, setSearchTerm] = useState('');

  if (!data) return (
    <div className="card p-8 text-center text-gray-500 font-semibold">
      ⏳ {lang==='hi'?'व्रत एवं त्यौहार सूची लोड हो रही है...':'Loading Vrats & Festivals...'}
    </div>
  );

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

  const list = getFilteredList();

  return (
    <div className="fade-in space-y-4">
      {/* ── HEADER CARD ── */}
      <div className="card p-4">
        <div className="flex flex-wrap justify-between items-center gap-3 border-b border-yellow-200 pb-3 mb-3">
          <SectionHeader icon="🌿"
            title={`${year} ${lang==='hi'?'सम्पूर्ण व्रत एवं त्यौहार तालिका':'Complete Vrats & Festivals Calendar'}`}
            sub={lang==='hi'?'एकादशी, प्रदोष, संकष्टी, पूर्णिमा, अमावस्या एवं सभी प्रमुख पर्व':'Ekadashi, Pradosh, Sankashti, Purnima, Amavasya & Festivals'}/>
          <div className="flex items-center gap-2">
            <input type="text" placeholder={lang==='hi'?'व्रत खोजें (उदा. देवउठनी, करवा चौथ)...':'Search Vrat/Festival...'}
              value={searchTerm} onChange={e => setSearchTerm(e.target.value)}
              className="border border-gray-300 rounded-lg px-3 py-1.5 text-xs w-60 focus:ring-2 focus:ring-orange-400"/>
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
          ].map(c => (
            <button key={c.id} onClick={() => setActiveCategory(c.id)}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold transition ${activeCategory === c.id ? 'bg-orange-500 text-white shadow-md' : 'bg-yellow-50 text-yellow-900 border border-yellow-200 hover:bg-yellow-100'}`}>
              {lang==='hi' ? c.labelHi : c.labelEn}
            </button>
          ))}
        </div>

        {/* Content Table */}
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
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// DISHA SHOOL & TRAVEL CALCULATOR VIEW
// ─────────────────────────────────────────────
function TravelView({ currentDate, lang }) {
  const [fromCityIdx, setFromCityIdx] = useState(0); // New Delhi
  const [toCityIdx, setToCityIdx] = useState(3);   // Haridwar
  const [travelDate, setTravelDate] = useState(currentDate);
  const [routeResult, setRouteResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const mapRef = useRef(null);
  const leafletMap = useRef(null);
  const routeLine = useRef(null);
  const markersRef = useRef([]);

  const fromCity = CITIES[fromCityIdx];
  const toCity = CITIES[toCityIdx];

  const calculateRoute = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/travel-route', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          from_lat: fromCity.lat,
          from_lon: fromCity.lon,
          to_lat: toCity.lat,
          to_lon: toCity.lon,
          date: travelDate,
          timezone: fromCity.tz
        })
      });
      const json = await res.json();
      if (json.success) {
        setRouteResult(json.data);
        updateMap(fromCity, toCity);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    calculateRoute();
  }, [fromCityIdx, toCityIdx, travelDate]);

  // Leaflet Map Init & Updates
  useEffect(() => {
    if (!mapRef.current) return;
    if (!leafletMap.current && window.L) {
      leafletMap.current = L.map(mapRef.current).setView([24.0, 78.0], 5);
      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors'
      }).addTo(leafletMap.current);

      // Click to choose destination
      leafletMap.current.on('click', (e) => {
        const { lat, lng } = e.latlng;
        // set as custom destination
        fetch('/api/travel-route', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            from_lat: fromCity.lat,
            from_lon: fromCity.lon,
            to_lat: lat,
            to_lon: lng,
            date: travelDate,
            timezone: fromCity.tz
          })
        }).then(r => r.json()).then(j => {
          if (j.success) {
            setRouteResult(j.data);
            updateMap(fromCity, { name: `${lat.toFixed(2)}, ${lng.toFixed(2)}`, lat, lon: lng });
          }
        });
      });
    }
  }, []);

  const updateMap = (from, to) => {
    if (!leafletMap.current || !window.L) return;
    const map = leafletMap.current;

    // Clear old markers & line
    markersRef.current.forEach(m => map.removeLayer(m));
    markersRef.current = [];
    if (routeLine.current) map.removeLayer(routeLine.current);

    const m1 = L.marker([from.lat, from.lon]).addTo(map).bindPopup(`<b>प्रस्थान:</b> ${from.name}`).openPopup();
    const m2 = L.marker([to.lat, to.lon]).addTo(map).bindPopup(`<b>गंतव्य:</b> ${to.name}`);
    markersRef.current = [m1, m2];

    routeLine.current = L.polyline([
      [from.lat, from.lon],
      [to.lat, to.lon]
    ], { color: '#B22222', weight: 4, dashArray: '6, 8' }).addTo(map);

    map.fitBounds([
      [from.lat, from.lon],
      [to.lat, to.lon]
    ], { padding: [40, 40] });
  };

  return (
    <div className="fade-in space-y-4">
      {/* ── DISHA SHOOL STANDARD RULES CARD ── */}
      <div className="card p-4 border-l-4 border-orange-500">
        <SectionHeader icon="🧭"
          title={lang==='hi'?"वैदिक दिशाशूल नियम एवं परिहार":"Vedic Disha Shool Guide & Remedies"}
          sub={lang==='hi'?"वार अनुसार यात्रा की वर्जित दिशा एवं शास्त्रसम्मत उपाय":"Day-wise Forbidden Travel Directions and Remedies"}/>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-2 text-xs mb-3">
          {[
            { day: "रविवार (Sunday)", dir: "पश्चिम (West)", remedy: "घी, दलिया या पान खाकर निकलें" },
            { day: "सोमवार (Monday)", dir: "पूर्व (East)", remedy: "दर्पण देखकर या दूध पीकर निकलें" },
            { day: "मंगलवार (Tuesday)", dir: "उत्तर (North)", remedy: "गुड़ खाकर यात्रा करें" },
            { day: "बुधवार (Wednesday)", dir: "उत्तर (North)", remedy: "तिल या धनिया खाकर निकलें" },
            { day: "गुरुवार (Thursday)", dir: "दक्षिण (South)", remedy: "दही या जीरा खाकर यात्रा करें" },
            { day: "शुक्रवार (Friday)", dir: "पश्चिम (West)", remedy: "दही या जौ खाकर यात्रा करें" },
            { day: "शनिवार (Saturday)", dir: "पूर्व (East)", remedy: "अदरक या उड़द की दाल खाकर निकलें" },
          ].map((item, i) => (
            <div key={i} className="p-2 rounded bg-yellow-50 border border-yellow-200">
              <div className="font-bold text-gray-800">{item.day}</div>
              <div className="text-red-700 font-semibold mt-0.5">दिशाशूल: {item.dir}</div>
              <div className="text-gray-600 mt-0.5 text-[11px]">{item.remedy}</div>
            </div>
          ))}
        </div>

        <div className="p-2.5 rounded bg-blue-50 border border-blue-200 text-xs text-blue-900 leading-relaxed">
          <strong>📜 चन्द्र निवास यात्रा नियम:</strong> सम्मुख चन्द्रमा धन-धान्य लावे, दाहिना चन्द्रमा कार्य सिद्ध करावे।
          पृष्ठ चन्द्रमा कष्टकारी होता है तथा वाम (उलटा) चन्द्रमा हानि करावे।
        </div>
      </div>

      {/* ── LIVE INTERACTIVE TRAVEL ROUTE CALCULATOR ── */}
      <div className="card p-4">
        <SectionHeader icon="🗺️"
          title={lang==='hi'?"कहाँ से कहाँ जा रहे हैं? (दिशाशूल व यात्रा कैलकुलेटर)":"Live Travel Route & Disha Shool Checker"}
          sub={lang==='hi'?"प्रस्थान व गंतव्य चुनकर अथवा मैप पर क्लिक करके दिशाशूल जांचें":"Select Origin & Destination or click on the map to evaluate travel safety"}/>

        {/* Inputs */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3 mb-4">
          <div>
            <label className="text-xs font-semibold text-gray-600 block mb-1">
              📍 {lang==='hi'?'प्रस्थान स्थान (From):':'Origin (From):'}
            </label>
            <select className="w-full border border-gray-300 rounded-lg p-2 text-sm focus:ring-2 focus:ring-orange-400"
              value={fromCityIdx} onChange={e => setFromCityIdx(parseInt(e.target.value))}>
              {CITIES.map((c, i) => (
                <option key={i} value={i}>{c.name}</option>
              ))}
            </select>
          </div>

          <div>
            <label className="text-xs font-semibold text-gray-600 block mb-1">
              🎯 {lang==='hi'?'गंतव्य स्थान (To):':'Destination (To):'}
            </label>
            <select className="w-full border border-gray-300 rounded-lg p-2 text-sm focus:ring-2 focus:ring-orange-400"
              value={toCityIdx} onChange={e => setToCityIdx(parseInt(e.target.value))}>
              {CITIES.map((c, i) => (
                <option key={i} value={i}>{c.name}</option>
              ))}
            </select>
          </div>

          <div>
            <label className="text-xs font-semibold text-gray-600 block mb-1">
              📅 {lang==='hi'?'यात्रा की तारीख (Date):':'Travel Date:'}
            </label>
            <input type="date" value={travelDate} onChange={e => setTravelDate(e.target.value)}
              className="w-full border border-gray-300 rounded-lg p-2 text-sm focus:ring-2 focus:ring-orange-400"/>
          </div>
        </div>

        {/* Results Banner */}
        {routeResult && (
          <div className={`p-4 rounded-xl border mb-4 ${
            routeResult.is_dishashool_conflict
              ? 'bg-red-50 border-red-300 text-red-950'
              : 'bg-green-50 border-green-300 text-green-950'
          }`}>
            <div className="flex items-start gap-3">
              <span className="text-3xl">{routeResult.is_dishashool_conflict ? '⚠️' : '✅'}</span>
              <div className="space-y-1">
                <h4 className="font-bold text-base">
                  {routeResult.is_dishashool_conflict
                    ? (lang==='hi'?`चेतावनी: आज ${routeResult.dishashool_direction_hi} दिशा में दिशाशूल है!`:`Warning: Disha Shool is in ${routeResult.dishashool_direction_en} today!`)
                    : (lang==='hi'?'शुभ यात्रा: आपकी यात्रा दिशाशूल से पूर्णतः सुरक्षित है!':'Safe Journey: Travel direction is clear of Disha Shool!')}
                </h4>

                <div className="text-sm font-medium flex flex-wrap gap-x-4 gap-y-1">
                  <span>🚗 <strong>दूरी / Distance:</strong> {routeResult.distance_km} km</span>
                  <span>🧭 <strong>यात्रा दिशा / Compass:</strong> {lang==='hi'?routeResult.direction_hi:routeResult.direction_en} ({routeResult.bearing_deg}°)</span>
                  <span>🌙 <strong>चन्द्र वास:</strong> {lang==='hi'?routeResult.chandra_nivas_hi:routeResult.chandra_nivas_en} दिशा</span>
                </div>

                {routeResult.is_dishashool_conflict && (
                  <div className="mt-2 bg-white bg-opacity-80 p-2.5 rounded-lg border border-red-200 text-xs font-semibold text-red-900">
                    🛡️ <strong>आवश्यक परिहार (शास्त्रसम्मत उपाय):</strong> {lang==='hi'?routeResult.remedy_hi:routeResult.remedy_en}
                  </div>
                )}

                <div className="text-xs text-gray-600 mt-1">
                  ⏰ आज का राहु काल: <strong>{routeResult.rahu_kaal?.start} – {routeResult.rahu_kaal?.end}</strong> (इस समय यात्रा प्रारम्भ न करें)।
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Interactive Map */}
        <div>
          <div className="text-xs font-semibold text-gray-500 mb-1.5 flex justify-between">
            <span>🗺️ इंटरेक्टिव रूट मैप (मैप पर कहीं भी क्लिक करके गंतव्य बदलें):</span>
            <span>📍 {fromCity.name} ➔ {toCity.name}</span>
          </div>
          <div id="travel-map" ref={mapRef}/>
        </div>
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// YEARLY PATRA VIEW
// ─────────────────────────────────────────────
function YearlyView({ data, lang, year }) {
  const [filterSpecial, setFilterSpecial] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');

  if (!data || !data.days) return null;

  let filtered = data.days;
  if (filterSpecial) {
    filtered = filtered.filter(d => d.special && d.special.length > 0);
  }
  if (searchTerm) {
    const q = searchTerm.toLowerCase();
    filtered = filtered.filter(d =>
      d.date.includes(q) ||
      (d.tithi_en && d.tithi_en.toLowerCase().includes(q)) ||
      (d.tithi_hi && d.tithi_hi.includes(q)) ||
      (d.nak_en && d.nak_en.toLowerCase().includes(q)) ||
      (d.special && d.special.some(s => s.en.toLowerCase().includes(q) || s.hi.includes(q)))
    );
  }

  const exportCSV = () => {
    let csv = "\uFEFF"; // UTF-8 BOM
    csv += "Date,Day,Paksha,Tithi,Tithi_Ends,Nakshatra,Yoga,Karana,Sunrise,Sunset,Disha_Shool,Festivals\n";
    filtered.forEach(d => {
      const fests = d.special ? d.special.map(s => s.en).join('; ') : '';
      csv += `"${d.date}","${d.vara_en}","${d.paksha_en}","${d.tithi_en}","${d.tithi_ends}","${d.nak_en}","${d.yoga_en}","${d.karana_en}","${d.sunrise}","${d.sunset}","${d.disha_shool}","${fests}"\n`;
    });
    const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `Panchang_${year}.csv`;
    a.click();
  };

  return (
    <div className="fade-in space-y-4">
      <div className="card p-4">
        <div className="flex flex-wrap justify-between items-center mb-3 pb-2 border-b border-yellow-200 gap-2 no-print">
          <SectionHeader icon="📜"
            title={`${year} ${lang==='hi'?'वार्षिक पत्रा एवं सारिणी':'Yearly Panchang Table'}`}
            sub={lang==='hi'?"365 दिनों की विस्तृत वैदिक पत्रा":"Complete 365-day Ephemeris & Patra"}/>
          <div className="flex flex-wrap gap-2">
            <input type="text" placeholder={lang==='hi'?"खोजें (त्यौहार, तिथि, आदि)...":"Search festivals, tithi..."}
              value={searchTerm} onChange={e => setSearchTerm(e.target.value)}
              className="border border-gray-300 rounded-lg px-2.5 py-1 text-xs"/>
            <button onClick={() => setFilterSpecial(!filterSpecial)}
              className={`px-3 py-1 text-xs font-bold rounded-lg border transition ${filterSpecial ? 'bg-orange-500 text-white border-orange-600' : 'bg-yellow-50 text-yellow-800 border-yellow-300'}`}>
              🎉 {lang==='hi'?'केवल त्यौहार':'Festivals Only'}
            </button>
            <button onClick={exportCSV}
              className="bg-green-600 hover:bg-green-700 text-white px-3 py-1 rounded-lg text-xs font-bold shadow">
              📥 Export CSV / Excel
            </button>
            <button onClick={() => window.print()}
              className="bg-gray-700 hover:bg-gray-800 text-white px-3 py-1 rounded-lg text-xs font-bold shadow">
              🖨️ Print
            </button>
          </div>
        </div>

        <div className="overflow-x-auto text-xs">
          <table className="min-w-full divide-y divide-gray-200 border">
            <thead className="bg-orange-500 text-white">
              <tr>
                <th className="p-2 text-left">दिनांक (Date)</th>
                <th className="p-2 text-left">वार (Day)</th>
                <th className="p-2 text-left">पक्ष (Paksha)</th>
                <th className="p-2 text-left">तिथि (Tithi)</th>
                <th className="p-2 text-left">समाप्ति (Ends)</th>
                <th className="p-2 text-left">नक्षत्र (Nakshatra)</th>
                <th className="p-2 text-left">दिशाशूल</th>
                <th className="p-2 text-left">सूर्योदय/अस्त</th>
                <th className="p-2 text-left">त्यौहार व व्रत (Festivals)</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100 font-medium">
              {filtered.map((d, i) => (
                <tr key={i} className={i % 2 === 0 ? 'bg-white hover:bg-yellow-50' : 'bg-gray-50 hover:bg-yellow-50'}>
                  <td className="p-2 font-mono font-semibold">{d.date}</td>
                  <td className="p-2">{lang==='hi'?d.vara_hi:d.vara_en}</td>
                  <td className="p-2">{lang==='hi'?d.paksha_hi:d.paksha_en}</td>
                  <td className="p-2 font-bold" style={{color:'#8B0000'}}>{lang==='hi'?d.tithi_hi:d.tithi_en}</td>
                  <td className="p-2 font-mono text-gray-600">{d.tithi_ends}</td>
                  <td className="p-2">{lang==='hi'?d.nak_hi:d.nak_en}</td>
                  <td className="p-2 text-red-700">{d.disha_shool}</td>
                  <td className="p-2 font-mono">{d.sunrise} / {d.sunset}</td>
                  <td className="p-2">
                    {d.special && d.special.map((s, idx) => (
                      <span key={idx} className="inline-block bg-yellow-100 text-yellow-900 px-1.5 py-0.5 rounded mr-1 text-[11px] font-semibold">
                        {s.icon} {lang==='hi'?s.hi:s.en}
                      </span>
                    ))}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// MAIN APP COMPONENT
// ─────────────────────────────────────────────
function App() {
  const [tab, setTab] = useState('daily'); // 'daily' | 'monthly' | 'travel' | 'yearly'
  const [lang, setLang] = useState('hi');   // 'hi' | 'en'
  const [cityIdx, setCityIdx] = useState(0); // New Delhi
  const [customLat, setCustomLat] = useState(28.6139);
  const [customLon, setCustomLon] = useState(77.2090);
  const [customTz, setCustomTz] = useState('Asia/Kolkata');
  const [isCustomLoc, setIsCustomLoc] = useState(false);

  const [date, setDate] = useState(() => {
    const now = new Date();
    return now.toISOString().split('T')[0];
  });
  const [monthYear, setMonthYear] = useState(() => {
    const now = new Date();
    return { year: now.getFullYear(), month: now.getMonth() + 1 };
  });

  const [dailyData, setDailyData] = useState(null);
  const [monthlyData, setMonthlyData] = useState(null);
  const [yearlyData, setYearlyData] = useState(null);
  const [vratsData, setVratsData] = useState(null);
  const [loading, setLoading] = useState(false);

  const activeLat = isCustomLoc ? customLat : CITIES[cityIdx].lat;
  const activeLon = isCustomLoc ? customLon : CITIES[cityIdx].lon;
  const activeTz  = isCustomLoc ? customTz : CITIES[cityIdx].tz;
  const cityName  = isCustomLoc ? "Custom Location" : CITIES[cityIdx].name;

  // Fetch Daily Data
  const loadDaily = async (targetDate = date) => {
    setLoading(true);
    try {
      const res = await fetch('/api/panchang', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          date: targetDate,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setDailyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  // Fetch Monthly Data
  const loadMonthly = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/monthly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          month: monthYear.month,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setMonthlyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  // Fetch Vrats Calendar Data
  const loadVrats = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/vrats-calendar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setVratsData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  // Fetch Yearly Data
  const loadYearly = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/yearly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setYearlyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (tab === 'daily') loadDaily(date);
    else if (tab === 'monthly') loadMonthly();
    else if (tab === 'vrats') loadVrats();
    else if (tab === 'yearly') loadYearly();
  }, [tab, cityIdx, isCustomLoc, customLat, customLon, customTz, monthYear.year]);

  const handleSelectDayFromMonthly = (selectedDateStr) => {
    setDate(selectedDateStr);
    setTab('daily');
    loadDaily(selectedDateStr);
  };

  return (
    <div className="max-w-6xl mx-auto px-4 py-6 space-y-4">
      {/* ── TOP NAV BAR ── */}
      <div className="card p-3 flex flex-wrap justify-between items-center gap-3">
        {/* Logo */}
        <div className="flex items-center gap-2">
          <span className="text-3xl">🕉️</span>
          <div>
            <h1 className="font-extrabold text-lg text-red-900 leading-tight">
              {lang==='hi'?'दृक पञ्चाङ्ग एवं वैदिक पत्रा':'Drik Panchang & Vedic Patra'}
            </h1>
            <p className="text-[11px] text-gray-500">
              Chitrapaksha (Lahiri) Ayanamsha &bull; Drik Ganita
            </p>
          </div>
        </div>

        {/* Tab Buttons */}
        <div className="flex flex-wrap gap-1.5">
          <button onClick={() => setTab('daily')} className={`btn-tab ${tab==='daily'?'active':''}`}>
            📅 {lang==='hi'?'दैनिक पञ्चाङ्ग':'Daily Panchang'}
          </button>
          <button onClick={() => setTab('monthly')} className={`btn-tab ${tab==='monthly'?'active':''}`}>
            📆 {lang==='hi'?'मासिक कैलेंडर':'Monthly Calendar'}
          </button>
          <button onClick={() => setTab('vrats')} className={`btn-tab ${tab==='vrats'?'active':''}`}>
            🌿 {lang==='hi'?'व्रत एवं त्यौहार':'Vrats & Festivals'}
          </button>
          <button onClick={() => setTab('travel')} className={`btn-tab ${tab==='travel'?'active':''}`}>
            🧭 {lang==='hi'?'दिशाशूल व यात्रा':'Disha Shool & Travel'}
          </button>
          <button onClick={() => setTab('yearly')} className={`btn-tab ${tab==='yearly'?'active':''}`}>
            📜 {lang==='hi'?'वार्षिक पत्रा':'Yearly Patra'}
          </button>
        </div>

        {/* Language Toggle */}
        <div className="flex bg-gray-100 p-1 rounded-xl border border-gray-200">
          <button onClick={() => setLang('en')}
            className={`px-2.5 py-1 text-xs font-bold rounded-lg transition ${lang==='en'?'bg-white text-orange-600 shadow':'text-gray-500'}`}>
            EN
          </button>
          <button onClick={() => setLang('hi')}
            className={`px-2.5 py-1 text-xs font-bold rounded-lg transition ${lang==='hi'?'bg-white text-orange-600 shadow':'text-gray-500'}`}>
            हिन्दी
          </button>
        </div>
      </div>

      {/* ── CONTROLS ROW (LOCATION & DATE) ── */}
      <div className="card p-4 grid grid-cols-1 md:grid-cols-3 gap-3 items-end">
        {/* City / Location */}
        <div>
          <div className="flex justify-between items-center mb-1">
            <label className="text-xs font-bold text-gray-700">
              📍 {lang==='hi'?'स्थान (Location):':'Location:'}
            </label>
            <button onClick={() => setIsCustomLoc(!isCustomLoc)}
              className="text-[11px] text-orange-600 hover:underline font-semibold">
              {isCustomLoc ? (lang==='hi'?'शहर सूची चुनें':'Use Cities List') : (lang==='hi'?'कस्टम Lat/Lon':'Custom GPS')}
            </button>
          </div>
          {!isCustomLoc ? (
            <select className="w-full border border-gray-300 rounded-lg p-2 text-sm focus:ring-2 focus:ring-orange-400"
              value={cityIdx} onChange={e => setCityIdx(parseInt(e.target.value))}>
              {CITIES.map((c, i) => (
                <option key={i} value={i}>{c.name}</option>
              ))}
            </select>
          ) : (
            <div className="flex gap-1.5">
              <input type="number" step="0.0001" placeholder="Lat" value={customLat}
                onChange={e => setCustomLat(parseFloat(e.target.value)||0)}
                className="w-1/3 border p-1.5 text-xs rounded"/>
              <input type="number" step="0.0001" placeholder="Lon" value={customLon}
                onChange={e => setCustomLon(parseFloat(e.target.value)||0)}
                className="w-1/3 border p-1.5 text-xs rounded"/>
              <input type="text" placeholder="Timezone" value={customTz}
                onChange={e => setCustomTz(e.target.value)}
                className="w-1/3 border p-1.5 text-xs rounded"/>
            </div>
          )}
        </div>

        {/* Date Selector depending on Mode */}
        {tab === 'daily' && (
          <div>
            <label className="text-xs font-bold text-gray-700 block mb-1">
              📅 {lang==='hi'?'दिनांक चुनें (Date):':'Select Date:'}
            </label>
            <input type="date" value={date} onChange={e => setDate(e.target.value)}
              className="w-full border border-gray-300 rounded-lg p-2 text-sm focus:ring-2 focus:ring-orange-400"/>
          </div>
        )}

        {(tab === 'monthly' || tab === 'yearly' || tab === 'vrats') && (
          <div className="flex gap-2">
            {tab === 'monthly' && (
              <div className="w-1/2">
                <label className="text-xs font-bold text-gray-700 block mb-1">
                  {lang==='hi'?'माह (Month):':'Month:'}
                </label>
                <select value={monthYear.month}
                  onChange={e => setMonthYear({ ...monthYear, month: parseInt(e.target.value) })}
                  className="w-full border border-gray-300 rounded-lg p-2 text-sm">
                  {MONTH_NAMES.map((m, i) => (
                    <option key={i} value={i+1}>{lang==='hi'?MONTH_NAMES_HI[i]:m}</option>
                  ))}
                </select>
              </div>
            )}
            <div className={tab === 'monthly' ? 'w-1/2' : 'w-full'}>
              <label className="text-xs font-bold text-gray-700 block mb-1">
                {lang==='hi'?'वर्ष (Year):':'Year:'}
              </label>
              <input type="number" value={monthYear.year}
                onChange={e => setMonthYear({ ...monthYear, year: parseInt(e.target.value)||2026 })}
                className="w-full border border-gray-300 rounded-lg p-2 text-sm"/>
            </div>
          </div>
        )}

        {/* Submit / Refresh Button */}
        <div>
          <button
            onClick={() => {
              if (tab === 'daily') loadDaily(date);
              else if (tab === 'monthly') loadMonthly();
              else if (tab === 'vrats') loadVrats();
              else if (tab === 'yearly') loadYearly();
            }}
            disabled={loading}
            className="w-full bg-gradient-to-r from-orange-500 to-red-600 hover:from-orange-600 hover:to-red-700 text-white font-bold p-2.5 rounded-lg shadow transition flex items-center justify-center gap-2">
            {loading ? (
              <span>⏳ {lang==='hi'?'गणना जारी है...':'Computing...'}</span>
            ) : (
              <span>🔍 {lang==='hi'?'पञ्चाङ्ग गणना करें (Compute)':'Compute Panchang'}</span>
            )}
          </button>
        </div>
      </div>

      {/* ── TAB CONTENT ── */}
      {tab === 'daily' && (
        <DailyView data={dailyData} lang={lang} city={cityName}
          onNavigateToTravel={() => setTab('travel')}/>
      )}

      {tab === 'monthly' && (
        <MonthlyView data={monthlyData} lang={lang}
          year={monthYear.year} month={monthYear.month}
          onSelectDay={handleSelectDayFromMonthly}/>
      )}

      {tab === 'vrats' && (
        <VratsView data={vratsData} lang={lang} year={monthYear.year}
          onSelectDay={handleSelectDayFromMonthly}/>
      )}

      {tab === 'travel' && (
        <TravelView currentDate={date} lang={lang}/>
      )}

      {tab === 'yearly' && (
        <YearlyView data={yearlyData} lang={lang} year={monthYear.year}/>
      )}
    </div>
  );
}

ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
