# -*- coding: utf-8 -*-
import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    text = f.read()

# ---------------------------------------------------------------------------
# 1. DEFINE VEDIC CONCEPTS MODAL & COMPONENT
# ---------------------------------------------------------------------------
concepts_component = """
// ─────────────────────────────────────────────
// VEDIC CONCEPTS EXPLAINER & ENCYCLOPEDIA COMPONENT
// ─────────────────────────────────────────────
const VEDIC_DEFINITIONS = {
  yoga: {
    title_hi: "योग (Yoga) क्या है?",
    title_en: "What is Yoga in Panchang?",
    icon: "🌟",
    summary_hi: "सूर्य और चन्द्रमा के स्पष्ट भोगांशों के योग को 'योग' कहते हैं। 360° के भचक्र में कुल 27 योग होते हैं (प्रत्येक 13°20' का)।",
    summary_en: "Yoga is the sum of longitudinal positions of Sun and Moon. There are 27 Yogas in the zodiac.",
    types_hi: [
      { name: "अति शुभ योग (18)", desc: "प्रीति, आयुष्मान, सौभाग्य, शोभन, सुकर्मा, धृति, वृद्धि, ध्रुव, हर्षण, सिद्धि, वरीयान, शिव, सिद्ध, साध्य, शुभ, शुक्ल, ब्रह्म, ऐन्द्र। इनमें सभी मांगलिक कार्य अत्यंत सफल होते हैं।" },
      { name: "अशुभ/वर्जित योग (9)", desc: "विष्कम्भ, अतिगण्ड, शूल, गण्ड, व्याघात, वज्र, व्यतीपात, परिघ, वैधृति। इन योगों की विशेष घटियों में नए व्यापार, यात्रा, विवाह व गृहप्रवेश वर्जित माने गए हैं।" }
    ],
    how_to_use_hi: "किसी भी नए कार्य, यात्रा या अनुष्ठान को प्रारम्भ करते समय पंचांग में देखें कि आज कौन सा योग चल रहा है। शुभ योग में किया गया कार्य दीर्घकालिक समृद्धि देता है।"
  },
  karana: {
    title_hi: "करण (Karana) क्या है? और 'भद्रा' क्या होती है?",
    title_en: "What is Karana & What is Bhadra?",
    icon: "⚡",
    summary_hi: "एक तिथि के आधे भाग (1/2 भाग यानी 6 अंश) को 'करण' कहते हैं। एक तिथि में दो करण होते हैं। कुल 11 करण होते हैं।",
    summary_en: "A Karana is half of a Tithi (6 degrees). There are 11 Karanas in Vedic astrology.",
    types_hi: [
      { name: "7 चर करण (गतिमान)", desc: "बव, बालव, कौलव, तैतिल, गर, वणिज, विष्टि (भद्रा)। ये तिथियों के साथ चक्रानुक्रम में बदलते रहते हैं।" },
      { name: "4 स्थिर करण (अपरिवर्तनीय)", desc: "शकुनि, चतुष्पद, नाग, किस्तुघ्न। ये केवल कृष्ण पक्ष चतुर्दशी के उत्तरार्ध से शुक्ल पक्ष प्रतिपदा के पूर्वार्ध तक आते हैं।" },
      { name: "विशेष: विष्टि करण (भद्रा)", desc: "7वें चर करण 'विष्टि' को ही ज्योतिष में 'भद्रा' कहा जाता है। भद्रा शनिदेव की बहन हैं। भद्रा काल में विवाह, मुंडन, गृहप्रवेश, नया व्यवसाय व रक्षाबंधन आदि शुभ कार्य पूर्णतः वर्जित होते हैं। इसमें केवल शत्रु दमन व तर्पण कार्य किए जाते हैं।" }
    ],
    how_to_use_hi: "शुभ कार्य प्रारम्भ करने से पहले सुनिश्चित करें कि वर्तमान में 'विष्टि (भद्रा)' करण न हो। बव, बालव, कौलव आदि चर करण शुभ कार्यों के लिए सर्वोत्तम हैं।"
  },
  sun_rashi: {
    title_hi: "सूर्य राशि (Sun Rashi / Solar Sign) क्या है?",
    title_en: "What is Sun Rashi?",
    icon: "☀️",
    summary_hi: "सूर्य देव लगभग 30 दिनों (एक सौर मास) में एक राशि को पार करते हैं। सूर्य के एक राशि से दूसरी राशि में प्रवेश को 'संक्रांति' (जैसे मकर संक्रांति) कहा जाता है।",
    summary_en: "Sun Rashi represents the solar month based on the Sun's transit (approx. 30 days per sign).",
    types_hi: [
      { name: "ज्योतिषीय महत्व", desc: "सूर्य आत्मा, पिता, मान-सम्मान, सरकारी सेवा, नेत्र ज्योति और शारीरिक आरोग्य के कारक हैं।" },
      { name: "दैनिक प्रभाव", desc: "सूर्य जिस राशि में होते हैं, वह समय उस राशि से संबंधित अंगों और तत्वों को विशेष रूप से सक्रिय करता है। सौर मास से ऋतु और सौर संवत्सर निर्धारित होता है।" }
    ],
    how_to_use_hi: "सूर्य राशि से व्यक्ति के आंतरिक आत्मबल, यश और सरकारी व प्रशासनिक कार्यों की सफलता का आकलन किया जाता है।"
  },
  moon_rashi: {
    title_hi: "चन्द्र राशि (Moon Rashi) क्या है?",
    title_en: "What is Moon Rashi (Janma Rashi)?",
    icon: "🌕",
    summary_hi: "चन्द्रमा सबसे तीव्र गति से चलने वाले ग्रह हैं जो लगभग सवा दो दिन (लगभग 54 घण्टे) में एक राशि पार कर लेते हैं।",
    summary_en: "Moon Rashi represents the mental and emotional personality. The Moon stays in one sign for approx. 2.25 days.",
    types_hi: [
      { name: "भारतीय ज्योतिष का आधार", desc: "पाश्चात्य (Western) ज्योतिष में जन्म तारीख से सूर्य राशि देखी जाती है, जबकि शुद्ध वैदिक ज्योतिष में जन्म के समय चन्द्रमा जिस राशि में हो, वही आपकी वास्तविक 'जन्म राशि' (Moon Sign) होती है।" },
      { name: "नामाक्षर एवं गोचर", desc: "व्यक्ति का नाम किस अक्षर से निकलेगा (नामाक्षर), दैनिक राशिफल, विंशोत्तरी महादशा, साढ़ेसाती और मांगलिक विचार सब कुछ चन्द्र राशि पर ही निर्भर करता है।" }
    ],
    how_to_use_hi: "दैनिक पंचांग में आज का चन्द्रमा आपकी राशि से किस भाव में गोचर कर रहा है, यह देखकर आप अपने दिन की योजना (अनुकूल या सतर्कता) बना सकते हैं।"
  },
  choghadiya: {
    title_hi: "चौघड़िया (Choghadiya) क्या है और कैसे उपयोग करें?",
    title_en: "What is Choghadiya & How to Use It?",
    icon: "⏱️",
    summary_hi: "दिन के सूर्योदय से सूर्यास्त तक (दिन का चौघड़िया) और सूर्यास्त से अगले सूर्योदय तक (रात का चौघड़िया) को 8-8 बराबर भागों (प्रत्येक लगभग 1.5 घण्टा = 4 घटी) में बांटा जाता है।",
    summary_en: "Choghadiya divides day and night into 8 equal periods of approx. 1.5 hours each for quick muhurat checking.",
    types_hi: [
      { name: "अमृत (सर्वोत्तम शुभ)", desc: "चन्द्रमा का प्रभाव। सभी प्रकार के कार्यों, यात्रा, चिकित्सा व गृह प्रवेश हेतु सर्वोत्तम।" },
      { name: "शुभ (अति उत्तम)", desc: "गुरु का प्रभाव। विवाह, पूजन, धार्मिक अनुष्ठान, शिक्षा व मांगलिक कार्यों के लिए श्रेष्ठ।" },
      { name: "लाभ (उत्तम)", desc: "बुध का प्रभाव। नया व्यापार प्रारम्भ करने, दुकान खोलने, आर्थिक लेन-देन व बहीखाता हेतु उत्तम।" },
      { name: "चर (सामान्य शुभ)", desc: "शुक्र का प्रभाव। यात्रा, गतिमान वाहन, ट्रांसफर व चल संपत्ति के कार्यों में श्रेष्ठ।" },
      { name: "उद्वेग (अशुभ)", desc: "सूर्य का प्रभाव। तनाव, मानसिक अशांति व सरकारी परेशानी हो सकती है। शुभ कार्य टालें।" },
      { name: "रोग (अशुभ)", desc: "मंगल का प्रभाव। विवाद, वाद-विवाद व शारीरिक कष्ट की आशंका। नए कार्य वर्जित।" },
      { name: "काल (अति अशुभ)", desc: "शनि का प्रभाव। हानि, विघ्न व असफलता का भय। नए कार्यों में पूर्णतः त्याज्य।" }
    ],
    how_to_use_hi: "जब आपके पास विस्तृत मुहूर्त निकलवाने का समय न हो, तो तात्कालिक यात्रा, दुकान खोलने या वाहन क्रय करने के लिए केवल 'अमृत, शुभ, लाभ या चर' चौघड़िया चुनें।"
  },
  hora: {
    title_hi: "होरा चक्र (Hora Chakra) क्या है?",
    title_en: "What is Hora Chakra?",
    icon: "🕰️",
    summary_hi: "एक अहोरात्र (24 घण्टे) में 24 होराएं होती हैं। प्रत्येक होरा लगभग 1 घण्टे (स्थानीय सूर्योदय के आधार पर) की होती है। प्रत्येक होरा का एक विशेष ग्रह स्वामी होता है।",
    summary_en: "Hora is an hourly planetary division of the day. Each hour is ruled by a specific planet in ancient Chaldean order.",
    types_hi: [
      { name: "सूर्य होरा", desc: "सरकारी काम, उच्चाधिकारियों से भेंट, टेंडर भरना व राजनीतिक कार्यों के लिए श्रेष्ठ।" },
      { name: "शुक्र होरा", desc: "विवाह वार्ता, नए वस्त्र, आभूषण, वाहन क्रय, कला, संगीत व सौंदर्य प्रसाधन हेतु उत्तम।" },
      { name: "बुध होरा", desc: "व्यापारिक सौदे, हस्ताक्षर, बैंक कार्य, लेखन, प्रकाशन व एकाउंट्स के लिए सर्वश्रेष्ठ।" },
      { name: "चन्द्र होरा", desc: "नवीन कार्य प्रारम्भ, जल यात्रा, माता की सेवा, औषध सेवन व कृषि कार्यों में शुभ।" },
      { name: "शनि होरा", desc: "अचल संपत्ति, भूमि, मशीनरी, तेल, लोहा, निर्माण कार्य व मजदूर अनुबंध में अनुकूल।" },
      { name: "गुरु होरा", desc: "ज्ञानार्जन, मंत्र दीक्षा, कोर्ट-कचहरी में न्याय, वित्तीय परामर्श व स्वर्ण क्रय हेतु अति शुभ।" },
      { name: "मंगल होरा", desc: "साहसिक कार्य, खेलकूद, भूमि क्रय, विद्युत उपकरण व शल्य चिकित्सा (ऑपरेशन) में श्रेष्ठ।" }
    ],
    how_to_use_hi: "जिस प्रकार का कार्य करना हो, उसी ग्रह की होरा का समय चुनकर कार्य करने से कार्य निर्विघ्न संपन्न होता है।"
  },
  chandrabalam_tarabalam: {
    title_hi: "चन्द्रबलम एवं ताराबलम (Chandrabalam & Tarabalam) क्या है?",
    title_en: "What is Chandrabalam & Tarabalam?",
    icon: "🛡️",
    summary_hi: "मुहूर्त ज्योतिष का सबसे अचूक नियम है: 'यतो यतो गच्छति चन्द्रतारास्ततस्ततः सर्वसुखं करोति।' अर्थात् चन्द्रबल और ताराबल अनुकूल होने पर कार्य निर्विघ्न सिद्ध होता है।",
    summary_en: "Chandrabala (strength of Moon) and Tarabala (strength of birth star) form the twin pillars of personal electional astrology.",
    types_hi: [
      { name: "चन्द्रबलम (Chandrabalam)", desc: "आपकी जन्म राशि से आज का चन्द्रमा किस भाव में है? 1, 3, 6, 7, 10, 11वें भाव का चन्द्रमा पूर्ण शुभ फल देता है। 2, 5, 9वां भाव मध्यम है। 4, 8, 12वां भाव प्रतिकूल माना जाता है (विशेषकर 8वां भाव 'अष्टम चन्द्र' कहलाता है जिसमें यात्रा व सर्जरी वर्जित है)।" },
      { name: "ताराबलम (Tarabalam - 9 ताराएं)", desc: "आपके जन्म नक्षत्र से आज के नक्षत्र की गणना (9 के चक्र में): 1-जन्म (सावधानी), 2-सम्पत (धन लाभ), 3-विपत (हानि), 4-क्षेम (सुरक्षा व कल्याण), 5-प्रत्यरि (बाधा), 6-साधक (सफलता), 7-वध (कष्ट/त्याज्य), 8-मित्र (सुख), 9-परम मित्र (सर्वोत्तम सिद्धि)।" }
    ],
    how_to_use_hi: "यदि किसी दिन चन्द्रबल और ताराबल दोनों शुभ हों, तो वह दिन आपके लिए व्यक्तिगत रूप से अति भाग्यशाली और विजय प्रदाता होता है।"
  }
};

function VedicConceptsExplainerModal({ activeKey, onClose, lang }) {
  if (!activeKey || !VEDIC_DEFINITIONS[activeKey]) return null;
  const def = VEDIC_DEFINITIONS[activeKey];

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-3 bg-black/60 backdrop-blur-xs animate-fade-in" onClick={onClose}>
      <div className="bg-white rounded-2xl max-w-2xl w-full p-5 shadow-2xl border border-amber-300 max-h-[85vh] overflow-y-auto space-y-4 text-left" onClick={e => e.stopPropagation()}>
        <div className="flex justify-between items-center border-b border-amber-200 pb-3">
          <div className="flex items-center gap-2.5">
            <span className="text-3xl">{def.icon}</span>
            <div>
              <h3 className="text-lg font-black text-amber-950 leading-tight">
                {lang==='hi'?def.title_hi:def.title_en}
              </h3>
              <span className="text-xs text-amber-800 font-medium">वैदिक पञ्चाङ्ग प्रमाण एवं शास्त्रीय व्याख्या</span>
            </div>
          </div>
          <button onClick={onClose} className="p-1.5 rounded-full hover:bg-gray-100 text-gray-500 font-bold text-lg cursor-pointer">
            ✕
          </button>
        </div>

        <div className="p-3 bg-amber-50 rounded-xl border border-amber-200/80 text-xs text-amber-950 font-medium leading-relaxed">
          {def.summary_hi}
        </div>

        <div className="space-y-2">
          <h4 className="text-xs font-black text-gray-900 uppercase tracking-wider flex items-center gap-1.5">
            <span>📚</span> वर्गीकरण एवं प्रकार (Types & Rules)
          </h4>
          <div className="space-y-2">
            {def.types_hi.map((t, i) => (
              <div key={i} className="p-2.5 bg-gray-50 rounded-lg border border-gray-200 text-xs space-y-0.5">
                <span className="font-bold text-amber-900 block">{t.name}</span>
                <span className="text-gray-700 leading-relaxed block">{t.desc}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-3 bg-emerald-50 rounded-xl border border-emerald-200 text-xs text-emerald-950 font-medium leading-relaxed">
          <strong className="font-bold text-emerald-900 block mb-0.5">💡 दैनिक जीवन में इसका उपयोग कैसे करें?</strong>
          {def.how_to_use_hi}
        </div>

        <div className="text-center pt-2">
          <button onClick={onClose} className="px-5 py-2 bg-amber-700 hover:bg-amber-800 text-white font-bold text-xs rounded-xl shadow-xs cursor-pointer transition">
            समझ गया / बन्द करें (Close)
          </button>
        </div>
      </div>
    </div>
  );
}

// ─────────────────────────────────────────────
// VEDIC TERMS KNOWLEDGE BANNER COMPONENT
// ─────────────────────────────────────────────
function VedicTermsKnowledgeBar({ onOpenConcept, lang }) {
  const terms = [
    { key: 'yoga', label: 'योग (Yoga)', icon: '🌟' },
    { key: 'karana', label: 'करण व भद्रा (Karana)', icon: '⚡' },
    { key: 'sun_rashi', label: 'सूर्य राशि (Sun Sign)', icon: '☀️' },
    { key: 'moon_rashi', label: 'चन्द्र राशि (Moon Sign)', icon: '🌕' },
    { key: 'choghadiya', label: 'चौघड़िया (Choghadiya)', icon: '⏱️' },
    { key: 'hora', label: 'होरा चक्र (Hora)', icon: '🕰️' },
    { key: 'chandrabalam_tarabalam', label: 'चन्द्रबल व ताराबल', icon: '🛡️' },
  ];

  return (
    <div className="card p-3 bg-gradient-to-r from-amber-100/70 via-orange-50 to-amber-100/70 border border-amber-300/80 rounded-xl shadow-2xs">
      <div className="flex flex-wrap items-center justify-between gap-2 mb-2 pb-1.5 border-b border-amber-200/80">
        <div className="flex items-center gap-1.5 text-xs font-black text-amber-950">
          <span>📖</span>
          <span>{lang==='hi'?'पञ्चाङ्ग तत्व मार्गदर्शिका (क्या, क्यों और कैसे?)':'Vedic Panchang Concepts Guide:'}</span>
        </div>
        <span className="text-[11px] text-amber-800 font-medium">किसी भी शब्द पर क्लिक करके उसका सरल अर्थ व महत्व समझें</span>
      </div>
      <div className="flex flex-wrap items-center gap-1.5">
        {terms.map(t => (
          <button
            key={t.key}
            onClick={() => onOpenConcept(t.key)}
            className="px-2.5 py-1 rounded-lg bg-white hover:bg-amber-600 hover:text-white border border-amber-300 text-amber-950 text-xs font-bold transition flex items-center gap-1 shadow-2xs cursor-pointer">
            <span>{t.icon}</span>
            <span>{t.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
"""

