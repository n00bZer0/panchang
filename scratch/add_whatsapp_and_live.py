# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# ── 1. In DailyView: Add helper functions isTimeInRange and shareOnWhatsApp ──
daily_func_start = "function DailyView({ data, lang, city, onNavigateToTravel }) {"

daily_helpers = '''function DailyView({ data, lang, city, onNavigateToTravel }) {
  const [choghadiyaTab, setChoghadiyaTab] = useState('day');
  const [copiedToast, setCopiedToast] = useState(false);

  const isTimeInRange = (startStr, endStr) => {
    if (!startStr || !endStr || startStr === '—' || endStr === '—') return false;
    try {
      const now = new Date();
      const nowMins = now.getHours() * 60 + now.getMinutes();
      const [sh, sm] = startStr.split(':').map(Number);
      const [eh, em] = endStr.split(':').map(Number);
      const startMins = sh * 60 + sm;
      let endMins = eh * 60 + em;
      if (endMins < startMins) endMins += 24 * 60; // Crosses midnight
      let adjustedNow = nowMins;
      if (adjustedNow < startMins && endMins >= 24 * 60) adjustedNow += 24 * 60;
      return adjustedNow >= startMins && adjustedNow < endMins;
    } catch(e) {
      return false;
    }
  };'''

if daily_func_start in content:
    # replace first occurrence (the function definition of DailyView)
    idx = content.find(daily_func_start)
    idx_end = content.find("const [choghadiyaTab, setChoghadiyaTab] = useState('day');", idx)
    idx_end_line = content.find("\n", idx_end) + 1
    content = content[:idx] + daily_helpers + content[idx_end_line:]
    print("1. Added isTimeInRange and copiedToast state to DailyView")
else:
    print("1. DailyView func start not found")

# ── 2. Add shareOnWhatsApp function inside DailyView ──
header_date_target = "  const specialDays = d.special_days || [];"

share_func = '''  const specialDays = d.special_days || [];

  const handleShareWhatsApp = () => {
    const festName = specialDays && specialDays.length > 0 ? specialDays.map(s => s.hi).join(', ') : (d.vrat_info?.fast_name_hi || '');
    const festLine = festName ? `\\n🎉 *आज का मुख्य पर्व / व्रत:* ${festName}` : '';
    
    const text = `🕉️ *श्री सनातन दृक पञ्चाङ्ग* 🕉️\\n📍 *स्थान:* ${city}\\n📅 *दिनांक:* ${headerDate} (${d.vara?.hi})\\n🌾 *संवत्:* विक्रम संवत् ${d.samvat?.vikram} | शक ${d.samvat?.shaka}\\n🌙 *तिथि:* ${d.tithi?.paksha_hi} पक्ष ${d.tithi?.hi} (समाप्ति: ${d.tithi?.ends})\\n⭐ *नक्षत्र:* ${d.nakshatra?.hi} (पाद ${d.nakshatra?.pada}) (समाप्ति: ${d.nakshatra?.ends})\\n🔮 *योग:* ${d.yoga?.hi} | ⚖️ *करण:* ${d.karana?.hi}\\n☀️ *सूर्य राशि:* ${d.sun?.rashi_hi} | 🌕 *चन्द्र राशि:* ${d.moon?.rashi_hi}\\n🌅 *सूर्योदय:* ${d.timings?.sunrise} | 🌇 *सूर्यास्त:* ${d.timings?.sunset}\\n✨ *अभिजित मुहूर्त:* ${d.muhurats?.auspicious?.abhijit?.start || '—'} – ${d.muhurats?.auspicious?.abhijit?.end || '—'}\\n⚠️ *राहु काल:* ${d.muhurats?.inauspicious?.rahu?.start || '—'} – ${d.muhurats?.inauspicious?.rahu?.end || '—'} (वर्जित)\\n🧭 *दिशाशूल:* ${d.disha_shool?.direction_hi} (उपाय: ${d.disha_shool?.remedy_hi})${festLine}\\n\\n🌸 *आपका आज का दिन मंगलमय एवं शुभ हो!* 🌸\\n🔗 *सनातन दृक पञ्चाङ्ग:* http://127.0.0.1:5000/`;

    if (navigator.clipboard) {
      navigator.clipboard.writeText(text);
      setCopiedToast(true);
      setTimeout(() => setCopiedToast(false), 3000);
    }
    const url = `https://api.whatsapp.com/send?text=${encodeURIComponent(text)}`;
    window.open(url, '_blank');
  };

  const isRahuActive = isTimeInRange(d.muhurats?.inauspicious?.rahu?.start, d.muhurats?.inauspicious?.rahu?.end);
  const isAbhijitActive = isTimeInRange(d.muhurats?.auspicious?.abhijit?.start, d.muhurats?.auspicious?.abhijit?.end);'''

