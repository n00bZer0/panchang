# -*- coding: utf-8 -*-
"""
Pure Rules Master Table (शुद्ध नियम मास्टर टेबल)
93 Canonical Vedic Festival & Vrat Astronomical Rules
Based on classical Dharmashastra:
Dharma Sindhu, Nirnaya Sindhu, Purushartha Chintamani, and Vratraj.
"""

from datetime import datetime, timedelta, date as date_obj
import math
import ephem
import pytz

# 12 Purnimanta Month Indices: 0=Chaitra ... 11=Phalguna
MONTH_NAME_TO_IDX = {
    'चैत्र': 0, 'वैशाख': 1, 'ज्येष्ठ': 2, 'आषाढ़': 3,
    'श्रावण': 4, 'भाद्रपद': 5, 'आश्विन': 6, 'कार्तिक': 7,
    'मार्गशीर्ष': 8, 'पौष': 9, 'माघ': 10, 'फाल्गुन': 11
}

MONTH_IDX_TO_NAME = {v: k for k, v in MONTH_NAME_TO_IDX.items()}

# Complete 93 Canonical Rules Definition
PURE_MASTER_RULES = [
    {
        "id": 1, "name_hi": "चैत्र नवरात्रि प्रारम्भ / गुड़ी पड़वा", "name_en": "Chaitra Navratri / Gudi Padwa",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 1, "tithi_idx": 0,
        "vyapti": "udaya", "logic": "उदया तिथि; तिथि क्षय होने पर जिस दिन शुरू हो, वृद्धि होने पर पहला दिन।",
        "category": "Major", "icon": "🚩"
    },
    {
        "id": 2, "name_hi": "गणगौर / मत्स्य जयंती", "name_en": "Gangaur / Matsya Jayanti",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 3, "tithi_idx": 2,
        "vyapti": "aparahna", "logic": "अपराह्न व्यापिनी; दोपहर के बाद तृतीया तिथि होनी चाहिए।",
        "category": "Festival", "icon": "🌸"
    },
    {
        "id": 3, "name_hi": "श्री राम नवमी", "name_en": "Rama Navami",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 9, "tithi_idx": 8,
        "vyapti": "madhyahna", "logic": "मध्याह्न व्यापिनी; दोपहर (मध्याह्न काल) में नवमी तिथि अनिवार्य।",
        "category": "Major", "icon": "🏹"
    },
    {
        "id": 4, "name_hi": "कामदा एकादशी", "name_en": "Kamada Ekadashi",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त), दशमी विद्धा वर्जित।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 5, "name_hi": "महावीर जयंती", "name_en": "Mahavir Jayanti",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 13, "tithi_idx": 12,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय त्रयोदशी होनी चाहिए।",
        "category": "Jayanti", "icon": "🪷"
    },
    {
        "id": 6, "name_hi": "हनुमान जयंती", "name_en": "Hanuman Jayanti",
        "month": "चैत्र", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय पूर्णिमा तिथि होनी चाहिए।",
        "category": "Major", "icon": "🚩"
    },
    {
        "id": 7, "name_hi": "शीतला अष्टमी (बसौड़ा)", "name_en": "Sheetala Ashtami (Basoda)",
        "month": "वैशाख", "paksha": "krishna", "tithi_num": 8, "tithi_idx": 22,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय कृष्ण अष्टमी तिथि।",
        "category": "Vrat", "icon": "💧"
    },
    {
        "id": 8, "name_hi": "वरूथिनी एकादशी", "name_en": "Varuthini Ekadashi",
        "month": "वैशाख", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 9, "name_hi": "परशुराम जयंती", "name_en": "Parashurama Jayanti",
        "month": "वैशाख", "paksha": "shukla", "tithi_num": 3, "tithi_idx": 2,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के समय तृतीया तिथि होनी चाहिए।",
        "category": "Jayanti", "icon": "🪓"
    },
    {
        "id": 10, "name_hi": "अक्षय तृतीया", "name_en": "Akshaya Tritiya",
        "month": "वैशाख", "paksha": "shukla", "tithi_num": 3, "tithi_idx": 2,
        "vyapti": "purvahna", "logic": "पूर्वाह्न व्यापिनी; सूर्योदय के बाद दोपहर से पहले तृतीया + रोहिणी नक्षत्र।",
        "category": "Major", "icon": "✨"
    },
    {
        "id": 11, "name_hi": "मोहिनी एकादशी", "name_en": "Mohini Ekadashi",
        "month": "वैशाख", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 12, "name_hi": "नृसिंह जयंती", "name_en": "Narasimha Jayanti",
        "month": "वैशाख", "paksha": "shukla", "tithi_num": 14, "tithi_idx": 13,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सायंकाल में चतुर्दशी + स्वाति नक्षत्र।",
        "category": "Jayanti", "icon": "🦁"
    },
    {
        "id": 13, "name_hi": "बुद्ध पूर्णिमा", "name_en": "Buddha Purnima",
        "month": "वैशाख", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय पूर्णिमा तिथि।",
        "category": "Major", "icon": "🪷"
    },
    {
        "id": 14, "name_hi": "अपरा एकादशी", "name_en": "Apara Ekadashi",
        "month": "ज्येष्ठ", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 15, "name_hi": "वट सावित्री व्रत / शनि जयंती", "name_en": "Vat Savitri Vrat / Shani Jayanti",
        "month": "ज्येष्ठ", "paksha": "krishna", "tithi_num": 30, "tithi_idx": 29,
        "vyapti": "aparahna", "logic": "स्नान-दान के लिए उदया; व्रत के लिए अपराह्न व्यापिनी अमावस्या।",
        "category": "Major", "icon": "🌳"
    },
    {
        "id": 16, "name_hi": "गंगा दशहरा", "name_en": "Ganga Dussehra",
        "month": "ज्येष्ठ", "paksha": "shukla", "tithi_num": 10, "tithi_idx": 9,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय की दशमी + हस्त नक्षत्र का महत्व।",
        "category": "Major", "icon": "🌊"
    },
    {
        "id": 17, "name_hi": "निर्जला एकादशी", "name_en": "Nirjala Ekadashi",
        "month": "ज्येष्ठ", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Major", "icon": "💧"
    },
    {
        "id": 18, "name_hi": "वट पूर्णिमा व्रत", "name_en": "Vat Purnima Vrat",
        "month": "ज्येष्ठ", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय पूर्णिमा तिथि।",
        "category": "Vrat", "icon": "🌳"
    },
    {
        "id": 19, "name_hi": "योगिनी एकादशी", "name_en": "Yogini Ekadashi",
        "month": "आषाढ़", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 20, "name_hi": "आषाढ़ गुप्त नवरात्रि", "name_en": "Ashadha Gupt Navratri",
        "month": "आषाढ़", "paksha": "shukla", "tithi_num": 1, "tithi_idx": 0,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय की प्रतिपदा से नवमी तक।",
        "category": "Festival", "icon": "🚩"
    },
    {
        "id": 21, "name_hi": "जगन्नाथ रथ यात्रा", "name_en": "Jagannath Ratha Yatra",
        "month": "आषाढ़", "paksha": "shukla", "tithi_num": 2, "tithi_idx": 1,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय की द्वितीया + पुष्य नक्षत्र का संयोग।",
        "category": "Major", "icon": "🛕"
    },
    {
        "id": 22, "name_hi": "देवशयनी एकादशी (चातुर्मास प्रारम्भ)", "name_en": "Devshayani Ekadashi",
        "month": "आषाढ़", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) - चातुर्मास प्रारंभ।",
        "category": "Major", "icon": "🛏️"
    },
    {
        "id": 23, "name_hi": "गुरु पूर्णिमा / कोकिला व्रत", "name_en": "Guru Purnima",
        "month": "आषाढ़", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "udaya", "logic": "गुरु पूजा के लिए उदया; कोकिला व्रत के लिए प्रदोष।",
        "category": "Major", "icon": "🙏"
    },
    {
        "id": 24, "name_hi": "कामिका एकादशी", "name_en": "Kamika Ekadashi",
        "month": "श्रावण", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 25, "name_hi": "हरियाली तीज", "name_en": "Hariyali Teej",
        "month": "श्रावण", "paksha": "shukla", "tithi_num": 3, "tithi_idx": 2,
        "vyapti": "pradosha", "logic": "अपराह्न / प्रदोष; परविद्धा (चतुर्थी युक्त) तृतीया को प्राथमिकता।",
        "category": "Festival", "icon": "🍃"
    },
    {
        "id": 26, "name_hi": "नाग पंचमी", "name_en": "Nag Panchami",
        "month": "श्रावण", "paksha": "shukla", "tithi_num": 5, "tithi_idx": 4,
        "vyapti": "madhyahna", "logic": "पूर्वाह्न / मध्याह्न; सुबह के समय पंचमी तिथि होनी चाहिए।",
        "category": "Festival", "icon": "🐍"
    },
    {
        "id": 27, "name_hi": "श्रावण पुत्रदा एकादशी", "name_en": "Shravana Putrada Ekadashi",
        "month": "श्रावण", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 28, "name_hi": "रक्षा बंधन", "name_en": "Raksha Bandhan",
        "month": "श्रावण", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "aparahna", "logic": "अपराह्न (भद्रा रहित); भद्रा काल वर्जित, दोपहर के बाद पूर्णिमा अनिवार्य।",
        "category": "Major", "icon": "🧵"
    },
    {
        "id": 29, "name_hi": "कजरी तीज", "name_en": "Kajari Teej",
        "month": "भाद्रपद", "paksha": "krishna", "tithi_num": 3, "tithi_idx": 17,
        "vyapti": "chandrodaya", "logic": "चंद्रोदय व्यापिनी; रात को चंद्रोदय के समय तृतीया तिथि।",
        "category": "Festival", "icon": "🌺"
    },
    {
        "id": 30, "name_hi": "बलराम जयंती (हल षष्ठी)", "name_en": "Balarama Jayanti (Hal Shashthi)",
        "month": "भाद्रपद", "paksha": "krishna", "tithi_num": 6, "tithi_idx": 20,
        "vyapti": "madhyahna", "logic": "मध्याह्न व्यापिनी; दोपहर के समय षष्ठी तिथि होनी चाहिए।",
        "category": "Festival", "icon": "🌾"
    },
    {
        "id": 31, "name_hi": "श्रीकृष्ण जन्माष्टमी", "name_en": "Krishna Janmashtami",
        "month": "भाद्रपद", "paksha": "krishna", "tithi_num": 8, "tithi_idx": 22,
        "vyapti": "nishitha", "logic": "निशीथ काल (Midnight); मध्यरात्रि में अष्टमी + रोहिणी नक्षत्र संयोग।",
        "category": "Major", "icon": "🦚"
    },
    {
        "id": 32, "name_hi": "अजा एकादशी", "name_en": "Aja Ekadashi",
        "month": "भाद्रपद", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 33, "name_hi": "हरतालिका तीज", "name_en": "Hartalika Teej",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 3, "tithi_idx": 2,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; परविद्धा (चतुर्थी युक्त) तृतीया; द्वितीया युक्त वर्जित।",
        "category": "Festival", "icon": "🌸"
    },
    {
        "id": 34, "name_hi": "गणेश चतुर्थी (गणेशोत्सव)", "name_en": "Ganesha Chaturthi",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 4, "tithi_idx": 3,
        "vyapti": "madhyahna", "logic": "मध्याह्न व्यापिनी; दोपहर के समय चतुर्थी तिथि अनिवार्य।",
        "category": "Major", "icon": "🐘"
    },
    {
        "id": 35, "name_hi": "ऋषि पंचमी", "name_en": "Rishi Panchami",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 5, "tithi_idx": 4,
        "vyapti": "madhyahna", "logic": "मध्याह्न व्यापिनी; दोपहर के समय पंचमी तिथि होनी चाहिए।",
        "category": "Festival", "icon": "🌿"
    },
    {
        "id": 36, "name_hi": "श्री राधा अष्टमी", "name_en": "Radha Ashtami",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 8, "tithi_idx": 7,
        "vyapti": "madhyahna", "logic": "मध्याह्न व्यापिनी; दोपहर के समय अष्टमी तिथि होनी चाहिए।",
        "category": "Festival", "icon": "🪷"
    },
    {
        "id": 37, "name_hi": "परिवर्तिनी एकादशी / वामन जयंती", "name_en": "Parivartini Ekadashi / Vamana Jayanti",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "madhyahna", "logic": "एकादशी के लिए उदया; वामन जयंती के लिए मध्याह्न द्वादशी।",
        "category": "Major", "icon": "👣"
    },
    {
        "id": 38, "name_hi": "अनंत चतुर्दशी (गणेश विसर्जन)", "name_en": "Anant Chaturdashi",
        "month": "भाद्रपद", "paksha": "shukla", "tithi_num": 14, "tithi_idx": 13,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के बाद कम से कम 3 मुहूर्त चतुर्दशी रहे।",
        "category": "Major", "icon": "🌊"
    },
    {
        "id": 39, "name_hi": "पितृ पक्ष (श्राद्ध प्रारम्भ)", "name_en": "Pitru Paksha Begins",
        "month": "आश्विन", "paksha": "krishna", "tithi_num": 1, "tithi_idx": 15,
        "vyapti": "aparahna", "logic": "अपराह्न व्यापिनी; हर दिन का श्राद्ध अपराह्न काल की तिथि से तय।",
        "category": "Major", "icon": "🌾"
    },
    {
        "id": 40, "name_hi": "इंदिरा एकादशी", "name_en": "Indira Ekadashi",
        "month": "आश्विन", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 41, "name_hi": "सर्वपितृ (महालया) अमावस्या", "name_en": "Sarva Pitru Amavasya",
        "month": "आश्विन", "paksha": "krishna", "tithi_num": 30, "tithi_idx": 29,
        "vyapti": "aparahna", "logic": "अपराह्न व्यापिनी; दोपहर के बाद अमावस्या तिथि होनी चाहिए।",
        "category": "Major", "icon": "🌾"
    },
    {
        "id": 42, "name_hi": "शारदीय नवरात्रि (घटस्थापना)", "name_en": "Sharad Navratri / Ghatasthapana",
        "month": "आश्विन", "paksha": "shukla", "tithi_num": 1, "tithi_idx": 0,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय की प्रतिपदा + अभिजित मुहूर्त।",
        "category": "Major", "icon": "🚩"
    },
    {
        "id": 43, "name_hi": "दुर्गा अष्टमी / महानवमी", "name_en": "Durga Ashtami / Maha Navami",
        "month": "आश्विन", "paksha": "shukla", "tithi_num": 8, "tithi_idx": 7,
        "vyapti": "aparahna", "logic": "सप्तमी विद्धा अष्टमी वर्जित; अष्टमी युक्त नवमी शुभ।",
        "category": "Major", "icon": "⚔️"
    },
    {
        "id": 44, "name_hi": "विजयादशमी (दशहरा)", "name_en": "Dussehra / Vijayadashami",
        "month": "आश्विन", "paksha": "shukla", "tithi_num": 10, "tithi_idx": 9,
        "vyapti": "aparahna", "logic": "अपराह्न व्यापिनी; दोपहर के बाद (विजय मुहूर्त) में दशमी + श्रवण नक्षत्र।",
        "category": "Major", "icon": "🏹"
    },
    {
        "id": 45, "name_hi": "पापांकुशा एकादशी", "name_en": "Papankusha Ekadashi",
        "month": "आश्विन", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 46, "name_hi": "शरद पूर्णिमा (कोजागरी लक्ष्मी पूजा)", "name_en": "Sharad Purnima / Kojagiri",
        "month": "आश्विन", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "nishitha", "logic": "निशीथ / चंद्रोदय; मध्यरात्रि और चंद्रोदय के समय पूर्णिमा अनिवार्य।",
        "category": "Major", "icon": "🌕"
    },
    {
        "id": 47, "name_hi": "करवा चौथ (करक चतुर्थी)", "name_en": "Karwa Chauth",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 4, "tithi_idx": 18,
        "vyapti": "chandrodaya", "logic": "चंद्रोदय व्यापिनी; रात को चंद्रोदय के समय चतुर्थी तिथि अनिवार्य।",
        "category": "Major", "icon": "🌙"
    },
    {
        "id": 48, "name_hi": "अहोई अष्टमी व्रत", "name_en": "Ahoi Ashtami",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 8, "tithi_idx": 22,
        "vyapti": "sayamkaal", "logic": "संध्या / तारा दर्शन; शाम को तारे निकलते समय अष्टमी तिथि।",
        "category": "Festival", "icon": "✨"
    },
    {
        "id": 49, "name_hi": "रमा एकादशी", "name_en": "Rama Ekadashi",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 50, "name_hi": "धनतेरस / धन्वन्तरि जयंती", "name_en": "Dhanteras",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 13, "tithi_idx": 27,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के समय त्रयोदशी तिथि अनिवार्य।",
        "category": "Major", "icon": "🪙"
    },
    {
        "id": 51, "name_hi": "नरक चतुर्दशी (छोटी दिवाली)", "name_en": "Narak Chaturdashi",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 14, "tithi_idx": 28,
        "vyapti": "arunodaya", "logic": "अरुणोदय व्यापिनी; सूर्योदय से ठीक पहले (अरुणोदय) चतुर्दशी।",
        "category": "Major", "icon": "🪔"
    },
    {
        "id": 52, "name_hi": "दीपावली / महालक्ष्मी पूजन / काली पूजा", "name_en": "Diwali / Lakshmi Puja",
        "month": "कार्तिक", "paksha": "krishna", "tithi_num": 30, "tithi_idx": 29,
        "vyapti": "pradosha", "logic": "प्रदोष एवं निशीथ काल; लक्ष्मी पूजा के लिए प्रदोष, काली पूजा के लिए निशीथ काल।",
        "category": "Major", "icon": "🪔"
    },
    {
        "id": 53, "name_hi": "गोवर्धन पूजा (अन्नकूट)", "name_en": "Govardhan Puja / Annakut",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 1, "tithi_idx": 0,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय प्रतिपदा तिथि।",
        "category": "Major", "icon": "🏔️"
    },
    {
        "id": 54, "name_hi": "भाई दूज (यम द्वितीया)", "name_en": "Bhai Dooj / Yama Dwitiya",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 2, "tithi_idx": 1,
        "vyapti": "aparahna", "logic": "अपराह्न व्यापिनी; दोपहर के बाद (अपराह्न काल) द्वितीया तिथि।",
        "category": "Major", "icon": "🎁"
    },
    {
        "id": 55, "name_hi": "छठ पूजा (संध्या अर्घ्य)", "name_en": "Chhath Puja (Sandhya Arghya)",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 6, "tithi_idx": 5,
        "vyapti": "sayamkaal", "logic": "सूर्यास्त व्यापिनी; सूर्यास्त के समय षष्ठी तिथि होनी चाहिए।",
        "category": "Major", "icon": "☀️"
    },
    {
        "id": 56, "name_hi": "गोपाष्टमी", "name_en": "Gopashtami",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 8, "tithi_idx": 7,
        "vyapti": "purvahna", "logic": "सूर्योदय या पूर्वाह्न में अष्टमी तिथि।",
        "category": "Festival", "icon": "🐄"
    },
    {
        "id": 57, "name_hi": "आंवला (अक्षय) नवमी", "name_en": "Amla (Akshaya) Navami",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 9, "tithi_idx": 8,
        "vyapti": "purvahna", "logic": "पूर्वाह्न व्यापिनी; सुबह (पूर्वाह्न काल) में नवमी तिथि।",
        "category": "Festival", "icon": "🌳"
    },
    {
        "id": 58, "name_hi": "देवउठनी एकादशी (प्रबोधिनी)", "name_en": "Devutthana Ekadashi",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) - चातुर्मास समाप्त।",
        "category": "Major", "icon": "🛏️"
    },
    {
        "id": 59, "name_hi": "तुलसी विवाह", "name_en": "Tulsi Vivah",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 12, "tithi_idx": 11,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के बाद प्रदोष काल में द्वादशी।",
        "category": "Major", "icon": "🌸"
    },
    {
        "id": 60, "name_hi": "देव दीपावली (कार्तिक पूर्णिमा)", "name_en": "Dev Deepawali / Kartika Purnima",
        "month": "कार्तिक", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के समय पूर्णिमा तिथि अनिवार्य।",
        "category": "Major", "icon": "🪔"
    },
    {
        "id": 61, "name_hi": "कालभैरव जयंती", "name_en": "Kalabhairav Jayanti",
        "month": "मार्गशीर्ष", "paksha": "krishna", "tithi_num": 8, "tithi_idx": 22,
        "vyapti": "pradosha", "logic": "मध्याह्न / प्रदोष; दोपहर या शाम के समय अष्टमी तिथि।",
        "category": "Jayanti", "icon": "🔱"
    },
    {
        "id": 62, "name_hi": "उत्पन्ना एकादशी", "name_en": "Utpanna Ekadashi",
        "month": "मार्गशीर्ष", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 63, "name_hi": "विवाह पंचमी", "name_en": "Vivah Panchami",
        "month": "मार्गशीर्ष", "paksha": "shukla", "tithi_num": 5, "tithi_idx": 4,
        "vyapti": "madhyahna", "logic": "दोपहर या प्रदोष काल में पंचमी तिथि।",
        "category": "Festival", "icon": "💍"
    },
    {
        "id": 64, "name_hi": "मोक्षदा एकादशी / गीता जयंती", "name_en": "Mokshada Ekadashi / Gita Jayanti",
        "month": "मार्गशीर्ष", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Major", "icon": "📖"
    },
    {
        "id": 65, "name_hi": "दत्तात्रेय जयंती", "name_en": "Dattatreya Jayanti",
        "month": "मार्गशीर्ष", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के समय पूर्णिमा तिथि।",
        "category": "Jayanti", "icon": "🙏"
    },
    {
        "id": 66, "name_hi": "सफला एकादशी", "name_en": "Saphala Ekadashi",
        "month": "पौष", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 67, "name_hi": "पौष पुत्रदा एकादशी", "name_en": "Pausha Putrada Ekadashi",
        "month": "पौष", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 68, "name_hi": "षटतिला एकादशी", "name_en": "Shattila Ekadashi",
        "month": "माघ", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 69, "name_hi": "मौनी अमावस्या", "name_en": "Mauni Amavasya",
        "month": "माघ", "paksha": "krishna", "tithi_num": 30, "tithi_idx": 29,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय के समय अमावस्या तिथि।",
        "category": "Major", "icon": "🌊"
    },
    {
        "id": 70, "name_hi": "माघ गुप्त नवरात्रि", "name_en": "Magha Gupt Navratri",
        "month": "माघ", "paksha": "shukla", "tithi_num": 1, "tithi_idx": 0,
        "vyapti": "udaya", "logic": "उदया तिथि; सूर्योदय की प्रतिपदा से नवमी तक।",
        "category": "Festival", "icon": "🚩"
    },
    {
        "id": 71, "name_hi": "बसंत पंचमी (सरस्वती पूजा)", "name_en": "Vasant Panchami",
        "month": "माघ", "paksha": "shukla", "tithi_num": 5, "tithi_idx": 4,
        "vyapti": "purvahna", "logic": "पूर्वाह्न व्यापिनी; सूर्योदय के बाद दोपहर से पहले पंचमी तिथि।",
        "category": "Major", "icon": "🪕"
    },
    {
        "id": 72, "name_hi": "रथ सप्तमी (अचला सप्तमी)", "name_en": "Ratha Saptami / Achala Saptami",
        "month": "माघ", "paksha": "shukla", "tithi_num": 7, "tithi_idx": 6,
        "vyapti": "arunodaya", "logic": "अरुणोदय व्यापिनी; सूर्योदय से ठीक पहले (अरुणोदय) सप्तमी।",
        "category": "Festival", "icon": "☀️"
    },
    {
        "id": 73, "name_hi": "जया एकादशी", "name_en": "Jaya Ekadashi",
        "month": "माघ", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 74, "name_hi": "विजया एकादशी", "name_en": "Vijaya Ekadashi",
        "month": "फाल्गुन", "paksha": "krishna", "tithi_num": 11, "tithi_idx": 25,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 75, "name_hi": "महाशिवरात्रि", "name_en": "Maha Shivaratri",
        "month": "फाल्गुन", "paksha": "krishna", "tithi_num": 14, "tithi_idx": 28,
        "vyapti": "nishitha", "logic": "निशीथ काल (Midnight); मध्यरात्रि (निशीथ काल) में चतुर्दशी अनिवार्य।",
        "category": "Major", "icon": "🔱"
    },
    {
        "id": 76, "name_hi": "फुलेरा दूज", "name_en": "Phulera Dooj",
        "month": "फाल्गुन", "paksha": "shukla", "tithi_num": 2, "tithi_idx": 1,
        "vyapti": "pradosha", "logic": "प्रदोष व्यापिनी; सूर्यास्त के समय द्वितीया तिथि।",
        "category": "Festival", "icon": "🌸"
    },
    {
        "id": 77, "name_hi": "आमलकी एकादशी", "name_en": "Amalaki Ekadashi",
        "month": "फाल्गुन", "paksha": "shukla", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "उदया तिथि; परविद्धा (द्वादशी युक्त) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 78, "name_hi": "होलिका दहन", "name_en": "Holika Dahan",
        "month": "फाल्गुन", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "pradosha", "logic": "प्रदोष (भद्रा रहित); भद्रा समाप्त होने के बाद प्रदोष काल में पूर्णिमा।",
        "category": "Major", "icon": "🔥"
    },
    {
        "id": 79, "name_hi": "रंगवाली होली (धुलेंडी)", "name_en": "Rangwali Holi / Dhulandi",
        "month": "चैत्र", "paksha": "krishna", "tithi_num": 1, "tithi_idx": 15,
        "vyapti": "udaya", "logic": "उदया तिथि; होलिका दहन के अगले दिन सूर्योदय की प्रतिपदा।",
        "category": "Major", "icon": "🎨"
    },
    {
        "id": 80, "name_hi": "मासिक संकष्टी चतुर्थी", "name_en": "Sankashti Chaturthi",
        "month": "प्रत्येक मास", "paksha": "krishna", "tithi_num": 4, "tithi_idx": 18,
        "vyapti": "chandrodaya", "logic": "रात को चंद्रोदय के समय चतुर्थी तिथि।",
        "category": "Vrat", "icon": "🐘"
    },
    {
        "id": 81, "name_hi": "मासिक विनायक चतुर्थी", "name_en": "Vinayaka Chaturthi",
        "month": "प्रत्येक मास", "paksha": "shukla", "tithi_num": 4, "tithi_idx": 3,
        "vyapti": "madhyahna", "logic": "दोपहर के समय चतुर्थी तिथि।",
        "category": "Vrat", "icon": "🐘"
    },
    {
        "id": 82, "name_hi": "मासिक कालाष्टमी", "name_en": "Kalashtami",
        "month": "प्रत्येक मास", "paksha": "krishna", "tithi_num": 8, "tithi_idx": 22,
        "vyapti": "pradosha", "logic": "मध्यरात्रि या प्रदोष काल में अष्टमी तिथि।",
        "category": "Vrat", "icon": "🔱"
    },
    {
        "id": 83, "name_hi": "मासिक दुर्गाष्टमी", "name_en": "Masik Durgashtami",
        "month": "प्रत्येक मास", "paksha": "shukla", "tithi_num": 8, "tithi_idx": 7,
        "vyapti": "udaya", "logic": "उदया तिथि; सप्तमी विद्धा अष्टमी वर्जित।",
        "category": "Vrat", "icon": "⚔️"
    },
    {
        "id": 84, "name_hi": "मासिक प्रदोष व्रत", "name_en": "Pradosh Vrat",
        "month": "प्रत्येक मास", "paksha": "both", "tithi_num": 13, "tithi_idx": 12, # also 27
        "vyapti": "pradosha", "logic": "सूर्यास्त के समय त्रयोदशी तिथि अनिवार्य।",
        "category": "Vrat", "icon": "🕉️"
    },
    {
        "id": 85, "name_hi": "मासिक शिवरात्रि", "name_en": "Masik Shivaratri",
        "month": "प्रत्येक मास", "paksha": "krishna", "tithi_num": 14, "tithi_idx": 28,
        "vyapti": "nishitha", "logic": "मध्यरात्रि (निशीथ काल) में चतुर्दशी तिथि।",
        "category": "Vrat", "icon": "🔱"
    },
    {
        "id": 86, "name_hi": "मासिक पूर्णिमा / सत्यनारायण व्रत", "name_en": "Purnima Vrat / Satyanarayan Puja",
        "month": "प्रत्येक मास", "paksha": "shukla", "tithi_num": 15, "tithi_idx": 14,
        "vyapti": "udaya", "logic": "व्रत के लिए प्रदोष/उदया; स्नान-दान के लिए उदया पूर्णिमा।",
        "category": "Vrat", "icon": "🌕"
    },
    {
        "id": 87, "name_hi": "अधिक मास एकादशी (पद्मिनी / परमा)", "name_en": "Adhika Masa Ekadashi",
        "month": "अधिक मास", "paksha": "both", "tithi_num": 11, "tithi_idx": 10,
        "vyapti": "udaya", "logic": "पद्मिनी (शुक्ल) और परमा (कृष्ण) एकादशी।",
        "category": "Vrat", "icon": "🌿"
    },
    {
        "id": 88, "name_hi": "मकर संक्रांति / पोंगल / माघ बिहू", "name_en": "Makar Sankranti / Pongal",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "sankranti", "logic": "सूर्य का निरयण मकर राशि (270°) में प्रवेश। यदि संक्रांति सूर्यास्त के बाद हो तो पुण्य काल अगले दिन सूर्योदय पर।",
        "category": "Major", "icon": "🪁"
    },
    {
        "id": 89, "name_hi": "लोहड़ी", "name_en": "Lohri",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "sankranti", "logic": "मकर संक्रांति से ठीक 1 दिन पूर्व की रात्रि / प्रदोष।",
        "category": "Festival", "icon": "🔥"
    },
    {
        "id": 90, "name_hi": "मेष संक्रांति / बैसाखी / विशु", "name_en": "Mesha Sankranti / Baisakhi / Vishu",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "sankranti", "logic": "सूर्य का निरयण मेष राशि (0°) में प्रवेश।",
        "category": "Major", "icon": "🌾"
    },
    {
        "id": 91, "name_hi": "कर्क संक्रांति (हरेला / दक्षिणायन प्रारम्भ)", "name_en": "Karka Sankranti (Dakshinayana)",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "sankranti", "logic": "सूर्य का निरयण कर्क राशि (90°) में प्रवेश। दक्षिणायन प्रारंभ।",
        "category": "Solar", "icon": "☀️"
    },
    {
        "id": 92, "name_hi": "ओणम (थिरुवोणम)", "name_en": "Onam (Thiruvonam)",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "madhyahna", "logic": "सिंह सूर्य (120°-150°) + श्रवण नक्षत्र मध्याह्न व्यापिनी।",
        "category": "Major", "icon": "🌼"
    },
    {
        "id": 93, "name_hi": "धनु संक्रांति (खरमास प्रारम्भ)", "name_en": "Dhanu Sankranti (Kharmas Begins)",
        "month": "सौर", "paksha": "solar", "tithi_num": None, "tithi_idx": None,
        "vyapti": "sankranti", "logic": "सूर्य का निरयण धनु राशि (240°) में प्रवेश।",
        "category": "Solar", "icon": "🏹"
    }
]


