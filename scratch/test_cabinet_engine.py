# -*- coding: utf-8 -*-
"""
Planetary Cabinet Personal Impact Calculation Engine
Based on classical Medini Jyotish (Brihat Samhita & Bhavishya Purana)
"""

# Natural Planetary Relationships (नैसर्गिक मैत्री)
PLANET_RELATIONS = {
    "सूर्य": {"friends": ["चन्द्र", "मंगल", "गुरु"], "neutrals": ["बुध"], "enemies": ["शुक्र", "शनि"]},
    "चन्द्र": {"friends": ["सूर्य", "बुध"], "neutrals": ["मंगल", "गुरु", "शुक्र", "शनि"], "enemies": []},
    "मंगल": {"friends": ["सूर्य", "चन्द्र", "गुरु"], "neutrals": ["शुक्र", "शनि"], "enemies": ["बुध"]},
    "बुध": {"friends": ["सूर्य", "शुक्र"], "neutrals": ["मंगल", "गुरु", "शनि"], "enemies": ["चन्द्र"]},
    "गुरु": {"friends": ["सूर्य", "चन्द्र", "मंगल"], "neutrals": ["शनि"], "enemies": ["बुध", "शुक्र"]},
    "शुक्र": {"friends": ["बुध", "शनि"], "neutrals": ["मंगल", "गुरु"], "enemies": ["सूर्य", "चन्द्र"]},
    "शनि": {"friends": ["बुध", "शुक्र"], "neutrals": ["गुरु"], "enemies": ["सूर्य", "चन्द्र", "मंगल"]}
}

RASHI_LORDS = [
    {"rashi_hi": "मेष", "lord": "मंगल", "element": "अग्नि"},
    {"rashi_hi": "वृषभ", "lord": "शुक्र", "element": "पृथ्वी"},
    {"rashi_hi": "मिथुन", "lord": "बुध", "element": "वायु"},
    {"rashi_hi": "कर्क", "lord": "चन्द्र", "element": "जल"},
    {"rashi_hi": "सिंह", "lord": "सूर्य", "element": "अग्नि"},
    {"rashi_hi": "कन्या", "lord": "बुध", "element": "पृथ्वी"},
    {"rashi_hi": "तुला", "lord": "शुक्र", "element": "वायु"},
    {"rashi_hi": "वृश्चिक", "lord": "मंगल", "element": "जल"},
    {"rashi_hi": "धनु", "lord": "गुरु", "element": "अग्नि"},
    {"rashi_hi": "मकर", "lord": "शनि", "element": "पृथ्वी"},
    {"rashi_hi": "कुम्भ", "lord": "शनि", "element": "वायु"},
    {"rashi_hi": "मीन", "lord": "गुरु", "element": "जल"}
]

def get_relation_type(planet1: str, planet2: str) -> str:
    # Normalize names (e.g. "गुरु (बृहस्पति)" -> "गुरु")
    p1 = planet1.split()[0].replace("चन्द्रमा", "चन्द्र")
    p2 = planet2.split()[0].replace("चन्द्रमा", "चन्द्र")
    if p1 == p2:
        return "स्वगृह / अत्यधिक अनुकूल (Own Planet)"
    rel_map = PLANET_RELATIONS.get(p1, {})
    if p2 in rel_map.get("friends", []):
        return "परम मित्र (Highly Auspicious & Supportive)"
    elif p2 in rel_map.get("enemies", []):
        return "शत्रु / विरोधी (Challenging - Requires Remedy)"
    else:
        return "सम / सामान्य (Neutral / Moderate)"