if header_date_target in content:
    content = content.replace(header_date_target, share_func, 1)
    print("2. Added handleShareWhatsApp and live indicators to DailyView")
else:
    print("2. header_date_target not found")

# ── 3. Add WhatsApp Share Button in Main Header Card ──
header_btn_target = '''              <div className="bg-black/25 backdrop-blur-md px-3 py-1 rounded-full text-xs font-medium text-amber-100/90 border border-white/15 flex items-center gap-1.5">
                <span>📍</span>
                <span>{d.location?.lat?.toFixed(4)}°, {d.location?.lon?.toFixed(4)}°</span>
                <span className="opacity-60">|</span>
                <span>{d.location?.timezone}</span>
              </div>'''

header_btn_replacement = '''              <div className="bg-black/25 backdrop-blur-md px-3 py-1 rounded-full text-xs font-medium text-amber-100/90 border border-white/15 flex items-center gap-1.5">
                <span>📍</span>
                <span>{d.location?.lat?.toFixed(4)}°, {d.location?.lon?.toFixed(4)}°</span>
                <span className="opacity-60">|</span>
                <span>{d.location?.timezone}</span>
              </div>

              {/* WhatsApp Share Button */}
              <button
                onClick={handleShareWhatsApp}
                className="bg-emerald-600 hover:bg-emerald-500 text-white font-bold px-3.5 py-1.5 rounded-xl shadow-md border border-emerald-400 text-xs flex items-center gap-1.5 transition cursor-pointer active:scale-95">
                <span className="text-base">📲</span>
                <span>{lang==='hi'?'व्हाट्सएप पर शेयर करें':'Share on WhatsApp'}</span>
                {copiedToast && <span className="text-[10px] bg-white text-emerald-900 px-1.5 py-0.5 rounded font-black ml-1">✓ कॉपी हुआ</span>}
              </button>'''

if header_btn_target in content:
    content = content.replace(header_btn_target, header_btn_replacement, 1)
    print("3. Added WhatsApp Share button in header card")
else:
    print("3. header_btn_target not found")

# ── 4. Add Live Active Alert Banners (Rahu Kaal & Abhijit) right above Timeline ──
timeline_target = '''      {/* ── 🕒 DRIK PANCHANG 24-HOUR VISUAL TIMELINE BAR ── */}'''

