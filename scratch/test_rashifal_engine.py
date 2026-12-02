# -*- coding: utf-8 -*-
import datetime

# 12 RASHIS WITH CANONICAL VEDIC ATTRIBUTES
RASHIS_DATA = [
    {
        "id": 0, "hi": "मेष", "en": "Aries", "icon": "♈", "lord": "मंगल", "element": "अग्नि",
        "akshar": "चू, चे, चो, ला, ली, लू, ले, लो, अ", "akshar_en": "Chu, Che, Cho, La, Lee, Lu, Le, Lo, A",
        "base_color": "लाल अथवा सिंदूरी", "base_no": "1, 9", "base_remedy": "हनुमान चालीसा का पाठ करें व प्रातः सूर्य को अर्घ्य दें।"
    },
    {
        "id": 1, "hi": "वृषभ", "en": "Taurus", "icon": "♉", "lord": "शुक्र", "element": "पृथ्वी",
        "akshar": "ई, ऊ, ए, ओ, वा, वी, वू, वे, वो", "akshar_en": "I, U, E, O, Va, Vee, Vu, Ve, Vo",
        "base_color": "सफेद अथवा चमकीला क्रीम", "base_no": "2, 6", "base_remedy": "माता महालक्ष्मी की आराधना करें और इत्र का प्रयोग करें।"
    },
    {
        "id": 2, "hi": "मिथुन", "en": "Gemini", "icon": "♊", "lord": "बुध", "element": "वायु",
        "akshar": "का, की, कू, घ, ङ, छ, के, को, हा", "akshar_en": "Kaa, Kee, Koo, Gha, Ang, Chh, Ke, Ko, Haa",
        "base_color": "हरा अथवा हल्का तोतिया", "base_no": "5, 3", "base_remedy": "गणेश जी को 21 दूर्वा दल अर्पित करें व ॐ गं गणपतये नमः जपें।"
    },
    {
        "id": 3, "hi": "कर्क", "en": "Cancer", "icon": "♋", "lord": "चन्द्रमा", "element": "जल",
        "akshar": "ही, हू, हे, हो, डा, डी, डू, डे, डो", "akshar_en": "Hee, Hoo, He, Ho, Daa, Dee, Doo, De, Do",
        "base_color": "दूधिया सफेद अथवा मोती सा", "base_no": "2, 7", "base_remedy": "शिवलिंग पर जल या कच्चा दूध अर्पित करें और माता का आशीर्वाद लें।"
    },
    {
        "id": 4, "hi": "सिंह", "en": "Leo", "icon": "♌", "lord": "सूर्य", "element": "अग्नि",
        "akshar": "मा, मी, मू, मे, मो, टा, टी, टू, टे", "akshar_en": "Maa, Mee, Moo, Me, Mo, Taa, Tee, Too, Te",
        "base_color": "केसरिया अथवा गहरा लाल", "base_no": "1, 5", "base_remedy": "तांबे के लोटे में रोली-अक्षत डालकर भगवान सूर्य नारायण को अर्घ्य दें।"
    },
    {
        "id": 5, "hi": "कन्या", "en": "Virgo", "icon": "♍", "lord": "बुध", "element": "पृथ्वी",
        "akshar": "टो, पा, पी, पू, ष, ण, ठ, पे, पो", "akshar_en": "To, Paa, Pee, Poo, Sha, Na, Tha, Pe, Po",
        "base_color": "गहरा हरा अथवा पन्ना रंग", "base_no": "5, 8", "base_remedy": "गाय को हरा चारा खिलाएं और तुलसी के समक्ष घी का दीपक जलाएं।"
    },
    {
        "id": 6, "hi": "तुला", "en": "Libra", "icon": "♎", "lord": "शुक्र", "element": "वायु",
        "akshar": "रा, री, रू, रे, रो, ता, ती, तू, ते", "akshar_en": "Raa, Ree, Roo, Re, Ro, Taa, Tee, Too, Te",
        "base_color": "गुलाबी अथवा सिल्वर", "base_no": "6, 7", "base_remedy": "कन्याओं को सफेद मिष्ठान्न या फल भेंट करें व ॐ शुं शुक्राय नमः जपें।"
    },
    {
        "id": 7, "hi": "वृश्चिक", "en": "Scorpio", "icon": "♏", "lord": "मंगल", "element": "जल",
        "akshar": "तो, ना, नी, नू, ने, नो, या, यी, यू", "akshar_en": "To, Naa, Nee, Noo, Ne, No, Yaa, Yee, Yoo",
        "base_color": "गहरा लाल अथवा मैरून", "base_no": "9, 4", "base_remedy": "सुन्दरकाण्ड का पाठ करें या हनुमान जी को सिन्दूर अर्पित करें।"
    },
    {
        "id": 8, "hi": "धनु", "en": "Sagittarius", "icon": "♐", "lord": "गुरु", "element": "अग्नि",
        "akshar": "ये, यो, भा, भी, भू, धा, फा, ढा, भे", "akshar_en": "Ye, Yo, Bhaa, Bhee, Bhoo, Dhaa, Phaa, Dhaa, Bhe",
        "base_color": "पीला अथवा हल्दी सा पीला", "base_no": "3, 9", "base_remedy": "विष्णु सहस्रनाम या ॐ बृं बृहस्पतये नमः का जप करें।"
    },
    {
        "id": 9, "hi": "मकर", "en": "Capricorn", "icon": "♑", "lord": "शनि", "element": "पृथ्वी",
        "akshar": "भो, जा, जी, खी, खू, खे, खो, गा, गी", "akshar_en": "Bho, Jaa, Jee, Khee, Khoo, Khe, Kho, Gaa, Gee",
        "base_color": "नीला अथवा स्लेटी", "base_no": "8, 4", "base_remedy": "पीपल के वृक्ष पर जल चढ़ाएं और सांयकाल सरसों के तेल का दीपक जलाएं।"
    },
    {
        "id": 10, "hi": "कुम्भ", "en": "Aquarius", "icon": "♒", "lord": "शनि", "element": "वायु",
        "akshar": "गू, गे, गो, सा, सी, सू, से, सो, दा", "akshar_en": "Goo, Ge, Go, Saa, See, Soo, Se, So, Daa",
        "base_color": "आसमानी अथवा गहरा नीला", "base_no": "8, 7", "base_remedy": "शनि चालीसा का पाठ करें और किसी असहाय या मजदूर की सहायता करें।"
    },
    {
        "id": 11, "hi": "मीन", "en": "Pisces", "icon": "♓", "lord": "गुरु", "element": "जल",
        "akshar": "दी, दू, थ, झ, ञ, दे, दो, चा, ची", "akshar_en": "Dee, Doo, Tha, Jha, Nya, De, Do, Chaa, Chee",
        "base_color": "स्वर्ण पीला अथवा नारंगी", "base_no": "3, 12", "base_remedy": "माथे पर केसर अथवा चंदन का तिलक लगाएं और गुरुजनों का आशीर्वाद लें।"
    }
]