def calculate_cabinet_personal_impact(rashi_idx: int, vikram_samvat: int = 2083):
    rashi_info = RASHI_LORDS[rashi_idx % 12]
    my_lord = rashi_info["lord"]
    rashi_name = rashi_info["rashi_hi"]

    # For Vikram 2083:
    # Raja: Guru (बृहस्पति)
    # Mantri: Mangala (मंगल)
    # Senadhipati: Chandra (चन्द्र)
    # Dhanadhipati: Guru (बृहस्पति)
    raja_planet = "गुरु"
    mantri_planet = "मंगल"
    dhana_planet = "गुरु"

    rel_raja = get_relation_type(my_lord, raja_planet)
    rel_mantri = get_relation_type(my_lord, mantri_planet)
    rel_dhana = get_relation_type(my_lord, dhana_planet)

    # Calculate overall favorability score (0 to 100%)
    score = 50
    if "Own" in rel_raja or "मित्र" in rel_raja:
        score += 25
    elif "शत्रु" in rel_raja:
        score -= 15

    if "Own" in rel_mantri or "मित्र" in rel_mantri:
        score += 15
    elif "शत्रु" in rel_mantri:
        score -= 10

    if "Own" in rel_dhana or "मित्र" in rel_dhana:
        score += 10
    score = max(35, min(95, score))

    # Interpretations tailored to each Rashi
    career_impact = ""
    wealth_impact = ""
    health_impact = ""
    special_remedy = ""

    if score >= 80:
        verdict = "अति उत्तम व भाग्योदयकारी वर्ष (Golden Fortunate Year)"
        badge_class = "bg-emerald-100 text-emerald-950 border-emerald-400 font-black"
    elif score >= 65:
        verdict = "शुभ एवं प्रगतिशील वर्ष (Auspicious & Progressive Year)"
        badge_class = "bg-green-100 text-green-900 border-green-300 font-bold"
    else:
        verdict = "मध्यम फलदायी एवं संयम वर्ष (Moderate Year - Requires Effort)"
        badge_class = "bg-amber-100 text-amber-950 border-amber-300 font-bold"

    # Specific predictions based on Rashi Lord relationship with King Guru & Mantri Mangala
    if my_lord == "गुरु": # धनु, मीन
        career_impact = f"वर्ष के राजा स्वयं आपके राशि स्वामी गुरु देव हैं! शासन, प्रशासन, शिक्षा, न्यायिक व आध्यात्मिक क्षेत्र में शीर्ष सफलता और मान-सम्मान की प्राप्ति होगी।"
        wealth_impact = f"धनाधिपति भी गुरु होने से राजकोषीय व पारिवारिक धन में निरंतर वृद्धि होगी। दीर्घकालिक निवेश अत्यधिक लाभदायक सिद्ध होंगे।"
        health_impact = f"आरोग्य उत्तम रहेगा। सात्विक दिनचर्या व गुरु कृपा से मानसिक शांति एवं आध्यात्मिक तेज बना रहेगा।"
        special_remedy = f"गुरुवार को भगवान श्री हरि विष्णु को पीले पुष्प व चने की दाल अर्पित करें और गुरु गायत्री का जप करें।"
    elif my_lord == "मंगल": # मेष, वृश्चिक
        career_impact = f"वर्ष के मन्त्री स्वयं मंगल देव हैं और राजा गुरु आपके परम मित्र हैं! पराक्रम, साहस, पदोन्नति और नेतृत्व के नए अवसर मिलेंगे। विरोधी नतमस्तक होंगे।"
        wealth_impact = f"भूमि-भवन, रियल एस्टेट व पैतृक संपत्ति से अप्रत्याशित लाभ होगा। नए व्यवसाय में निवेश शुभ रहेगा।"
        health_impact = f"शरीर में ऊर्जा व उत्साह रहेगा। रक्तचाप या क्रोध पर नियंत्रण रखें, स्वास्थ्य अनुकूल रहेगा।"
        special_remedy = f"प्रति मंगलवार हनुमान चालीसा अथवा सुन्दरकाण्ड का पाठ करें और सिन्दूर का तिलक लगाएं।"
    elif my_lord == "सूर्य": # सिंह
        career_impact = f"राजा गुरु व मन्त्री मंगल दोनों आपके परम मित्र हैं! सरकारी कार्यों, उच्चाधिकारियों के सहयोग व राजनीति में आपकी प्रतिष्ठा चरम पर रहेगी।"
        wealth_impact = f"आर्थिक समृद्धि बढ़ेगी। सरकारी योजनाओं व पैतृक अनुबंधों से धन लाभ के उत्तम योग हैं।"
        health_impact = f"आत्मबल और जीवनी शक्ति प्रबल रहेगी। नेत्र व हृदय स्वस्थ रहेगा।"
        special_remedy = f"प्रातःकाल तांबे के पात्र से भगवान सूर्य नारायण को रोली-अक्षत युक्त अर्घ्य दें और आदित्य हृदय स्तोत्र का पाठ करें।"
    elif my_lord == "चन्द्र": # कर्क
        career_impact = f"राजा गुरु आपके परम मित्र हैं तथा सेनापति का पद चन्द्रमा को प्राप्त है! कार्यक्षेत्र में मान-सम्मान बढ़ेगा और नई जिम्मेदारियां मिलेंगी।"
        wealth_impact = f"धनेश गुरु की कृपा से संचित धन में वृद्धि होगी। मित्रों व वरिष्ठों के सहयोग से धन का प्रवाह बना रहेगा।"
        health_impact = f"मानसिक रूप से प्रसन्न और संतुष्ट रहेंगे। मौसमी कफ से बचाव रखें।"
        special_remedy = f"सोमवार को शिवलिंग पर कच्चा दूध व जल अर्पित करें और माता का चरण स्पर्श कर आशीर्वाद लें।"
    elif my_lord == "बुध": # मिथुन, कन्या
        career_impact = f"व्यापार, संचार, मीडिया, आईटी व वित्तीय क्षेत्र में आपकी बुद्धि का लोहा माना जाएगा। राजा गुरु के साथ सम-संबंध होने से परिश्रम का पूरा फल मिलेगा।"
        wealth_impact = f"व्यापारिक सौदों व बौद्धिक अनुबंधों से प्रचुर धन लाभ होगा। अनावश्यक खर्चे नियंत्रित रखें।"
        health_impact = f"स्नायु तंत्र (Nerves) व वाणी स्वस्थ रहेगी। संतुलित खान-पान और योग अपनाएं।"
        special_remedy = f"बुधवार को गणेश जी को 21 दूर्वा अर्पित करें और गाय को हरा चारा अथवा पालक खिलाएं।"
    elif my_lord == "शुक्र": # वृषभ, तुला
        career_impact = f"राजा गुरु के साथ धार्मिक मतभेद संभव है किन्तु कला, सौंदर्य, फैशन, वाहन व विलासिता से जुड़े कार्यों में विशेष सफलता मिलेगी।"
        wealth_impact = f"भौतिक सुख-सुविधाओं और नवीन संपत्ति की खरीदारी पर व्यय होगा। आर्थिक स्थिति सामान्य से बेहतर रहेगी।"
        health_impact = f"मधुमेह या खानपान से जुड़ी सावधानी रखें। नियमित व्यायाम को दिनचर्या में शामिल करें।"
        special_remedy = f"शुक्रवार को माता महालक्ष्मी को सफेद मिष्ठान्न का भोग लगाएं और श्री सूक्त का पाठ करें।"
    else: # शनि (मकर, कुम्भ)
        career_impact = f"राजा गुरु के साथ सम संबंध है। कठिन परिश्रम और निष्ठा से आपके सभी अटके काम पूरे होंगे। कर्मक्षेत्र में स्थिरता आएगी।"
        wealth_impact = f"अचल संपत्ति, निर्माण व स्थायी स्रोतों से नियमित आय बनी रहेगी। बिना सोचे-समझे सट्टा या जोखिम भरे निवेश से बचें।"
        health_impact = f"जोड़ों के दर्द व वायु विकार से बचाव रखें। नियमित दिनचर्या और विश्राम आवश्यक है।"
        special_remedy = f"शनिवार को पीपल के वृक्ष पर जल चढ़ाएं, सरसों के तेल का दीपक जलाएं और निर्धनों की सेवा करें।"

    return {
        "rashi_hi": rashi_name,
        "lord": my_lord,
        "score_percent": score,
        "verdict": verdict,
        "badge_class": badge_class,
        "raja": {"planet": raja_planet, "rel": rel_raja},
        "mantri": {"planet": mantri_planet, "rel": rel_mantri},
        "dhana": {"planet": dhana_planet, "rel": rel_dhana},
        "career_impact": career_impact,
        "wealth_impact": wealth_impact,
        "health_impact": health_impact,
        "remedy": special_remedy
    }

# Test
res = calculate_cabinet_personal_impact(0)
print("Mesh:", res["rashi_hi"], "Score:", res["score_percent"], "%")
print("Career:", res["career_impact"][:60])
print("Remedy:", res["remedy"])
