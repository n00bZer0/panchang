# -*- coding: utf-8 -*-
with open("drik_core_engine.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace compute_daily_gochar_phal in drik_core_engine.py
old_func_pos = text.find("def compute_daily_gochar_phal")
# Find end of function
old_func = text[old_func_pos:]

new_func = """def compute_daily_gochar_phal(moon_rashi_idx: int, vara_idx: int = 0, nak_idx: int = 0, date_str: str = None) -> List[Dict[str, Any]]:
    \"\"\"
    Computes Authentic Vedic Daily Rashifal (12 Rashis) based on:
    1. Gochar House transit of Chandra (1 to 12 from Janma Rashi).
    2. Rashi Lord (राशि स्वामी) & natural element nature.
    3. Day Lord (वार स्वामी) planetary harmony & blessings.
    4. Four distinct life pillars: Career/Business, Finance, Family/Love, and Health.
    5. Canonical Vedic Lucky Colors, Lucky Numbers & Deity Remedies.
    \"\"\"
    VARA_LORDS = {
        0: {"planet": "सूर्य", "name": "रविवार"},
        1: {"planet": "चन्द्र", "name": "सोमवार"},
        2: {"planet": "मंगल", "name": "मंगलवार"},
        3: {"planet": "बुध", "name": "बुधवार"},
        4: {"planet": "गुरु", "name": "गुरुवार"},
        5: {"planet": "शुक्र", "name": "शुक्रवार"},
        6: {"planet": "शनि", "name": "शनिवार"}
    }
    
    RASHI_PRESETS = [
        {
            "id": 0, "hi": "मेष", "en": "Aries", "icon": "♈", "lord": "मंगल", "element": "अग्नि",
            "akshar": "चू, चे, चो, ला, ली, लू, ले, लो, अ", "akshar_en": "Chu, Che, Cho, La, Lee, Lu, Le, Lo, A",
            "color": "लाल अथवा सिंदूरी", "no": "1, 9", "remedy": "हनुमान चालीसा का पाठ करें व प्रातः सूर्य को अर्घ्य दें।"
        },
        {
            "id": 1, "hi": "वृषभ", "en": "Taurus", "icon": "♉", "lord": "शुक्र", "element": "पृथ्वी",
            "akshar": "ई, ऊ, ए, ओ, वा, वी, वू, वे, वो", "akshar_en": "I, U, E, O, Va, Vee, Vu, Ve, Vo",
            "color": "सफेद अथवा चमकीला क्रीम", "no": "2, 6", "remedy": "माता महालक्ष्मी की आराधना करें और इत्र का प्रयोग करें।"
        },
        {
            "id": 2, "hi": "मिथुन", "en": "Gemini", "icon": "♊", "lord": "बुध", "element": "वायु",
            "akshar": "का, की, कू, घ, ङ, छ, के, को, हा", "akshar_en": "Kaa, Kee, Koo, Gha, Ang, Chh, Ke, Ko, Haa",
            "color": "हरा अथवा हल्का तोतिया", "no": "5, 3", "remedy": "गणेश जी को 21 दूर्वा दल अर्पित करें व ॐ गं गणपतये नमः जपें।"
        },
        {
            "id": 3, "hi": "कर्क", "en": "Cancer", "icon": "♋", "lord": "चन्द्रमा", "element": "जल",
            "akshar": "ही, हू, हे, हो, डा, डी, डू, डे, डो", "akshar_en": "Hee, Hoo, He, Ho, Daa, Dee, Doo, De, Do",
            "color": "दूधिया सफेद अथवा मोती सा", "no": "2, 7", "remedy": "शिवलिंग पर जल या कच्चा दूध अर्पित करें और माता का आशीर्वाद लें।"
        },
        {
            "id": 4, "hi": "सिंह", "en": "Leo", "icon": "♌", "lord": "सूर्य", "element": "अग्नि",
            "akshar": "मा, मी, मू, मे, मो, टा, टी, टू, टे", "akshar_en": "Maa, Mee, Moo, Me, Mo, Taa, Tee, Too, Te",
            "color": "केसरिया अथवा गहरा लाल", "no": "1, 5", "remedy": "तांबे के लोटे में रोली-अक्षत डालकर भगवान सूर्य नारायण को अर्घ्य दें।"
        },
        {
            "id": 5, "hi": "कन्या", "en": "Virgo", "icon": "♍", "lord": "बुध", "element": "पृथ्वी",
            "akshar": "टो, पा, पी, पू, ष, ण, ठ, पे, पो", "akshar_en": "To, Paa, Pee, Poo, Sha, Na, Tha, Pe, Po",
            "color": "गहरा हरा अथवा पन्ना रंग", "no": "5, 8", "remedy": "गाय को हरा चारा खिलाएं और तुलसी के समक्ष घी का दीपक जलाएं।"
        },
        {
            "id": 6, "hi": "तुला", "en": "Libra", "icon": "♎", "lord": "शुक्र", "element": "वायु",
            "akshar": "रा, री, रू, रे, रो, ता, ती, तू, ते", "akshar_en": "Raa, Ree, Roo, Re, Ro, Taa, Tee, Too, Te",
            "color": "गुलाबी अथवा सिल्वर", "no": "6, 7", "remedy": "कन्याओं को सफेद मिष्ठान्न या फल भेंट करें व ॐ शुं शुक्राय नमः जपें।"
        },
        {
            "id": 7, "hi": "वृश्चिक", "en": "Scorpio", "icon": "♏", "lord": "मंगल", "element": "जल",
            "akshar": "तो, ना, नी, नू, ने, नो, या, यी, यू", "akshar_en": "To, Naa, Nee, Noo, Ne, No, Yaa, Yee, Yoo",
            "color": "गहरा लाल अथवा मैरून", "no": "9, 4", "remedy": "सुन्दरकाण्ड का पाठ करें या हनुमान जी को सिन्दूर अर्पित करें।"
        },
        {
            "id": 8, "hi": "धनु", "en": "Sagittarius", "icon": "♐", "lord": "गुरु", "element": "अग्नि",
            "akshar": "ये, यो, भा, भी, भू, धा, फा, ढा, भे", "akshar_en": "Ye, Yo, Bhaa, Bhee, Bhoo, Dhaa, Phaa, Dhaa, Bhe",
            "color": "पीला अथवा हल्दी सा पीला", "no": "3, 9", "remedy": "विष्णु सहस्रनाम या ॐ बृं बृहस्पतये नमः का जप करें।"
        },
        {
            "id": 9, "hi": "मकर", "en": "Capricorn", "icon": "♑", "lord": "शनि", "element": "पृथ्वी",
            "akshar": "भो, जा, जी, खी, खू, खे, खो, गा, गी", "akshar_en": "Bho, Jaa, Jee, Khee, Khoo, Khe, Kho, Gaa, Gee",
            "color": "नीला अथवा स्लेटी", "no": "8, 4", "remedy": "पीपल के वृक्ष पर जल चढ़ाएं और सांयकाल सरसों के तेल का दीपक जलाएं।"
        },
        {
            "id": 10, "hi": "कुम्भ", "en": "Aquarius", "icon": "♒", "lord": "शनि", "element": "वायु",
            "akshar": "गू, गे, गो, सा, सी, सू, से, सो, दा", "akshar_en": "Goo, Ge, Go, Saa, See, Soo, Se, So, Daa",
            "color": "आसमानी अथवा गहरा नीला", "no": "8, 7", "remedy": "शनि चालीसा का पाठ करें और किसी असहाय या मजदूर की सहायता करें।"
        },
        {
            "id": 11, "hi": "मीन", "en": "Pisces", "icon": "♓", "lord": "गुरु", "element": "जल",
            "akshar": "दी, दू, थ, झ, ञ, दे, दो, चा, ची", "akshar_en": "Dee, Doo, Tha, Jha, Nya, De, Do, Chaa, Chee",
            "color": "स्वर्ण पीला अथवा नारंगी", "no": "3, 12", "remedy": "माथे पर केसर अथवा चंदन का तिलक लगाएं और गुरुजनों का आशीर्वाद लें।"
        }
    ]

    current_day_lord = VARA_LORDS.get(vara_idx, VARA_LORDS[0])["planet"]
    results = []

    for r_idx, r in enumerate(RASHI_PRESETS):
        house = ((moon_rashi_idx - r_idx) % 12) + 1
        is_lord_day = (r["lord"] == current_day_lord)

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

        if house == 1:
            career_hi = f"कार्यक्षेत्र में आपकी मौलिक सोच और नेतृत्व क्षमता की सराहना होगी। सहकर्मियों के साथ सामंजस्य बनाकर चलें।"
            finance_hi = f"अनावश्यक खर्चों पर नियंत्रण रखें। नई वित्तीय योजना बनाने के लिए दिन अनुकूल है।"
            family_hi = f"परिवार में आपका मान-सम्मान बना रहेगा। जीवनसाथी से विचार-विमर्श करके निर्णय लें।"
            health_hi = f"मानसिक चंचलता रह सकती है। ध्यान अथवा योग से एकाग्रता और ऊर्जा बनी रहेगी।"
        elif house == 2:
            career_hi = f"व्यापारिक सौदों व व्यावसायिक वार्ता में आपकी वाणी का प्रभाव दिखेगा। रुका कार्य आगे बढ़ेगा।"
            finance_hi = f"आकस्मिक धन लाभ व पूर्व निवेश से मुनाफे के प्रबल योग हैं। बैंक बैलेंस मजबूत होगा।"
            family_hi = f"कुटुम्ब में सौहार्द रहेगा। किसी मांगलिक आयोजन की रूपरेखा बन सकती है।"
            health_hi = f"खानपान में सात्विकता रखें। मीठी वाणी बोलें, स्वास्थ्य सामान्य व अनुकूल रहेगा।"
        elif house == 3:
            career_hi = f"पराक्रम और आत्मविश्वास में जबरदस्त वृद्धि होगी। साहसिक निर्णयों से व्यापार में सफलता मिलेगी।"
            finance_hi = f"आर्थिक स्थिति में सुधार होगा। नए व्यावसायिक संपर्कों से भविष्य में बड़ा लाभ होगा।"
            family_hi = f"छोटे भाई-बहनों व मित्रों का भरपूर सहयोग मिलेगा। किसी मनोरंजक यात्रा के योग हैं।"
            health_hi = f"शरीर में नई स्फूर्ति व उत्साह बना रहेगा। दिनभर ताजगी महसूस करेंगे।"
        elif house == 4:
            career_hi = f"कार्यस्थल पर काम का बोझ महसूस हो सकता है। धैर्य रखें व जल्दबाजी में कोई निर्णय न लें।"
            finance_hi = f"घरेलू सुख-सुविधाओं या वाहन पर खर्च हो सकता है। बजट का संतुलन बनाए रखें।"
            family_hi = f"माताजी के स्वास्थ्य का विशेष ध्यान रखें। पारिवारिक संवाद में सौम्यता बरतें।"
            health_hi = f"थकान या मानसिक बेचैनी रह सकती है। पर्याप्त विश्राम और सुपाच्य भोजन लें।"
        elif house == 5:
            career_hi = f"बौद्धिक कार्यों, शिक्षा व रचनात्मक योजनाओं के लिए दिन अति उत्तम है। यश की प्राप्ति होगी।"
            finance_hi = f"जोखिम भरे वित्तीय फैसलों में अनुभवी लोगों की सलाह अवश्य लें। नियमित आय ठीक रहेगी।"
            family_hi = f"संतान पक्ष से हर्षवर्धक समाचार मिलेगा। प्रेम संबंधों में प्रगाढ़ता और विश्वास बढ़ेगा।"
            health_hi = f"मन प्रसन्न रहेगा। रचनात्मक अभिरुचियों में समय बिताने से तनाव दूर होगा।"
        elif house == 6:
            career_hi = f"प्रतियोगियों और गुप्त शत्रुओं पर आपका प्रभाव रहेगा। कानूनी व विवादित मामलों में राहत मिलेगी।"
            finance_hi = f"पुराने कर्ज या उधारी का धन वापस मिलने की पूरी संभावना है। आर्थिक पक्ष मजबूत होगा।"
            family_hi = f"मातृ पक्ष से सहयोग मिल सकता है। सामाजिक दायरा बढ़ेगा व सम्मान मिलेगा।"
            health_hi = f"पुरानी किसी शारीरिक परेशानी में उल्लेखनीय सुधार होगा। ऊर्जा का स्तर ऊंचा रहेगा।"
        elif house == 7:
            career_hi = f"साझेदारी के काम में विशेष लाभ होगा। नए व्यावसायिक अनुबंध या क्लाइंट मिलने के योग हैं।"
            finance_hi = f"व्यापार में नकदी का प्रवाह अच्छा रहेगा। किए गए सौदे भविष्य में बड़ा लाभ देंगे।"
            family_hi = f"दांपत्य जीवन में मधुरता व परस्पर समझ बढ़ेगी। जीवनसाथी का भरपूर सहयोग मिलेगा।"
            health_hi = f"स्वास्थ्य उत्तम रहेगा। जल का प्रचुर मात्रा में सेवन करें व दिनचर्या नियमित रखें।"
        elif house == 8:
            career_hi = f"कार्यक्षेत्र में पूरी सतर्कता बरतें। कागजी औपचारिकताओं की स्वयं जांच करें और विवादों से बचें।"
            finance_hi = f"आर्थिक लेन-देन में सावधानी रखें। उधार देने से बचें और जोखिम भरे निवेश टालें।"
            family_hi = f"पारिवारिक बातचीत में संयम रखें। बड़ों के अनुभवों का सम्मान करें व धैर्य बनाए रखें।"
            health_hi = f"वाहन सावधानी से चलाएं। चोट-चपेट से बचें और महामृत्युंजय मंत्र का स्मरण करें।"
        elif house == 9:
            career_hi = f"भाग्य का पूर्ण समर्थन मिलेगा। वरिष्ठ अधिकारियों व मार्गदर्शकों का स्नेह आपके पक्ष में रहेगा।"
            finance_hi = f"दीर्घकालिक निवेश लाभदायक सिद्ध होंगे। धार्मिक व परोपकारी कार्यों में धन व्यय होगा।"
            family_hi = f"पिता व गुरुजनों का आशीर्वाद मिलेगा। किसी तीर्थ यात्रा या देव दर्शन की योजना बनेगी।"
            health_hi = f"मानसिक शांति व आध्यात्मिक ऊर्जा का अनुभव होगा। शारीरिक स्वास्थ्य श्रेष्ठ रहेगा।"
        elif house == 10:
            career_hi = f"कर्मक्षेत्र में आपके मान-सम्मान व प्रतिष्ठा में वृद्धि होगी। पदोन्नति या नई जिम्मेदारी संभव है।"
            finance_hi = f"किए गए परिश्रम का उत्तम आर्थिक प्रतिफल मिलेगा। व्यावसायिक प्रतिष्ठा में इजाफा होगा।"
            family_hi = f"पिता और कुल के वरिष्ठों के साथ संबंध मधुर रहेंगे। घर में आपकी बात को महत्व मिलेगा।"
            health_hi = f"कार्यभार अधिक रहने से शाम को थकान संभव है। समय पर भोजन व विश्राम अवश्य लें।"
        elif house == 11:
            career_hi = f"सर्वतोमुखी लाभ और सफलता का दिन है। महत्वाकांक्षी योजनाओं में मनोवांछित फल प्राप्त होगा।"
            finance_hi = f"आकस्मिक धन लाभ या पुराने निवेश से बड़ा मुनाफा मिलने के प्रबल योग बन रहे हैं।"
            family_hi = f"मित्रों और वरिष्ठ जनों का भरपूर स्नेह मिलेगा। घर-परिवार में प्रसन्नता का वातावरण रहेगा।"
            health_hi = f"शरीर और मन दोनों पूर्णतः ऊर्जावान रहेंगे। स्वास्थ्य अत्यंत अनुकूल रहेगा।"
        else: # 12
            career_hi = f"दूरस्थ स्थानों, विदेशी संपर्कों या ऑनलाइन कार्यों से जुड़े लोगों को अप्रत्याशित सफलता मिलेगी।"
            finance_hi = f"व्यर्थ के खर्चों पर अंकुश लगाएं। किसी जरूरी कार्य पर आकस्मिक धन खर्च हो सकता है।"
            family_hi = f"पारिवारिक बातचीत में किसी भी गलतफहमी को तुरंत दूर करें। शांत दृष्टिकोण अपनाएं।"
            health_hi = f"आंखों में थकान या अनिद्रा रह सकती है। स्क्रीन समय कम करें और समय पर सोएं।"

        day_touch = f" ⭐ आज {current_day_lord}वार आपके राशि स्वामी का दिन होने से विशेष प्रभाव रहेगा।" if is_lord_day else ""
        phal_full_hi = f"{career_hi} {finance_hi}{day_touch}"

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
            "phal_hi": phal_full_hi,
            "career_hi": career_hi,
            "finance_hi": finance_hi,
            "family_hi": family_hi,
            "health_hi": health_hi,
            "lucky_color": r["color"],
            "lucky_no": r["no"],
            "remedy": r["remedy"]
        })
    return results
"""

text = text[:old_func_pos] + new_func
with open("drik_core_engine.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Updated drik_core_engine.py with authentic dynamic Rashifal engine!")