timeline_replacement = '''      {/* ── 🔴 LIVE ACTIVE ALERTS (RAHU KAAL & ABHIJIT) ── */}
      {isRahuActive && (
        <div className="bg-red-600 text-white p-3 rounded-xl shadow-lg border-2 border-red-300 flex items-center justify-between gap-3 animate-pulse">
          <div className="flex items-center gap-2.5">
            <span className="text-2xl">⚠️</span>
            <div>
              <div className="font-black text-sm">
                {lang==='hi'?'वर्तमान में राहु काल जारी है (त्याज्य काल)':'Rahu Kaal is Currently Active (Inauspicious)'}
              </div>
              <div className="text-xs opacity-95">
                {lang==='hi'?`समय: ${d.muhurats?.inauspicious?.rahu?.start} से ${d.muhurats?.inauspicious?.rahu?.end} तक। इस समय कोई भी नवीन शुभ कार्य प्रारम्भ न करें।`:`Period: ${d.muhurats?.inauspicious?.rahu?.start} to ${d.muhurats?.inauspicious?.rahu?.end}. Avoid auspicious activities.`}
              </div>
            </div>
          </div>
          <span className="bg-white text-red-700 text-xs font-black px-3 py-1 rounded-full shrink-0 shadow-sm">
            {lang==='hi'?'अशुभ समय':'Inauspicious'}
          </span>
        </div>
      )}

      {isAbhijitActive && (
        <div className="bg-emerald-600 text-white p-3 rounded-xl shadow-lg border-2 border-emerald-300 flex items-center justify-between gap-3 animate-pulse">
          <div className="flex items-center gap-2.5">
            <span className="text-2xl">✨</span>
            <div>
              <div className="font-black text-sm">
                {lang==='hi'?'वर्तमान में अभिजित मुहूर्त सक्रिय है! (सर्वोत्तम समय)':'Abhijit Muhurat is Currently Active! (Best Auspicious Time)'}
              </div>
              <div className="text-xs opacity-95">
                {lang==='hi'?`समय: ${d.muhurats?.auspicious?.abhijit?.start} से ${d.muhurats?.auspicious?.abhijit?.end} तक। समस्त शुभ कार्यों, व्यापार, यात्रा व पूजन हेतु सर्वश्रेष्ठ फलदायी।`:`Period: ${d.muhurats?.auspicious?.abhijit?.start} to ${d.muhurats?.auspicious?.abhijit?.end}. Most auspicious time for all beginnings.`}
              </div>
            </div>
          </div>
          <span className="bg-amber-300 text-amber-950 text-xs font-black px-3 py-1 rounded-full shrink-0 shadow-sm">
            {lang==='hi'?'सर्वश्रेष्ठ मुहूर्त':'Auspicious'}
          </span>
        </div>
      )}

      {/* ── 🕒 DRIK PANCHANG 24-HOUR VISUAL TIMELINE BAR ── */}'''

if timeline_target in content:
    content = content.replace(timeline_target, timeline_replacement, 1)
    print("4. Added Live Active Alert Banners")
else:
    print("4. timeline_target not found")

# ── 5. Add Live Active Badge to Choghadiya Slots ──
choghadiya_slot_target = '''            return (
              <div key={i} className={`p-2.5 rounded-lg border ${bgClass} flex flex-col justify-between shadow-sm`}>
                <div className="flex justify-between items-start">
                  <span className="font-bold text-base">{lang==='hi'?slot.name_hi:slot.name_en}</span>
                  <span className={`text-[10px] font-bold px-1.5 py-0.5 rounded ${badgeBg}`}>
                    {slot.badge === 'shubh' ? 'शुभ' : slot.badge === 'char' ? 'चर' : 'अशुभ'}
                  </span>
                </div>'''

choghadiya_slot_replacement = '''            const isActiveSlot = isTimeInRange(slot.start, slot.end);
            return (
              <div key={i} className={`p-2.5 rounded-lg border ${bgClass} flex flex-col justify-between transition relative ${
                isActiveSlot
                  ? 'ring-3 ring-emerald-500 shadow-md scale-102 bg-emerald-50/80 border-emerald-400 font-bold'
                  : 'shadow-sm'
              }`}>
                <div className="flex justify-between items-start">
                  <span className="font-bold text-base flex items-center gap-1">
                    {lang==='hi'?slot.name_hi:slot.name_en}
                    {isActiveSlot && <span className="inline-block w-2 h-2 rounded-full bg-emerald-600 animate-ping"/>}
                  </span>
                  <div className="flex flex-col items-end gap-0.5">
                    <span className={`text-[10px] font-bold px-1.5 py-0.5 rounded ${badgeBg}`}>
                      {slot.badge === 'shubh' ? 'शुभ' : slot.badge === 'char' ? 'चर' : 'अशुभ'}
                    </span>
                    {isActiveSlot && (
                      <span className="text-[9px] bg-emerald-600 text-white px-1.5 py-0.2 rounded-full font-black animate-pulse">
                        {lang==='hi'?'वर्तमान में सक्रिय':'Active Now'}
                      </span>
                    )}
                  </div>
                </div>'''

if choghadiya_slot_target in content:
    content = content.replace(choghadiya_slot_target, choghadiya_slot_replacement, 1)
    print("5. Added Live Active Badge to Choghadiya slots")
else:
    print("5. choghadiya_slot_target not found")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("WhatsApp Share & Live Active indicators added successfully!")