# Insert components before DrikCabinetCard
pos_cab = text.find("function DrikCabinetCard")
text = text[:pos_cab] + concepts_component + "\n\n" + text[pos_cab:]

# ---------------------------------------------------------------------------
# 2. UPGRADE DRIKCABINETCARD WITH PERSONAL IMPACT CALCULATOR
# ---------------------------------------------------------------------------
old_cabinet_card_start = text.find("function DrikCabinetCard({ cabinet, lang }) {")
old_cabinet_card_end = text.find("function DrikAnandadiCard", old_cabinet_card_start)
old_cabinet_card = text[old_cabinet_card_start:old_cabinet_card_end]

new_cabinet_card = """function DrikCabinetCard({ cabinet, lang }) {
  const [activeTab, setActiveTab] = React.useState('cabinet'); // 'cabinet' | 'personal'
  const [selectedRashi, setSelectedRashi] = React.useState(0);
  const [inputMode, setInputMode] = React.useState('rashi'); // 'rashi' | 'dob'
  const [birthDate, setBirthDate] = React.useState('1995-05-15');
  const [birthTime, setBirthTime] = React.useState('12:00');
  const [loadingImpact, setLoadingImpact] = React.useState(false);
  const [impactData, setImpactData] = React.useState(null);

  const ALL_RASHIS = [
    { idx: 0, name: "मेष (Aries)", icon: "♈" },
    { idx: 1, name: "वृषभ (Taurus)", icon: "♉" },
    { idx: 2, name: "मिथुन (Gemini)", icon: "♊" },
    { idx: 3, name: "कर्क (Cancer)", icon: "♋" },
    { idx: 4, name: "सिंह (Leo)", icon: "♌" },
    { idx: 5, name: "कन्या (Virgo)", icon: "♍" },
    { idx: 6, name: "तुला (Libra)", icon: "♎" },
    { idx: 7, name: "वृश्चिक (Scorpio)", icon: "♏" },
    { idx: 8, name: "धनु (Sagittarius)", icon: "♐" },
    { idx: 9, name: "मकर (Capricorn)", icon: "♑" },
    { idx: 10, name: "कुम्भ (Aquarius)", icon: "♒" },
    { idx: 11, name: "मीन (Pisces)", icon: "♓" }
  ];

  const fetchImpact = async (params) => {
    setLoadingImpact(true);
    try {
      const res = await fetch('/api/cabinet-impact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(params)
      });
      const json = await res.json();
      if (json.success) {
        setImpactData(json.data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoadingImpact(false);
    }
  };

  React.useEffect(() => {
    if (activeTab === 'personal') {
      if (inputMode === 'rashi') {
        fetchImpact({ rashi_idx: selectedRashi, samvat: 2083 });
      }
    }
  }, [activeTab, selectedRashi, inputMode]);

  const handleDobCalculate = () => {
    fetchImpact({ dob: birthDate, tob: birthTime, samvat: 2083 });
  };

  if (!cabinet || cabinet.length === 0) return null;

  return (
    <div className="card p-4 border border-amber-300 bg-amber-50/40 shadow-xs mb-4">
      <div className="flex flex-wrap justify-between items-start gap-2 mb-3 pb-2 border-b border-amber-200">
        <div>
          <SectionHeader icon="👑"
            title={lang==='hi'?'विक्रम सम्वत् 2083 मन्त्री मण्डल एवं व्यक्तिगत प्रभाव':'Vikram Samvat 2083 Planetary Cabinet & Personal Impact'}
            sub={lang==='hi'?'वर्ष के राजा, मन्त्री, सेनापति व 10 मन्त्रालयों के स्वामी ग्रह तथा आपकी राशि पर प्रभाव':'10 Shastric Portfolios of the Year & Personalized Impact on You'}/>
        </div>

        {/* View Switcher Pills */}
        <div className="flex bg-white p-1 rounded-xl border border-amber-200 shadow-2xs gap-1">
          <button
            onClick={() => setActiveTab('cabinet')}
            className={`px-3 py-1 text-xs font-bold rounded-lg transition cursor-pointer flex items-center gap-1 ${
              activeTab === 'cabinet'
                ? 'bg-amber-700 text-white shadow-xs'
                : 'text-amber-900 hover:bg-amber-50'
            }`}>
            <span>🏛️</span> {lang==='hi'?'10 मन्त्रालय तालिका':'Cabinet Overview'}
          </button>
          <button
            onClick={() => {
              setActiveTab('personal');
              if (!impactData) fetchImpact({ rashi_idx: selectedRashi, samvat: 2083 });
            }}
            className={`px-3 py-1 text-xs font-bold rounded-lg transition cursor-pointer flex items-center gap-1 ${
              activeTab === 'personal'
                ? 'bg-amber-700 text-white shadow-xs'
                : 'text-amber-900 hover:bg-amber-50'
            }`}>
            <span>🔮</span> {lang==='hi'?'मेरी राशि / कुण्डली पर प्रभाव':'My Personal Impact'}
          </button>
        </div>
      </div>

      {/* ── TAB 1: 10 MINISTRIES TABLE ── */}
      {activeTab === 'cabinet' && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
          {cabinet.map((item, idx) => (
            <div key={idx} className="bg-white p-2.5 rounded-lg border border-amber-200 flex justify-between items-start shadow-2xs">
              <div>
                <span className="font-bold text-amber-950 block text-xs">{item.portfolio_hi} ({item.portfolio_en})</span>
                <span className="text-[11px] text-gray-600 mt-0.5 block">{item.desc_hi}</span>
              </div>
              <span className="bg-amber-200 text-amber-950 font-bold px-2 py-0.5 rounded text-[11px] shrink-0 ml-2">
                {item.planet_hi}
              </span>
            </div>
          ))}
        </div>
      )}

      {/* ── TAB 2: PERSONAL IMPACT CALCULATOR ── */}
      {activeTab === 'personal' && (
        <div className="space-y-3.5">
          {/* Input Method Toggle */}
          <div className="flex items-center gap-4 text-xs font-bold bg-white p-2.5 rounded-xl border border-amber-200">
            <span className="text-gray-700 flex items-center gap-1">
              <span>🎯</span> {lang==='hi'?'गणना का आधार:':'Calculate By:'}
            </span>
            <label className="flex items-center gap-1.5 cursor-pointer text-amber-900">
              <input type="radio" name="cabInputMode" checked={inputMode === 'rashi'} onChange={() => setInputMode('rashi')} />
              <span>मेरी जन्म राशि (By Rashi)</span>
            </label>
            <label className="flex items-center gap-1.5 cursor-pointer text-amber-900">
              <input type="radio" name="cabInputMode" checked={inputMode === 'dob'} onChange={() => setInputMode('dob')} />
              <span>जन्म दिनांक व समय (By DOB & Time)</span>
            </label>
          </div>

          {/* Rashi Selector Row */}
          {inputMode === 'rashi' && (
            <div className="flex flex-wrap gap-1.5 bg-white p-2.5 rounded-xl border border-amber-200">
              {ALL_RASHIS.map(r => (
                <button
                  key={r.idx}
                  onClick={() => setSelectedRashi(r.idx)}
                  className={`px-2.5 py-1 rounded-lg text-xs font-bold transition flex items-center gap-1 cursor-pointer ${
                    selectedRashi === r.idx
                      ? 'bg-amber-700 text-white shadow-xs'
                      : 'bg-amber-50 text-amber-900 border border-amber-200 hover:bg-amber-100'
                  }`}>
                  <span>{r.icon}</span>
                  <span>{r.name}</span>
                </button>
              ))}
            </div>
          )}

          {/* DOB & Time Inputs */}
          {inputMode === 'dob' && (
            <div className="flex flex-wrap items-end gap-3 bg-white p-3 rounded-xl border border-amber-200">
              <div>
                <label className="block text-xs font-bold text-gray-700 mb-1">📅 जन्म दिनांक (Birth Date)</label>
                <input
                  type="date"
                  value={birthDate}
                  onChange={e => setBirthDate(e.target.value)}
                  className="form-input text-xs"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-gray-700 mb-1">⏰ जन्म समय (Birth Time HH:MM)</label>
                <input
                  type="time"
                  value={birthTime}
                  onChange={e => setBirthTime(e.target.value)}
                  className="form-input text-xs"
                />
              </div>
              <button
                onClick={handleDobCalculate}
                className="px-4 py-2 bg-amber-700 hover:bg-amber-800 text-white font-bold text-xs rounded-lg shadow-xs cursor-pointer transition">
                {loadingImpact ? 'गणना हो रही है...' : 'वर्ष फल की गणना करें'}
              </button>
            </div>
          )}

          {/* Impact Results Report */}
          {loadingImpact && (
            <div className="p-6 text-center text-amber-900 font-bold text-sm bg-white rounded-xl border border-amber-200">
              ⏳ वर्ष मन्त्रिमण्डल प्रभाव की शास्त्रीय गणना हो रही है...
            </div>
          )}

          {!loadingImpact && impactData && (
            <div className="bg-white p-4 rounded-xl border border-amber-300 shadow-sm space-y-3">
              {/* Header: Score & Verdict */}
              <div className="flex flex-wrap justify-between items-center gap-2 pb-2.5 border-b border-gray-100">
                <div>
                  <h4 className="font-black text-base text-gray-900 flex items-center gap-1.5">
                    <span>👑</span>
                    <span>{impactData.rashi_hi} राशि पर वर्ष मन्त्रिमण्डल प्रभाव</span>
                    {impactData.lagna_info && (
                      <span className="text-xs bg-purple-100 text-purple-950 px-2 py-0.5 rounded-full font-bold ml-1">
                        लग्न: {impactData.lagna_info.rashi_hi}
                      </span>
                    )}
                  </h4>
                  <span className="text-xs text-gray-500 font-medium">राशि स्वामी: {impactData.lord} देव</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="text-right">
                    <span className="text-[10px] text-gray-500 font-bold block">शुभता स्कोर</span>
                    <span className="text-sm font-black text-amber-900">{impactData.score_percent}%</span>
                  </div>
                  <span className={`text-xs px-2.5 py-1 rounded-full border ${impactData.badge_class}`}>
                    {impactData.verdict}
                  </span>
                </div>
              </div>

              {/* Progress Bar */}
              <div className="w-full bg-gray-100 rounded-full h-2 overflow-hidden border border-gray-200">
                <div
                  className="bg-gradient-to-r from-amber-500 to-emerald-500 h-2 rounded-full transition-all duration-500"
                  style={{ width: `${impactData.score_percent}%` }}></div>
              </div>

              {/* Planetary Relations Badges */}
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs">
                <div className="p-2 bg-amber-50 rounded-lg border border-amber-200">
                  <strong className="text-amber-950 block font-bold">वर्ष के राजा: {impactData.raja?.planet}</strong>
                  <span className="text-[11px] text-gray-700">{impactData.raja?.rel}</span>
                </div>
                <div className="p-2 bg-red-50 rounded-lg border border-red-200">
                  <strong className="text-red-950 block font-bold">वर्ष के मन्त्री: {impactData.mantri?.planet}</strong>
                  <span className="text-[11px] text-gray-700">{impactData.mantri?.rel}</span>
                </div>
                <div className="p-2 bg-emerald-50 rounded-lg border border-emerald-200">
                  <strong className="text-emerald-950 block font-bold">धनाधिपति: {impactData.dhana?.planet}</strong>
                  <span className="text-[11px] text-gray-700">{impactData.dhana?.rel}</span>
                </div>
              </div>

              {/* Domain Predictions */}
              <div className="space-y-2 text-xs text-gray-800 leading-relaxed pt-1">
                <div className="p-2.5 bg-amber-50/50 rounded-lg border border-amber-200/70">
                  <strong className="text-amber-950 font-bold block mb-0.5">💼 आजीविका एवं कार्यक्षेत्र पर प्रभाव:</strong>
                  <span>{impactData.career_impact}</span>
                </div>
                <div className="p-2.5 bg-emerald-50/50 rounded-lg border border-emerald-200/70">
                  <strong className="text-emerald-950 font-bold block mb-0.5">💰 धन-धान्य व आर्थिक संवृद्धि:</strong>
                  <span>{impactData.wealth_impact}</span>
                </div>
                <div className="p-2.5 bg-blue-50/50 rounded-lg border border-blue-200/70">
                  <strong className="text-blue-950 font-bold block mb-0.5">🩺 आरोग्य एवं शारीरिक बल:</strong>
                  <span>{impactData.health_impact}</span>
                </div>
              </div>

              {/* Remedy */}
              <div className="p-3 bg-gradient-to-r from-amber-100/90 to-yellow-100/80 rounded-xl border border-amber-300 text-xs text-amber-950">
                <strong className="font-black text-red-900 block mb-1">🕉️ वर्ष मन्त्रिमण्डल अनुकूलन हेतु अचूक वैदिक उपाय:</strong>
                <p className="font-semibold leading-relaxed">{impactData.remedy}</p>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
"""

