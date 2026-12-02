# -*- coding: utf-8 -*-
with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert SankalpaCard after Main Header card
target_header = """          <div>
            <span className="text-gray-500 font-medium">JD: </span>
            <strong className="text-gray-700">{d.jd}</strong>
          </div>
        </div>
      </div>"""

replacement_header = """          <div>
            <span className="text-gray-500 font-medium">JD: </span>
            <strong className="text-gray-700">{d.jd}</strong>
          </div>
        </div>
      </div>

      {/* ── 🪷 DAILY VEDIC SANKALPA MANTRA ── */}
      <SankalpaCard sankalpa={d.sankalpa} lang={lang} />"""

if target_header in content:
    content = content.replace(target_header, replacement_header, 1)
    print("✓ Successfully inserted SankalpaCard")
else:
    print("✗ target_header not found!")

# 2. Replace simple Bhadra Status with BhadraDetailedCard
target_bhadra = """          {/* Bhadra Status */}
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
          </div>"""

replacement_bhadra = """          {/* ── 🛡️ DETAILED BHADRA ANALYSIS & THREE LOKAS ── */}
          <div className="mt-4 pt-3 border-t border-red-200">
            <BhadraDetailedCard bhadra={d.bhadra_detailed} lang={lang} />
          </div>"""

if target_bhadra in content:
    content = content.replace(target_bhadra, replacement_bhadra, 1)
    print("✓ Successfully replaced Bhadra with BhadraDetailedCard")
else:
    print("✗ target_bhadra not found!")

# 3. Insert Auspicious Muhurats, Lagna Table, Hora Table, Tarabala after Choghadiya
target_choghadiya = """          {(choghadiyaTab === 'day' ? d.choghadiya?.day : d.choghadiya?.night || []).map((slot, i) => {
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
      </div>"""

replacement_choghadiya = target_choghadiya + """

      {/* ── ✨ AUSPICIOUS SAMSKARA & ACTION MUHURATS ── */}
      <AuspiciousMuhuratsCard muhurats={d.auspicious_muhurats} lang={lang} />

      {/* ── 🏛️ 24-HOUR LAGNA TRANSITIONS TABLE ── */}
      <LagnaTableCard lagnas={d.lagna_table} lang={lang} />

      {/* ── ⏱️ 24-HOUR HORA TABLE ── */}
      <HoraTableCard horas={d.hora_table} lang={lang} />

      {/* ── 🌟 PERSONALIZED TARABALA & CHANDRABALA ── */}
      <TarabalaCard transitNak={d.nakshatra} transitRashi={d.moon} lang={lang} />"""

if target_choghadiya in content:
    content = content.replace(target_choghadiya, replacement_choghadiya, 1)
    print("✓ Successfully inserted Auspicious Muhurats, Lagna, Hora, Tarabala cards")
else:
    print("✗ target_choghadiya not found!")

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated index.html.")