# ---------------------------------------------------------------------------
# TIME WINDOW CALCULATOR (5 Dinamana Parts + Night Muhuratas)
# ---------------------------------------------------------------------------

def compute_panchang_time_windows(sunrise_utc: datetime, sunset_utc: datetime,
                                 next_sunrise_utc: datetime, moonrise_utc: datetime) -> dict:
    """
    Computes exact Vedic Dinamana & Ratrimana windows:
    - Pratah (Part 1): Sunrise to Sunrise + 1/5 Dinamana
    - Purvahna / Sangava (Part 2): + 1/5 to + 2/5 Dinamana
    - Madhyahna (Part 3): + 2/5 to + 3/5 Dinamana
    - Aparahna (Part 4): + 3/5 to + 4/5 Dinamana
    - Sayamkaal (Part 5): + 4/5 Dinamana to Sunset
    - Pradosha: Sunset to Sunset + 1/5 Ratrimana (approx 3 Muhurtas)
    - Nishitha: Midnight Muhurta (8th Muhurta of Ratrimana)
    - Arunodaya: 96 minutes before Sunrise
    - Chandrodaya: At local Moonrise
    """
    if not sunrise_utc or not sunset_utc:
        return {}

    dinamana = (sunset_utc - sunrise_utc).total_seconds()
    d_part = dinamana / 5.0

    if not next_sunrise_utc:
        next_sunrise_utc = sunrise_utc + timedelta(days=1)
    ratrimana = (next_sunrise_utc - sunset_utc).total_seconds()
    r_muhurta = ratrimana / 15.0

    windows = {
        "udaya": sunrise_utc,
        "pratah": (sunrise_utc, sunrise_utc + timedelta(seconds=d_part)),
        "purvahna": (sunrise_utc + timedelta(seconds=d_part), sunrise_utc + timedelta(seconds=2 * d_part)),
        "madhyahna": (sunrise_utc + timedelta(seconds=2 * d_part), sunrise_utc + timedelta(seconds=3 * d_part)),
        "aparahna": (sunrise_utc + timedelta(seconds=3 * d_part), sunrise_utc + timedelta(seconds=4 * d_part)),
        "sayamkaal": (sunrise_utc + timedelta(seconds=4 * d_part), sunset_utc),
        "pradosha": (sunset_utc, sunset_utc + timedelta(seconds=ratrimana * 0.2)),
        "nishitha": (sunset_utc + timedelta(seconds=7 * r_muhurta), sunset_utc + timedelta(seconds=8 * r_muhurta)),
        "arunodaya": (sunrise_utc - timedelta(minutes=96), sunrise_utc),
        "chandrodaya": moonrise_utc if moonrise_utc else None
    }
    return windows