text = text.replace(old_cabinet_card, new_cabinet_card, 1)

# ---------------------------------------------------------------------------
# 3. ADD KNOWLEDGE BAR & MODAL TRIGGER TO DAILYVIEW
# ---------------------------------------------------------------------------
# In DailyView, add conceptState: const [activeConcept, setActiveConcept] = useState(null);
target_daily_view_state = "function DailyView({ data, lang, city, onNavigateToTravel }) {"
replacement_daily_view_state = """function DailyView({ data, lang, city, onNavigateToTravel }) {
  const [activeConcept, setActiveConcept] = useState(null);"""

if "const [activeConcept, setActiveConcept]" not in text:
    text = text.replace(target_daily_view_state, replacement_daily_view_state, 1)

# In DailyView return, insert VedicTermsKnowledgeBar above Main Header Card and VedicConceptsExplainerModal
target_daily_return = """  return (
    <div className="fade-in space-y-4">
      {/* ── MAIN HEADER CARD ── */}"""

replacement_daily_return = """  return (
    <div className="fade-in space-y-4">
      {/* ── 📖 VEDIC TERMS EXPLAINER BANNER (NEW) ── */}
      <VedicTermsKnowledgeBar onOpenConcept={setActiveConcept} lang={lang} />

      {/* ── VEDIC CONCEPT MODAL POPUP ── */}
      <VedicConceptsExplainerModal activeKey={activeConcept} onClose={() => setActiveConcept(null)} lang={lang} />

      {/* ── MAIN HEADER CARD ── */}"""