# WEEKDAY ENERGIES
VARA_BLESSINGS = {
    0: {"planet": "सूर्य", "focus": "आत्मविश्वास, सरकारी कार्य, पिता व मान-सम्मान"},
    1: {"planet": "चन्द्र", "focus": "मानसिक शांति, जल तत्व, यात्रा व पारिवारिक सौहार्द"},
    2: {"planet": "मंगल", "focus": "ऊर्जा, पराक्रम, भूमि-भवन व साहस"},
    3: {"planet": "बुध", "focus": "व्यापार, वाणी, संवाद, गणित व बुद्धि"},
    4: {"planet": "गुरु", "focus": "ज्ञान, धर्म, धन लाभ, शिक्षा व वरिष्ठों का सहयोग"},
    5: {"planet": "शुक्र", "focus": "सौंदर्य, कला, प्रेम, भौतिक सुख व वाहन"},
    6: {"planet": "शनि", "focus": "अनुशासन, कर्म, न्याय, धैर्य व अचल संपत्ति"}
}

def generate_dynamic_rashifal(moon_rashi_idx, vara_idx=1, nak_idx=0, target_date="2026-11-25"):
    results = []
    vara_info = VARA_BLESSINGS.get(vara_idx, VARA_BLESSINGS[0])

    for r_idx, r in enumerate(RASHIS_DATA):
        # House from Janma Rashi to Transit Moon
        house = ((moon_rashi_idx - r_idx) % 12) + 1
        
        # Day harmony: Is today's weekday ruled by this sign's lord or a friend?
        is_lord_day = (r["lord"] == vara_info["planet"])
        
        # Determine status
        if house in (3, 6, 11):
            status = "अति उत्तम व शुभ"
            status_class = "bg-emerald-100 text-emerald-950 border-emerald-300 font-extrabold"
            is_ashtama = False
        elif house in (1, 2, 5, 7, 9, 10):
            status = "शुभ फलदायी"
            status_class = "bg-green-100 text-green-900 border-green-300 font-bold"
            is_ashtama = False
        elif house == 8:
            status = "अष्टम चन्द्र (सतर्कता)"
            status_class = "bg-red-100 text-red-950 border-red-300 font-extrabold ring-1 ring-red-400"
            is_ashtama = True
        elif house in (4, 12):
            status = "मध्यम (धैर्य रखें)"
            status_class = "bg-amber-100 text-amber-950 border-amber-300 font-medium"
            is_ashtama = False
        else:
            status = "सामान्य"
            status_class = "bg-blue-50 text-blue-900 border-blue-200"
            is_ashtama = False

        # Build specific 4-domain authentic predictions
        career_text = ""
        finance_text = ""
        family_text = ""
        health_text = ""

        # House 1 (Janma Chandra)
        if house == 1:
            career_text = f"कार्यक्षेत्र में आपकी मौलिक सोच और नेतृत्व क्षमता की सराहना होगी। सहकर्मियों के साथ तालमेल बनाकर चलें।"
            finance_text = f"अनावश्यक खर्चों पर नियंत्रण रखें। नए वित्तीय निवेश की योजना बनाने के लिए दिन उत्तम है।"
            family_text = f"परिवार में आपका मान-सम्मान बना रहेगा। जीवनसाथी के साथ सामंजस्यपूर्ण बातचीत होगी।"
            health_text = f"मानसिक चंचलता रह सकती है। ध्यान, योग अथवा प्रातः भ्रमण से ऊर्जा संतुलित रहेगी।"
        # House 2 (Dhana)
        elif house == 2:
            career_text = f"व्यापारिक सौदों और व्यावसायिक बातचीत में आपकी वाणी का गहरा प्रभाव पड़ेगा। अटका काम आगे बढ़ेगा।"
            finance_text = f"आकस्मिक धन प्राप्ति अथवा पूर्व में किए गए निवेश से लाभ के योग बन रहे हैं।"
            family_text = f"घर-परिवार में किसी मांगलिक विषय पर चर्चा हो सकती है। सगे-संबंधियों का सहयोग मिलेगा।"
            health_text = f"खान-पान में सात्विकता रखें। वाणी में मिठास बनाए रखें, गले से जुड़ी छोटी समस्या दूर होगी।"
        # House 3 (Sahasa & Parakram)
        elif house == 3:
            career_text = f"पराक्रम और आत्मविश्वास में जबरदस्त वृद्धि होगी। लंबे समय से रुका हुआ व्यावसायिक कार्य गति पकड़ेगा।"
            finance_text = f"आर्थिक स्थिति में सुधार होगा। नए व्यावसायिक अनुबंध से भविष्य में बड़ा मुनाफा संभव है।"
            family_text = f"छोटे भाई-बहनों और मित्रों का भरपूर समर्थन मिलेगा। किसी मनोरंजक यात्रा का योग है।"
            health_text = f"शरीर में नई स्फूर्ति और चुस्ती बनी रहेगी। उत्साह के साथ सभी काम संपन्न होंगे।"
        # House 4 (Sukha & Matru)
        elif house == 4:
            career_text = f"कार्यस्थल पर काम का दबाव महसूस हो सकता है। धैर्य रखें और वाद-विवाद से पूरी तरह दूर रहें।"
            finance_text = f"घर के साजो-सामान या वाहन से संबंधित खर्च सामने आ सकते हैं। बजट का विशेष ध्यान रखें।"
            family_text = f"माताजी के स्वास्थ्य का विशेष ध्यान रखें। घरेलू वातावरण में शांति और समझदारी बनाए रखें।"
            health_text = f"छाती या पेट में भारीपन हो सकता है। हल्का व सुपाच्य भोजन लें और पर्याप्त नींद लें।"
        # House 5 (Buddhi & Santan)
        elif house == 5:
            career_text = f"विद्यार्थियों और शोध-कार्य से जुड़े लोगों के लिए श्रेष्ठ दिन है। बुद्धिबल से जटिल समस्याओं का समाधान होगा।"
            finance_text = f"शेयर बाजार या जोखिम भरे निवेश में बिना सोचे-समझे कदम न उठाएं। आय के स्रोत बने रहेंगे।"
            family_text = f"संतान पक्ष से कोई सुखद समाचार प्राप्त हो सकता है। प्रेम संबंधों में मधुरता बढ़ेगी।"
            health_text = f"मानसिक रूप से प्रसन्न रहेंगे। रचनात्मक कार्यों में समय बिताने से मन प्रफुल्लित रहेगा।"
        # House 6 (Shatru-Rina Mukti)
        elif house == 6:
            career_text = f"प्रतियोगियों और गुप्त शत्रुओं पर आपका दबदबा रहेगा। कोर्ट-कचहरी या विवादित मामलों में राहत मिलेगी।"
            finance_text = f"पुराने कर्ज से मुक्ति या उधारी का धन वापस मिलने की प्रबल संभावना है। आर्थिक पक्ष मजबूत होगा।"
            family_text = f"मामा पक्ष या ननिहाल से सहयोग मिल सकता है। सामाजिक प्रतिष्ठा में वृद्धि होगी।"
            health_text = f"पुरानी किसी बीमारी में उल्लेखनीय सुधार होगा। दिनभर चुस्ती-फुर्ती महसूस करेंगे।"
        # House 7 (Jaya & Sajhedari)
        elif house == 7:
            career_text = f"साझेदारी के व्यवसाय में नया अवसर मिलेगा। व्यापारिक संपर्कों का दायरा बढ़ेगा और लाभ होगा।"
            finance_text = f"ग्राहकों या पार्टनर्स के सहयोग से धन का प्रवाह उत्तम रहेगा। नए सौदे लाभदायक रहेंगे।"
            family_text = f"दाम्पत्य जीवन में प्रेम और परस्पर समझ बढ़ेगी। जीवनसाथी की सलाह से महत्वपूर्ण निर्णय सफल रहेगा।"
            health_text = f"स्वास्थ्य सामान्य रहेगा। जल का अधिक सेवन करें और मौसम के अनुरूप दिनचर्या रखें।"
        # House 8 (Ashtama Chandra - Alert)
        elif house == 8:
            career_text = f"कार्यक्षेत्र में सतर्कता बरतें। किसी पर भी आंख मूंदकर भरोसा न करें, कागजी कार्यवाही स्वयं जांचें।"
            finance_text = f"आर्थिक लेन-देन में विशेष सावधानी रखें। उधार देने से बचें और जोखिम भरे निर्णय कल पर टालें।"
            family_text = f"पारिवारिक बातचीत में कटु शब्दों से बचें। बड़ों की राय का सम्मान करें और शांति बनाए रखें।"
            health_text = f"वाहन सावधानी से चलाएं। चोट-चपेट से बचें और तनाव से दूर रहने के लिए महामृत्युंजय जपें।"
        # House 9 (Bhagya & Dharma)
        elif house == 9:
            career_text = f"भाग्य का पूर्ण साथ मिलेगा। उच्च अधिकारियों व वरिष्ठों का सहयोग आपके पक्ष में रहेगा।"
            finance_text = f"दूरगामी निवेश फलदायी रहेंगे। धार्मिक व परोपकारी कार्यों में धन व्यय होने से आत्मसंतोष मिलेगा।"
            family_text = f"पिता और गुरुजनों का स्नेह व आशीर्वाद प्राप्त होगा। किसी तीर्थ या धार्मिक स्थल की यात्रा संभव है।"
            health_text = f"मानसिक शांति व आध्यात्मिक ऊर्जा का अनुभव होगा। स्वास्थ्य उत्तम बना रहेगा।"
        # House 10 (Karma & Pratishtha)
        elif house == 10:
            career_text = f"कर्मक्षेत्र में आपके मान-सम्मान और प्रभुत्व में भारी वृद्धि होगी। पदोन्नति या नई जिम्मेदारी के योग हैं।"
            finance_text = f"व्यापार में नया अनुबंध लाभ देगा। कार्य के अनुरूप उचित आर्थिक प्रतिफल प्राप्त होगा।"
            family_text = f"परिवार में आपका निर्णय सर्वोपरि माना जाएगा। पिता के साथ संबंधों में प्रगाढ़ता आएगी।"
            health_text = f"कार्यभार अधिक रहने से शारीरिक थकान हो सकती है। समय पर विश्राम करना न भूलें।"
        # House 11 (Labha & Sarva Siddhi)
        elif house == 11:
            career_text = f"सर्वतोमुखी सफलता का स्वर्णिम अवसर है। पूर्व में किए गए कठिन परिश्रम का अब भरपूर मीठा फल मिलेगा।"
            finance_text = f"आकस्मिक धन लाभ, पदोन्नति या व्यापार में अप्रत्याशित मुनाफा होने के प्रबल योग हैं।"
            family_text = f"मित्रों और वरिष्ठ जनों का भरपूर सहयोग मिलेगा। परिवार में उत्सव और उल्लास का माहौल रहेगा।"
            health_text = f"मन और शरीर दोनों पूर्ण रूप से प्रसन्न और ऊर्जावान रहेंगे। दिन उत्तम रहेगा।"
        # House 12 (Vyaya & Moksha)
        elif house == 12:
            career_text = f"विदेशी संपर्कों, आयात-निर्यात या दूरस्थ स्थानों से जुड़े कार्यों में अप्रत्याशित सफलता मिल सकती है।"
            finance_text = f"व्यर्थ के खर्चों और खरीदारी पर लगाम रखें। आकस्मिक यात्रा पर व्यय होने की संभावना है।"
            family_text = f"किसी गलतफहमी से पारिवारिक माहौल प्रभावित न होने दें। शांत रहकर बातचीत से बात सुलझाएं।"
            health_text = f"अनिद्रा या आंखों में थकान रह सकती है। रात्रि में जल्दी सोने का नियम बनाएं।"

        # Day Lord special touch
        special_touch = ""
        if is_lord_day:
            special_touch = f" ⭐ आज {vara_info['planet']}वार आपके राशि स्वामी का दिन होने से आपका आत्मबल व प्रभाव विशेष रूप से प्रभावी रहेगा।"

        phal_summary_hi = f"{career_text} {finance_text}{special_touch}"
        
        results.append({
            "rashi_hi": r["hi"],
            "rashi_en": r["en"],
            "icon": r["icon"],
            "lord": r["lord"],
            "element": r["element"],
            "akshar": r["akshar"],
            "akshar_en": r["akshar_en"],
            "house": house,
            "house_desc_hi": f"{house}वाँ भाव (गोचर)",
            "house_desc_en": f"House {house} Transit",
            "status": status,
            "status_class": status_class,
            "is_ashtama": is_ashtama,
            "phal_hi": phal_summary_hi,
            "career_hi": career_text,
            "finance_hi": finance_text,
            "family_hi": family_text,
            "health_hi": health_text,
            "lucky_color": r["base_color"],
            "lucky_no": r["base_no"],
            "remedy": r["base_remedy"]
        })
    return results

# Test run
out = generate_dynamic_rashifal(1, vara_idx=3, nak_idx=4)
print("Mesh sample:", out[0]["rashi_hi"], "House:", out[0]["house"])
print("Phal:", out[0]["phal_hi"])
print("Lucky Color:", out[0]["lucky_color"])
print("Remedy:", out[0]["remedy"])
print("\nVrishabh sample:", out[1]["rashi_hi"], "House:", out[1]["house"])
print("Phal:", out[1]["phal_hi"])
print("Lucky Color:", out[1]["lucky_color"])