# ---------------------------------------------------------------------------
# PURE RULES EVALUATION ENGINE
# ---------------------------------------------------------------------------

def evaluate_pure_rules_for_date(local_date: date_obj, lat: float, lon: float,
                                tz: pytz.BaseTzInfo, panchang_rec: dict) -> list:
    """
    Evaluates all 93 canonical rules against the exact astronomical conditions of local_date.
    Samples tithi & nakshatra at the precise trigger window (Vyapti Kaal).
    """
    import app

    rise_set = app.get_rise_set(local_date, lat, lon, tz)
    sr_utc = rise_set.get("sunrise")
    ss_utc = rise_set.get("sunset")
    mr_utc = rise_set.get("moonrise")

    rise_set_tom = app.get_rise_set(local_date + timedelta(days=1), lat, lon, tz)
    sr_tom_utc = rise_set_tom.get("sunrise")

    windows = compute_panchang_time_windows(sr_utc, ss_utc, sr_tom_utc, mr_utc)
    if not windows:
        return []

    # Helper: sample sidereal longitudes, tithi and nakshatra at any UTC datetime
    cache = {}
    def sample_at(dt_utc):
        if dt_utc is None:
            return None, None, None, None
        key = dt_utc.strftime("%Y%m%d%H%M")
        if key in cache:
            return cache[key]
        obs = app.make_observer(dt_utc, lat, lon)
        s_sid, m_sid, aya, jd = app.get_sidereal_positions(obs)
        diff = (m_sid - s_sid) % 360.0
        t_idx = int(diff / 12.0) % 30
        n_idx = int(m_sid / (360.0 / 27.0)) % 27
        res = (t_idx, n_idx, s_sid, m_sid)
        cache[key] = res
        return res

    # Sample standard windows at midpoint
    t_udaya, n_udaya, s_udaya, m_udaya = sample_at(windows["udaya"])
    
    def mid_of(pair):
        if not pair:
            return None
        return pair[0] + (pair[1] - pair[0]) / 2

    t_purvahna, n_purvahna, _, _ = sample_at(mid_of(windows["purvahna"]))
    t_madhyahna, n_madhyahna, s_madh, m_madh = sample_at(mid_of(windows["madhyahna"]))
    t_aparahna, n_aparahna, _, _ = sample_at(mid_of(windows["aparahna"]))
    t_sayam, n_sayam, _, _ = sample_at(mid_of(windows["sayamkaal"]))
    t_pradosha, n_pradosha, _, _ = sample_at(mid_of(windows["pradosha"]))
    t_nishitha, n_nishitha, _, _ = sample_at(mid_of(windows["nishitha"]))
    t_arunodaya, n_arunodaya, _, _ = sample_at(mid_of(windows["arunodaya"]))
    t_chandrodaya, n_chandrodaya, _, _ = sample_at(windows["chandrodaya"])

    # Month from Panchang record (Purnimanta & Amanta)
    masa_info = panchang_rec.get("masa", {})
    amanta_name_hi = masa_info.get("amanta_hi", "")
    purnimanta_name_hi = masa_info.get("purnimanta_hi", "")
    amanta_idx = MONTH_NAME_TO_IDX.get(amanta_name_hi, masa_info.get("index", 0))
    purnimanta_idx = MONTH_NAME_TO_IDX.get(purnimanta_name_hi, amanta_idx)
    is_adhika = panchang_rec.get("is_adhika_masa", False)

    # All active tithis today (Udaya + subsequent + prior)
    t_rec = panchang_rec.get("tithi", {})
    tithis_touching = [t_rec.get("index", t_udaya)]
    if t_rec.get("next_tithi"):
        tithis_touching.append(t_rec["next_tithi"]["index"])
    if t_rec.get("prev_tithi"):
        tithis_touching.append(t_rec["prev_tithi"]["index"])

    def in_window(win_name, target_tithi):
        w = windows.get(win_name)
        if not w or not isinstance(w, tuple):
            return False
        w_start, w_end = w
        t_s, _, _, _ = sample_at(w_start)
        if t_s == target_tithi:
            return True
        w_mid = w_start + (w_end - w_start) / 2
        t_m, _, _, _ = sample_at(w_mid)
        if t_m == target_tithi:
            return True
        t_e, _, _, _ = sample_at(w_end)
        if t_e == target_tithi:
            return True
        return False

    evaluated_fests = []
    seen_ids = set()

    for rule in PURE_MASTER_RULES:
        r_id = rule["id"]
        r_m = rule["month"]
        r_vyapti = rule["vyapti"]
        r_tithi = rule["tithi_idx"]
        r_paksha = rule["paksha"]

        # -------------------------------------------------------------
        # SOLAR RULES (88 - 93)
        # -------------------------------------------------------------
        if r_paksha == "solar":
            # Makar Sankranti (88) -> Sun enters 270°
            if r_id == 88:
                # Check if Sun crosses 270° between today sunrise and tomorrow sunrise
                s_today = s_udaya
                obs_tom = app.make_observer(sr_tom_utc, lat, lon)
                s_tom, _, _, _ = app.get_sidereal_positions(obs_tom)
                # Did it cross 270° (Makar entry)?
                # Or if entered yesterday evening, Punya Kaal is today sunrise
                if (s_today <= 270.0 < s_tom) or (local_date.month == 1 and local_date.day in (14, 15) and 269.0 <= s_today <= 271.5):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # Lohri (89) -> Day before Makar Sankranti
            elif r_id == 89:
                if local_date.month == 1 and local_date.day in (13, 14):
                    # Check if tomorrow is Makar Sankranti
                    tomorrow_date = local_date + timedelta(days=1)
                    if tomorrow_date.day in (14, 15):
                        evaluated_fests.append(rule)
                        seen_ids.add(r_id)
            # Mesha Sankranti (90) -> Sun enters 0°
            elif r_id == 90:
                s_today = s_udaya
                obs_tom = app.make_observer(sr_tom_utc, lat, lon)
                s_tom, _, _, _ = app.get_sidereal_positions(obs_tom)
                if (s_today >= 359.0 and s_tom < 2.0) or (local_date.month == 4 and local_date.day in (13, 14) and (s_today >= 359.0 or s_today <= 1.5)):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # Karka Sankranti (91) -> Sun enters 90°
            elif r_id == 91:
                s_today = s_udaya
                obs_tom = app.make_observer(sr_tom_utc, lat, lon)
                s_tom, _, _, _ = app.get_sidereal_positions(obs_tom)
                if (s_today <= 90.0 < s_tom) or (local_date.month == 7 and local_date.day in (15, 16) and 89.0 <= s_today <= 91.5):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # Onam (92) -> Simha Sun (120-150) + Shravana Nakshatra (21) in Madhyahna
            elif r_id == 92:
                if 120.0 <= s_madh < 150.0 and n_madhyahna == 21:
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # Dhanu Sankranti (93) -> Sun enters 240°
            elif r_id == 93:
                s_today = s_udaya
                obs_tom = app.make_observer(sr_tom_utc, lat, lon)
                s_tom, _, _, _ = app.get_sidereal_positions(obs_tom)
                if (s_today <= 240.0 < s_tom) or (local_date.month == 12 and local_date.day in (15, 16) and 239.0 <= s_today <= 241.5):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            continue

        # -------------------------------------------------------------
        # ADHIKA MASA RULES (87)
        # -------------------------------------------------------------
        if r_m == "अधिक मास":
            if is_adhika and (10 in tithis_touching or 25 in tithis_touching):
                evaluated_fests.append(rule)
                seen_ids.add(r_id)
            continue

        # -------------------------------------------------------------
        # RECURRING MONTHLY RULES (80 - 86)
        # -------------------------------------------------------------
        if r_m == "प्रत्येक मास":
            # 80. Masik Sankashti Chaturthi -> Krishna Chaturthi (18) at Chandrodaya
            if r_id == 80:
                if t_chandrodaya == 18 or (18 in tithis_touching and mr_utc):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 81. Masik Vinayaka Chaturthi -> Shukla Chaturthi (3) at Madhyahna
            elif r_id == 81:
                if t_madhyahna == 3 or (3 in tithis_touching and t_madhyahna == 3):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 82. Masik Kalashtami -> Krishna Ashtami (22) at Nishitha/Pradosha
            elif r_id == 82:
                if t_nishitha == 22 or t_pradosha == 22 or 22 in tithis_touching:
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 83. Masik Durgashtami -> Shukla Ashtami (7) at Udaya
            elif r_id == 83:
                if t_udaya == 7 or (7 in tithis_touching and t_udaya == 7):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 84. Masik Pradosh Vrat -> Trayodashi (12 or 27) at Pradosha
            elif r_id == 84:
                if t_pradosha in (12, 27) or 12 in tithis_touching or 27 in tithis_touching:
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 85. Masik Shivaratri -> Krishna Chaturdashi (28) at Nishitha
            elif r_id == 85:
                if t_nishitha == 28 or (28 in tithis_touching and t_nishitha == 28):
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            # 86. Masik Purnima / Amavasya -> 14 or 29 at Udaya
            elif r_id == 86:
                if t_udaya in (14, 29) or 14 in tithis_touching or 29 in tithis_touching:
                    evaluated_fests.append(rule)
                    seen_ids.add(r_id)
            continue

        # -------------------------------------------------------------
        # MONTH-SPECIFIC LUNAR RULES (1 - 79)
        # -------------------------------------------------------------
        rule_m_idx = MONTH_NAME_TO_IDX.get(r_m, -1)
        if rule_m_idx == -1:
            continue

        # Check month match: In Purnimanta system:
        # Krishna Paksha belongs to rule_m_idx.
        # In Amanta system, that same Krishna Paksha is called (rule_m_idx - 1) % 12.
        # Shukla Paksha belongs to rule_m_idx in BOTH Purnimanta and Amanta!
        is_shukla_rule = (r_paksha == "shukla")
        month_matches = False
        if is_shukla_rule:
            month_matches = (purnimanta_idx == rule_m_idx or amanta_idx == rule_m_idx)
        else:
            # Krishna Paksha: Purnimanta month matches rule_m_idx!
            month_matches = (purnimanta_idx == rule_m_idx or (amanta_idx == (rule_m_idx - 1) % 12))

        if not month_matches:
            continue

        # Check Tithi based on Vyapti Kaal
        matched = False

        # 1. Udaya Vyapini (Sunrise)
        if r_vyapti == "udaya":
            if t_udaya == r_tithi or (r_tithi in tithis_touching and t_rec.get("is_kshaya")):
                matched = True

        # 2. Madhyahna Vyapini (Midday: 11:00 - 13:30)
        elif r_vyapti == "madhyahna":
            if in_window("madhyahna", r_tithi) or (r_tithi in tithis_touching and t_udaya == r_tithi):
                matched = True

        # 3. Aparahna Vyapini (Afternoon: 13:30 - 16:00)
        elif r_vyapti == "aparahna":
            if in_window("aparahna", r_tithi) or (r_tithi in tithis_touching and t_udaya == r_tithi):
                matched = True

        # 4. Pradosha Vyapini (Sunset / Evening: Sunset to +2.5 hrs)
        elif r_vyapti == "pradosha":
            if in_window("pradosha", r_tithi) or (r_tithi in tithis_touching and t_udaya == r_tithi):
                matched = True

        # 5. Nishitha Kaal (Midnight: 23:40 - 00:30)
        elif r_vyapti == "nishitha":
            if in_window("nishitha", r_tithi) or (r_tithi in tithis_touching and t_udaya == r_tithi):
                matched = True

        # 6. Arunodaya Vyapini (96 min before Sunrise)
        elif r_vyapti == "arunodaya":
            if in_window("arunodaya", r_tithi) or t_udaya == r_tithi:
                matched = True

        # 7. Chandrodaya Vyapini (At Moonrise)
        elif r_vyapti == "chandrodaya":
            if t_chandrodaya == r_tithi or (r_tithi in tithis_touching and mr_utc):
                matched = True

        # 8. Purvahna Vyapini (Morning)
        elif r_vyapti == "purvahna":
            if in_window("purvahna", r_tithi) or t_udaya == r_tithi:
                matched = True

        # 9. Sayamkaal (Sunset)
        elif r_vyapti == "sayamkaal":
            if in_window("sayamkaal", r_tithi) or in_window("pradosha", r_tithi):
                matched = True

        # 8. Purvahna Vyapini (Morning)
        elif r_vyapti == "purvahna":
            if t_purvahna == r_tithi or t_udaya == r_tithi:
                matched = True

        # 9. Sayamkaal (Sunset)
        elif r_vyapti == "sayamkaal":
            if t_sayam == r_tithi or t_pradosha == r_tithi:
                matched = True

        # Special Nakshatra & Condition Enhancements:
        # Rule 31: Krishna Janmashtami -> Rohini Nakshatra (3) bonus
        if r_id == 31 and matched:
            if n_nishitha == 3 or n_udaya == 3:
                rule = dict(rule)
                rule["name_hi"] = "श्रीकृष्ण जन्माष्टमी (रोहिणी नक्षत्र युक्त महाजयन्ती योग)"

        # Rule 10: Akshaya Tritiya -> Rohini Nakshatra (3) bonus
        if r_id == 10 and matched:
            if n_purvahna == 3 or n_udaya == 3:
                rule = dict(rule)
                rule["name_hi"] = "अक्षय तृतीया (रोहिणी नक्षत्र महायोग)"

        # Rule 16: Ganga Dussehra -> Hasta Nakshatra (12)
        if r_id == 16 and matched:
            if n_udaya == 12:
                rule = dict(rule)
                rule["name_hi"] = "गंगा दशहरा (हस्त नक्षत्र महायोग)"

        if matched and r_id not in seen_ids:
            evaluated_fests.append(rule)
            seen_ids.add(r_id)

    # Format return objects
    results = []
    for f in evaluated_fests:
        results.append({
            "id": f["id"],
            "hi": f["name_hi"],
            "en": f["name_en"],
            "category": f["category"],
            "icon": f["icon"],
            "vyapti": f["vyapti"],
            "logic": f["logic"],
            "month_purnimanta": f["month"],
            "paksha": f["paksha"]
        })
    return results