if "📖 VEDIC TERMS EXPLAINER BANNER" not in text:
    text = text.replace(target_daily_return, replacement_daily_return, 1)

# Also add inline info buttons on Pancha Anga Header
target_pancha_header = """title={lang==='hi'?"दैनिक पञ्चाङ्ग (पञ्च अङ्ग)":"Panchanga (Five Limbs of the Day)"}
          sub={lang==='hi'?"तिथि, वार, नक्षत्र, योग, करण एवं सूर्य-चन्द्र राशि":"Tithi, Vaara, Nakshatra, Yoga, Karana & Rashis"}/>"""

replacement_pancha_header = """title={lang==='hi'?"दैनिक पञ्चाङ्ग (पञ्च अङ्ग)":"Panchanga (Five Limbs of the Day)"}
          sub={lang==='hi'?"तिथि, वार, नक्षत्र, योग, करण एवं सूर्य-चन्द्र राशि":"Tithi, Vaara, Nakshatra, Yoga, Karana & Rashis"}/>
        <div className="flex flex-wrap gap-1 mt-1 mb-2">
          <button onClick={() => setActiveConcept('yoga')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2 py-0.5 rounded cursor-pointer font-bold">ℹ️ योग क्या है?</button>
          <button onClick={() => setActiveConcept('karana')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2 py-0.5 rounded cursor-pointer font-bold">ℹ️ करण व भद्रा क्या है?</button>
          <button onClick={() => setActiveConcept('sun_rashi')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2 py-0.5 rounded cursor-pointer font-bold">ℹ️ सूर्य राशि क्या है?</button>
          <button onClick={() => setActiveConcept('moon_rashi')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2 py-0.5 rounded cursor-pointer font-bold">ℹ️ चन्द्र राशि क्या है?</button>
        </div>"""

if "ℹ️ योग क्या है?" not in text:
    text = text.replace(target_pancha_header, replacement_pancha_header, 1)

# Add info button to Choghadiya Header
target_choghadiya_header = """title={lang==='hi'?'दैनिक चौघड़िया मुहूर्त':'Daily Choghadiya Muhurats'}
            sub={lang==='hi'?'अमृत, शुभ, लाभ, चर, उद्वेग, काल, रोग':'Amrit, Shubh, Labh, Char, Udveg, Kaal, Rog'}/>"""

replacement_choghadiya_header = """title={lang==='hi'?'दैनिक चौघड़िया मुहूर्त':'Daily Choghadiya Muhurats'}
            sub={lang==='hi'?'अमृत, शुभ, लाभ, चर, उद्वेग, काल, रोग':'Amrit, Shubh, Labh, Char, Udveg, Kaal, Rog'}/>
          <button onClick={() => setActiveConcept('choghadiya')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2.5 py-1 rounded cursor-pointer font-bold mt-1">ℹ️ चौघड़िया क्या है और इसका उपयोग कैसे करें?</button>"""

if "चौघड़िया क्या है और इसका उपयोग कैसे करें?" not in text:
    text = text.replace(target_choghadiya_header, replacement_choghadiya_header, 1)

# Add info button to Hora Header
target_hora_header = """title={lang==='hi'?'24 घण्टे का ग्रह होरा चक्र (Hourly Hora Planetary Rulers)':'24-Hour Planetary Hora Cycle'}
          sub={lang==='hi'?'प्रत्येक 1 घण्टे का ग्रह अधिपति एवं शुभ कार्य':'Hourly Planetary Rulership & Favorable Activities'}/>"""

replacement_hora_header = """title={lang==='hi'?'24 घण्टे का ग्रह होरा चक्र (Hourly Hora Planetary Rulers)':'24-Hour Planetary Hora Cycle'}
          sub={lang==='hi'?'प्रत्येक 1 घण्टे का ग्रह अधिपति एवं शुभ कार्य':'Hourly Planetary Rulership & Favorable Activities'}/>
        <button onClick={() => setActiveConcept('hora')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2.5 py-1 rounded cursor-pointer font-bold mt-1">ℹ️ होरा चक्र क्या है और किस होरा में क्या करें?</button>"""

if "होरा चक्र क्या है और किस होरा में क्या करें?" not in text:
    text = text.replace(target_hora_header, replacement_hora_header, 1)

# Add info button to Chandrabalam Header
target_cb_header = """title={lang==='hi'?'दैनिक चन्द्रबलम एवं ताराबलम (व्यक्तिगत मुहूर्त)':'Daily Chandrabalam & Tarabalam (Personal Muhurat)'}
        sub={lang==='hi'?'जन्म राशि व नक्षत्र से आज की अनुकूलता':'Personal Compatibility from Birth Rashi & Nakshatra'}/>"""

replacement_cb_header = """title={lang==='hi'?'दैनिक चन्द्रबलम एवं ताराबलम (व्यक्तिगत मुहूर्त)':'Daily Chandrabalam & Tarabalam (Personal Muhurat)'}
        sub={lang==='hi'?'जन्म राशि व नक्षत्र से आज की अनुकूलता':'Personal Compatibility from Birth Rashi & Nakshatra'}/>
      <button onClick={() => setActiveConcept('chandrabalam_tarabalam')} className="text-[11px] bg-amber-50 hover:bg-amber-200 text-amber-900 border border-amber-300 px-2.5 py-1 rounded cursor-pointer font-bold mt-1 mb-2">ℹ️ चन्द्रबल व ताराबल क्या होता है? समझें</button>"""

if "चन्द्रबल व ताराबल क्या होता है? समझें" not in text:
    text = text.replace(target_cb_header, replacement_cb_header, 1)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(text)

print("Successfully injected Vedic Concepts Encyclopedia and Personal Cabinet Calculator into templates/index.html!")
