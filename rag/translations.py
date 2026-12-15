# Helper Dictionary for Menu Translations

# Keys: (MENU_CONST_NAME, language_code)
# valid codes: 'en', 'te', 'hi'
# Structure:
# {
#    "text": "Header Text...",
#    "buttons": [{"name": "Option Label", "value": "1"}, ...]
# }

MENU_TRANSLATIONS = {
    # --- BOT SELECTION MENU ---
    ("BOT_SELECT", "en"): {
        "text": "🏆 **Welcome to Sports Authority of Telangana (SATG)** 👋\n\nPlease select the service you are interested in:",
        "buttons": [
            {"name": "CM Cup 2025-26", "value": "bot_cmcup"},
            {"name": "Regular Trainee", "value": "bot_regular"},
            {"name": "Summer Camp", "value": "bot_summer"},
             {"name": "Your Khelo Telangana Sports Mithra", "value": "bot_kheloindia"},
            {"name": "🌐 Language / భాష / भाषा", "value": "lang_menu"}
        ]
    },
    ("BOT_SELECT", "te"): {
        "text": "🏆 **స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ (SATG) కు స్వాగతం** 👋\n\nదయచేసి మీకు కావలసిన సేవను ఎంచుకోండి:",
        "buttons": [
            {"name": "సీఎం కప్ 2025-26", "value": "bot_cmcup"},
            {"name": "రెగ్యులర్ ట్రైనీ", "value": "bot_regular"},
            {"name": "సమ్మర్ క్యాంప్", "value": "bot_summer"},
             {"name": "మీ ఖేలో తెలంగాణ స్పోర్ట్స్ మిత్ర", "value": "bot_kheloindia"},
            {"name": "🌐 భాష / Language", "value": "lang_menu"}
        ]
    },
    ("BOT_SELECT", "hi"): {
        "text": "🏆 **स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना (SATG) में आपका स्वागत है** 👋\n\nकृपया वह सेवा चुनें जिसमें आप रुचि रखते हैं:",
        "buttons": [
            {"name": "सीएम कप 2025-26", "value": "bot_cmcup"},
            {"name": "नियमित प्रशिक्षु", "value": "bot_regular"},
            {"name": "समर कैंप", "value": "bot_summer"},
             {"name": "आपका खेलो तेलंगाना स्पोर्ट्स मित्र", "value": "bot_kheloindia"},
            {"name": "🌐 भाषा / Language", "value": "lang_menu"}
        ]
    },

    # --- LANGUAGE CHOICE ON THE SERVICE PICKER ---
    ("MENU_PICK_LANGUAGE", "en"): {
        "text": "🌐 **Select Language**",
        "buttons": [
            {"name": "English", "value": "lang_en"},
            {"name": "తెలుగు (Telugu)", "value": "lang_te"},
            {"name": "हिन्दी (Hindi)", "value": "lang_hi"},
            {"name": "⬅️ Back", "value": "switch_bot"},
        ]
    },
    ("MENU_PICK_LANGUAGE", "te"): {
        "text": "🌐 **భాషను ఎంచుకోండి**",
        "buttons": [
            {"name": "English", "value": "lang_en"},
            {"name": "తెలుగు (Telugu)", "value": "lang_te"},
            {"name": "हिन्दी (Hindi)", "value": "lang_hi"},
            {"name": "⬅️ వెనక్కి", "value": "switch_bot"},
        ]
    },
    ("MENU_PICK_LANGUAGE", "hi"): {
        "text": "🌐 **भाषा चुनें**",
        "buttons": [
            {"name": "English", "value": "lang_en"},
            {"name": "తెలుగు (Telugu)", "value": "lang_te"},
            {"name": "हिन्दी (Hindi)", "value": "lang_hi"},
            {"name": "⬅️ वापस", "value": "switch_bot"},
        ]
    },

    # --- RT SUB-MENUS (Cloned Structure) ---
    ("MENU_RT_REG_FAQ", "en"): {
        "text": "📝 **Registration & Eligibility**\n\nPlease select an option (1–5):",
        "buttons": [
            {"name": "1. How to Register", "value": "1"},
            {"name": "2. Eligibility Criteria", "value": "2"},
            {"name": "3. Documents Required", "value": "3"},
            {"name": "4. FAQs", "value": "4"},
            {"name": "5. Back", "value": "5"},
        ]
    },
    ("MENU_RT_REG_FAQ", "te"): {
        "text": "📝 **రిజిస్ట్రేషన్ & అర్హత**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–5):",
        "buttons": [
            {"name": "1. నమోదు ఎలా", "value": "1"},
            {"name": "2. అర్హత ప్రమాణాలు", "value": "2"},
            {"name": "3. అవసరమైన పత్రాలు", "value": "3"},
            {"name": "4. FAQs", "value": "4"},
            {"name": "5. వెనక్కి", "value": "5"},
        ]
    },
    ("MENU_RT_REG_FAQ", "hi"): {
        "text": "📝 **पंजीकरण और पात्रता**\n\nकृपया एक विकल्प चुनें (1–5):",
        "buttons": [
            {"name": "1. पंजीकरण कैसे करें", "value": "1"},
            {"name": "2. पात्रता मानदंड", "value": "2"},
            {"name": "3. आवश्यक दस्तावेज़", "value": "3"},
            {"name": "4. FAQs", "value": "4"},
            {"name": "5. वापस", "value": "5"},
        ]
    },

    ("MENU_RT_VENUES", "en"): {
        "text": "🏟️ **RT: Venues & Officials**",
        "buttons": [
            {"name": "Gram Panchayat / Cluster Level", "value": "rt_v_2.1"},
            {"name": "Mandal Level", "value": "rt_v_2.2"},
            {"name": "Assembly Constituency Level", "value": "rt_v_2.3"},
            {"name": "District Level", "value": "rt_v_2.4"},
            {"name": "State Level", "value": "rt_v_2.5"}
        ]
    },
    ("MENU_RT_VENUES", "te"): {
        "text": "🏟️ **RT: వేదికలు & అధికారులు**",
        "buttons": [
            {"name": "గ్రామ పంచాయతీ / క్లస్టర్ స్థాయి", "value": "rt_v_2.1"},
            {"name": "మండల స్థాయి", "value": "rt_v_2.2"},
            {"name": "అసెంబ్లీ నియోజకవర్గ స్థాయి", "value": "rt_v_2.3"},
            {"name": "జిల్లా స్థాయి", "value": "rt_v_2.4"},
            {"name": "రాష్ట్ర స్థాయి", "value": "rt_v_2.5"}
        ]
    },
    ("MENU_RT_VENUES", "hi"): {
        "text": "🏟️ **RT: स्थान और अधिकारी**",
        "buttons": [
            {"name": "ग्राम पंचायत / क्लस्टर स्तर", "value": "rt_v_2.1"},
            {"name": "मंडल स्तर", "value": "rt_v_2.2"},
            {"name": "विधानसभा क्षेत्र स्तर", "value": "rt_v_2.3"},
            {"name": "जिला स्तर", "value": "rt_v_2.4"},
            {"name": "राज्य स्तर", "value": "rt_v_2.5"}
        ]
    },

    ("MENU_RT_DISCIPLINES", "en"): {
        "text": "📅 **RT: Disciplines**",
        "buttons": [
            {"name": "Select Level to View Disciplines", "value": "rt_3.1"},
        ]
    },
    ("MENU_RT_DISCIPLINES", "te"): {
        "text": "📅 **RT: క్రీడా విభాగాలు**",
        "buttons": [
            {"name": "స్థాయిని ఎంచుకోండి", "value": "rt_3.1"},
        ]
    },
    ("MENU_RT_DISCIPLINES", "hi"): {
        "text": "📅 **RT: खेल विधाएं**",
        "buttons": [
            {"name": "स्तर चुनें", "value": "rt_3.1"},
        ]
    },

    ("MENU_RT_HELP", "en"): {
        "text": (
            "🌐 **Help & Language**\n\n"
            "**Helpline Numbers**\n"
            "📞 +917286851734\n\n"
            "**Email Support**\n"
            "Please reach us at: satgcmcup2026@gmail.com\n\n"
            "**Change Language** — choose below:"
        ),
        "buttons": [
            {"name": "English", "value": "1"},
            {"name": "Telugu", "value": "2"},
            {"name": "Hindi", "value": "3"},
            {"name": "Back", "value": "4"},
        ]
    },
    ("MENU_RT_HELP", "te"): {
        "text": (
            "🌐 **సహాయం & భాష**\n\n"
            "**హెల్ప్‌లైన్ నంబర్లు**\n"
            "📞 +917286851734\n\n"
            "**ఇమెయిల్ మద్దతు**\n"
            "దయచేసి మమ్మల్ని సంప్రదించండి: satgcmcup2026@gmail.com\n\n"
            "**భాష మార్చండి** — క్రింద ఒకదాన్ని ఎంచుకోండి:"
        ),
        "buttons": [
            {"name": "English", "value": "1"},
            {"name": "Telugu", "value": "2"},
            {"name": "Hindi", "value": "3"},
            {"name": "వెనక్కి", "value": "4"},
        ]
    },
    ("MENU_RT_HELP", "hi"): {
        "text": (
            "🌐 **सहायता और भाषा**\n\n"
            "**हेल्पलाइन नंबर**\n"
            "📞 +917286851734\n\n"
            "**ईमेल सहायता**\n"
            "कृपया हमसे संपर्क करें: satgcmcup2026@gmail.com\n\n"
            "**भाषा बदलें** — नीचे चुनें:"
        ),
        "buttons": [
            {"name": "English", "value": "1"},
            {"name": "Telugu", "value": "2"},
            {"name": "Hindi", "value": "3"},
            {"name": "वापस", "value": "4"},
        ]
    },

    ("MENU_RT_RE_DISC_OPTS", "en"): {
        "text": "📌 **{game}** — {stadium}\n\nPlease select an option (1–3):",
        "buttons": [
            {"name": "1. Age Criteria", "value": "1"},
            {"name": "2. Fee Details", "value": "2"},
            {"name": "3. Back", "value": "3"},
        ]
    },
    ("MENU_RT_RE_DISC_OPTS", "te"): {
        "text": "📌 **{game}** — {stadium}\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–3):",
        "buttons": [
            {"name": "1. వయస్సు ప్రమాణాలు", "value": "1"},
            {"name": "2. ఫీజు వివరాలు", "value": "2"},
            {"name": "3. వెనక్కి", "value": "3"},
        ]
    },
    ("MENU_RT_RE_DISC_OPTS", "hi"): {
        "text": "📌 **{game}** — {stadium}\n\nकृपया एक विकल्प चुनें (1–3):",
        "buttons": [
            {"name": "1. आयु मानदंड", "value": "1"},
            {"name": "2. शुल्क विवरण", "value": "2"},
            {"name": "3. वापस", "value": "3"},
        ]
    },

    ("TXT_BTN_BACK_SHORT", "en"): {"text": "Back", "buttons": []},
    ("TXT_BTN_BACK_SHORT", "te"): {"text": "వెనక్కి", "buttons": []},
    ("TXT_BTN_BACK_SHORT", "hi"): {"text": "वापस", "buttons": []},

    # --- RT GROUP MENUS ---
    ("MENU_RT_GROUP_SPORTS", "en"): {
        "text": "🏅 **RT: Disciplines & Schedules**",
        "buttons": [
            {"name": "Disciplines", "value": "rt_3.1"},
            {"name": "Schedules & Fixtures", "value": "rt_3.2"},
            {"name": "Medal Tally", "value": "rt_3.3"}
        ]
    },
    ("MENU_RT_GROUP_SPORTS", "te"): {
        "text": "🏅 **RT: క్రీడలు & మ్యాచ్‌లు**",
        "buttons": [
            {"name": "క్రీడా విభాగాలు", "value": "rt_3.1"},
            {"name": "షెడ్యూల్ & ఫిక్చర్స్", "value": "rt_3.2"},
            {"name": "పతకాల పట్టిక", "value": "rt_3.3"}
        ]
    },
    ("MENU_RT_GROUP_SPORTS", "hi"): {
        "text": "🏅 **RT: खेल और मैच**",
        "buttons": [
            {"name": "खेल विधाएं", "value": "rt_3.1"},
            {"name": "अनुसूची और जुड़नार", "value": "rt_3.2"},
            {"name": "पदक तालिका", "value": "rt_3.3"}
        ]
    },

    ("MENU_RT_GROUP_VENUES", "en"): {
        "text": "🏟️ **RT: Venues & Officials**",
        "buttons": [
            {"name": "List of Venues", "value": "rt_2.1"},
            {"name": "Find District Officers", "value": "rt_2.2"}
        ]
    },
    ("MENU_RT_GROUP_VENUES", "te"): {
        "text": "🏟️ **RT: వేదికలు & అధికారులు**",
        "buttons": [
            {"name": "వేదికల జాబితా", "value": "rt_2.1"},
            {"name": "జిల్లా అధికారులను కనుగొనండి", "value": "rt_2.2"}
        ]
    },
    ("MENU_RT_GROUP_VENUES", "hi"): {
        "text": "🏟️ **RT: स्थान और अधिकारी**",
        "buttons": [
            {"name": "स्थानों की सूची", "value": "rt_2.1"},
            {"name": "जिला अधिकारियों को खोजें", "value": "rt_2.2"}
        ]
    },

    ("MENU_RT_GROUP_HELP", "en"): {
        "text": "📞 **RT: Help & Language**",
        "buttons": [
            {"name": "Help Content", "value": "rt_5.1"},
            {"name": "Email Inquiries", "value": "rt_5.2"},
            {"name": "Choose Language", "value": "rt_5.3"}
        ]
    },
    ("MENU_RT_GROUP_HELP", "te"): {
        "text": "📞 **RT: సహాయం & భాష**",
        "buttons": [
            {"name": "సహాయం", "value": "rt_5.1"},
            {"name": "ఇమెయిల్", "value": "rt_5.2"},
            {"name": "భాషను ఎంచుకోండి", "value": "rt_5.3"}
        ]
    },
    ("MENU_RT_GROUP_HELP", "hi"): {
        "text": "📞 **RT: सहायता और भाषा**",
        "buttons": [
            {"name": "सहायता सामग्री", "value": "rt_5.1"},
            {"name": "ईमेल पूछताछ", "value": "rt_5.2"},
            {"name": "भाषा चुनें", "value": "rt_5.3"}
        ]
    },

    # --- RT SUB-MENUS ---
    ("MENU_RT_SCHEDULE", "en"): {
        "text": "🏆 **RT: Schedules**",
        "buttons": [
            {"name": "Tournament Schedule", "value": "rt_3.2.1"},
            {"name": "Game Search", "value": "rt_3.2.2"}
        ]
    },
    ("MENU_RT_MEDALS", "en"): {
        "text": "🏅 **RT: Medal Tally**",
        "buttons": [
            {"name": "View Overall Table", "value": "rt_3.3.1"}
        ]
    },

    ("MENU_RT_PLAYER_STATUS", "en"): {
        "text": "📥 **RT: Player Status**",
        "buttons": [
            {"name": "Search by Phone No", "value": "rt_4.1"},
            {"name": "Search by Receipt No", "value": "rt_4.2"}
        ]
    },
    ("MENU_RT_PLAYER_STATUS", "te"): {
        "text": "📥 **RT: ప్లేయర్ స్థితి**",
        "buttons": [
            {"name": "ఫోన్ నంబర్ ద్వారా శోధించండి", "value": "rt_4.1"},
            {"name": "రశీదు సంఖ్య ద్వారా శోధించండి", "value": "rt_4.2"}
        ]
    },
    ("MENU_RT_PLAYER_STATUS", "hi"): {
        "text": "📥 **RT: खिलाड़ी की स्थिति**",
        "buttons": [
            {"name": "फोन नंबर द्वारा खोजें", "value": "rt_4.1"},
            {"name": "रसीद संख्या द्वारा खोजें", "value": "rt_4.2"}
        ]
    },

    # --- MAIN MENU ---
    ("MAIN_MENU", "en"): {
        "text": "🏆 **Welcome to Sports Authority of Telangana (SATG) – 2nd Edition of Chief Minister’s Cup 2025–26** 👋\n\nI can help players, parents, coaches, and officials.",
        "buttons": [
            {"name": "Registration & Eligibility", "value": "1"},
            {"name": "Disciplines & Schedules", "value": "2"},
            {"name": "Venues & Officials", "value": "3"},
            {"name": "Player Status", "value": "4"},
            {"name": "Help & Language", "value": "5"},
            {"name": "🔄 Switch Bot", "value": "switch_bot"}
        ]
    },
    ("MAIN_MENU", "te"): {
        "text": "🏆 **స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ (SATG) – ముఖ్యమంత్రి కప్ 2025–26 రెండవ ఎడిషన్‌కు స్వాగతం** 👋\n\nక్రీడాకారులు, తల్లిదండ్రులు, కోచ్‌లు మరియు అధికారులు అవసరమైన సమాచారాన్ని నేను అందిస్తాను.",
        "buttons": [
            {"name": "రిజిస్ట్రేషన్ & అర్హత", "value": "1"},
            {"name": "క్రీడలు & మ్యాచ్‌లు", "value": "2"},
            {"name": "వేదికలు & అధికారులు", "value": "3"},
            {"name": "ప్లేయర్ వివరాలు", "value": "4"},
            {"name": "సహాయం & భాష", "value": "5"},
            {"name": "🔄 బాట్ మార్చండి", "value": "switch_bot"}
        ]
    },
    ("MAIN_MENU", "hi"): {
        "text": "🏆 **स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना (SATG) – मुख्यमंत्री कप 2025–26 के द्वितीय संस्करण में आपका स्वागत है** 👋\n\nमैं खिलाड़ियों, अभिभावकों, कोचों और अधिकारियों की सहायता कर सकता हूँ।",
        "buttons": [
            {"name": "पंजीकरण और पात्रता", "value": "1"},
            {"name": "खेल और मैच", "value": "2"},
            {"name": "स्थान और अधिकारी", "value": "3"},
            {"name": "खिलाड़ी की स्थिति", "value": "4"},
            {"name": "सहायता और भाषा", "value": "5"},
            {"name": "🔄 बॉट बदलें", "value": "switch_bot"}
        ]
    },
    # --- REGULAR TRAINEE MAIN MENU ---
    ("MENU_REGULAR_MAIN", "en"): {
        "text": "🏅 **Regular Trainees** 👋\n\nPlease select an option (1–6):",
        "buttons": [
            {"name": "1. Registration & Eligibility", "value": "1"},
            {"name": "2. Disciplines", "value": "2"},
            {"name": "3. Venues & Officials", "value": "3"},
            {"name": "4. Payment Status & ID Card", "value": "4"},
            {"name": "5. Help & Language", "value": "5"},
            {"name": "6. Switch Bot", "value": "6"},
        ]
    },
    ("MENU_REGULAR_MAIN", "te"): {
        "text": "🏅 **రెగ్యులర్ ట్రైనీస్** 👋\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–6):",
        "buttons": [
            {"name": "1. రిజిస్ట్రేషన్ & అర్హత", "value": "1"},
            {"name": "2. క్రీడా శాఖలు", "value": "2"},
            {"name": "3. వేదికలు & అధికారులు", "value": "3"},
            {"name": "4. చెల్లింపు & ID కార్డ్", "value": "4"},
            {"name": "5. సహాయం & భాష", "value": "5"},
            {"name": "6. బాట్ మార్చండి", "value": "6"},
        ]
    },
    ("MENU_REGULAR_MAIN", "hi"): {
        "text": "🏅 **नियमित प्रशिक्षु** 👋\n\nकृपया एक विकल्प चुनें (1–6):",
        "buttons": [
            {"name": "1. पंजीकरण और पात्रता", "value": "1"},
            {"name": "2. अनुशासन / खेल", "value": "2"},
            {"name": "3. स्थान और अधिकारी", "value": "3"},
            {"name": "4. भुगतान स्थिति और आईडी कार्ड", "value": "4"},
            {"name": "5. सहायता और भाषा", "value": "5"},
            {"name": "6. बॉट बदलें", "value": "6"},
        ]
    },

    # --- SUMMER CAMP MAIN ---
    ("MENU_SUMMER_MAIN", "en"): {
        "text": "☀️ **Summer Camp** 👋\n\nPlease select an option (1–6):",
        "buttons": [
            {"name": "1. Registration", "value": "1"},
            {"name": "2. Disciplines", "value": "2"},
            {"name": "3. Venues & Officials", "value": "3"},
            {"name": "4. Payment & Downloads", "value": "4"},
            {"name": "5. Help & Language", "value": "5"},
            {"name": "6. Switch Bot", "value": "6"},
        ]
    },
    ("MENU_SUMMER_MAIN", "te"): {
        "text": "☀️ **సమ్మర్ క్యాంప్** 👋\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–6):",
        "buttons": [
            {"name": "1. రిజిస్ట్రేషన్", "value": "1"},
            {"name": "2. క్రీడా శాఖలు", "value": "2"},
            {"name": "3. వేదికలు & అధికారులు", "value": "3"},
            {"name": "4. చెల్లింపు & డౌన్‌లోడ్‌లు", "value": "4"},
            {"name": "5. సహాయం & భాష", "value": "5"},
            {"name": "6. బాట్ మార్చండి", "value": "6"},
        ]
    },
    ("MENU_SUMMER_MAIN", "hi"): {
        "text": "☀️ **समर कैंप** 👋\n\nकृपया एक विकल्प चुनें (1–6):",
        "buttons": [
            {"name": "1. पंजीकरण", "value": "1"},
            {"name": "2. खेल / अनुशासन", "value": "2"},
            {"name": "3. स्थान और अधिकारी", "value": "3"},
            {"name": "4. भुगतान और डाउनलोड", "value": "4"},
            {"name": "5. सहायता और भाषा", "value": "5"},
            {"name": "6. बॉट बदलें", "value": "6"},
        ]
    },

    # --- KHELO INDIA 8TH EDITION MAIN ---
    ("MENU_KI_MAIN", "en"): {
        "text": "🏅 **Khelo India 8th Edition** 👋\n\nPlease select an option (1–4):",
        "buttons": [
            {"name": "1. Venues", "value": "ki_1"},
            {"name": "2. Disciplines", "value": "ki_2"},
            {"name": "3. Schedule", "value": "ki_3"},
            {"name": "4. Switch Bot", "value": "ki_4"},
        ]
    },
    ("MENU_KI_MAIN", "te"): {
        "text": "🏅 **ఖేలో ఇండియా 8వ ఎడిషన్** 👋\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–4):",
        "buttons": [
            {"name": "1. వేదికలు", "value": "ki_1"},
            {"name": "2. క్రీడా విభాగాలు", "value": "ki_2"},
            {"name": "3. షెడ్యూల్", "value": "ki_3"},
            {"name": "4. బాట్ మార్చండి", "value": "ki_4"},
        ]
    },
    ("MENU_KI_MAIN", "hi"): {
        "text": "🏅 **खेलो इंडिया 8वां संस्करण** 👋\n\nकृपया एक विकल्प चुनें (1–4):",
        "buttons": [
            {"name": "1. स्थान", "value": "ki_1"},
            {"name": "2. खेल विधाएं", "value": "ki_2"},
            {"name": "3. कार्यक्रम", "value": "ki_3"},
            {"name": "4. बॉट बदलें", "value": "ki_4"},
        ]
    },

    ("TXT_KI_VENUES", "en"): {
        "text": (
            "🏟️ **Khelo India 8th Edition – Venues**\n\n"
            "1. <Venue name> – <City>\n"
            "2. <Venue name> – <City>\n"
            "3. <Venue name> – <City>"
        ),
        "buttons": []
    },
    ("TXT_KI_DISCIPLINES", "en"): {
        "text": (
            "🏅 **Khelo India 8th Edition – Disciplines**\n\n"
            "• <Discipline>\n"
            "• <Discipline>\n"
            "• <Discipline>"
        ),
        "buttons": []
    },
    ("TXT_KI_SCHEDULE", "en"): {
        "text": (
            "📅 **Khelo India 8th Edition – Schedule**\n\n"
            "🔸 <DD Mon YYYY> – Opening Ceremony\n"
            "🔸 <DD Mon – DD Mon> – <Discipline> at <Venue>\n"
            "🔸 <DD Mon YYYY> – Closing Ceremony"
        ),
        "buttons": []
    },

    ("MENU_SC_RE_DISC_OPTS", "en"): {
        "text": "📌 **{game}** — {stadium}\n\nPlease select an option (1–3):",
        "buttons": [
            {"name": "1. Age Criteria", "value": "1"},
            {"name": "2. Fee Details", "value": "2"},
            {"name": "3. Back", "value": "3"},
        ]
    },
    ("MENU_SC_RE_DISC_OPTS", "te"): {
        "text": "📌 **{game}** — {stadium}\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–3):",
        "buttons": [
            {"name": "1. వయస్సు ప్రమాణాలు", "value": "1"},
            {"name": "2. ఫీజు వివరాలు", "value": "2"},
            {"name": "3. వెనక్కి", "value": "3"},
        ]
    },
    ("MENU_SC_RE_DISC_OPTS", "hi"): {
        "text": "📌 **{game}** — {stadium}\n\nकृपया एक विकल्प चुनें (1–3):",
        "buttons": [
            {"name": "1. आयु मानदंड", "value": "1"},
            {"name": "2. शुल्क विवरण", "value": "2"},
            {"name": "3. वापस", "value": "3"},
        ]
    },

    ("MENU_SC_HELP", "en"): {
        "text": "🌐 **Help & Language**\n\nPlease select an option (1–4):",
        "buttons": [
            {"name": "1. Helpline Numbers", "value": "1"},
            {"name": "2. Email Support", "value": "2"},
            {"name": "3. Change Language", "value": "3"},
            {"name": "4. Back", "value": "4"},
        ]
    },
    ("MENU_SC_HELP", "te"): {
        "text": "🌐 **సహాయం & భాష**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి (1–4):",
        "buttons": [
            {"name": "1. హెల్ప్‌లైన్ నంబర్లు", "value": "1"},
            {"name": "2. ఇమెయిల్ మద్దతు", "value": "2"},
            {"name": "3. భాష మార్చండి", "value": "3"},
            {"name": "4. వెనక్కి", "value": "4"},
        ]
    },
    ("MENU_SC_HELP", "hi"): {
        "text": "🌐 **सहायता और भाषा**\n\nकृपया एक विकल्प चुनें (1–4):",
        "buttons": [
            {"name": "1. हेल्पलाइन नंबर", "value": "1"},
            {"name": "2. ईमेल सहायता", "value": "2"},
            {"name": "3. भाषा बदलें", "value": "3"},
            {"name": "4. वापस", "value": "4"},
        ]
    },

    ("TXT_SC_PICK_STADIUM", "en"): {"text": "🏟️ **Step 1: Select Stadium**\n\nPlease select an option:", "buttons": []},
    ("TXT_SC_PICK_STADIUM", "te"): {"text": "🏟️ **దశ 1: స్టేడియం ఎంచుకోండి**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి:", "buttons": []},
    ("TXT_SC_PICK_STADIUM", "hi"): {"text": "🏟️ **चरण 1: स्टेडियम चुनें**\n\nकृपया एक विकल्प चुनें:", "buttons": []},

    ("TXT_SC_PICK_DISCIPLINE", "en"): {"text": "🏅 **Step 2: Select Discipline**\n\nPlease select an option:", "buttons": []},
    ("TXT_SC_PICK_DISCIPLINE", "te"): {"text": "🏅 **దశ 2: క్రీడ ఎంచుకోండి**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి:", "buttons": []},
    ("TXT_SC_PICK_DISCIPLINE", "hi"): {"text": "🏅 **चरण 2: खेल चुनें**\n\nकृपया एक विकल्प चुनें:", "buttons": []},

    ("TXT_SC_REGISTRATION", "en"): {
        "text": "To Register:\nhttps://satgasc.telangana.gov.in/",
        "buttons": []
    },
    ("TXT_SC_REGISTRATION", "te"): {
        "text": "నమోదు చేసుకోవడానికి:\nhttps://satgasc.telangana.gov.in/",
        "buttons": []
    },
    ("TXT_SC_REGISTRATION", "hi"): {
        "text": "पंजीकरण के लिए:\nhttps://satgasc.telangana.gov.in/",
        "buttons": []
    },

    ("TXT_SC_PAYMENT_DOWNLOADS", "en"): {
        "text": (
            "**Payment Status**\n"
            "* [Summer camp — verify payment (official portal)](https://satgasc.telangana.gov.in/)\n\n"
            "**Download ID Card**\n"
            "* [Summer camp — ID card download (official portal)](https://satgasc.telangana.gov.in/)\n\n"
            "**Participation certificate**\n"
            "* [Summer camp — certificate download (official portal)](https://satgasc.telangana.gov.in/)"
        ),
        "buttons": []
    },
    ("TXT_SC_PAYMENT_DOWNLOADS", "te"): {
        "text": (
            "**చెల్లింపు స్థితి**\n"
            "* [సమ్మర్ క్యాంప్ — చెల్లింపు ధృవీకరణ (అధికారిక పోర్టల్)](https://satgasc.telangana.gov.in/)\n\n"
            "**ID కార్డ్ డౌన్‌లోడ్**\n"
            "* [సమ్మర్ క్యాంప్ — ID కార్డ్ (అధికారిక పోర్టల్)](https://satgasc.telangana.gov.in/)\n\n"
            "**పాల్గొనే ధృవీకరణ పత్రం**\n"
            "* [సమ్మర్ క్యాంప్ — సర్టిఫికేట్ (అధికారిక పోర్టల్)](https://satgasc.telangana.gov.in/)"
        ),
        "buttons": []
    },
    ("TXT_SC_PAYMENT_DOWNLOADS", "hi"): {
        "text": (
            "**भुगतान स्थिति**\n"
            "* [समर कैंप — भुगतान सत्यापन (आधिकारिक पोर्टल)](https://satgasc.telangana.gov.in/)\n\n"
            "**आईडी कार्ड डाउनलोड**\n"
            "* [समर कैंप — आईडी कार्ड (आधिकारिक पोर्टल)](https://satgasc.telangana.gov.in/)\n\n"
            "**भागीदारी प्रमाणपत्र**\n"
            "* [समर कैंप — प्रमाणपत्र (आधिकारिक पोर्टल)](https://satgasc.telangana.gov.in/)"
        ),
        "buttons": []
    },

    ("ERR_SC_VALID_OPTION", "en"): {"text": "Please select a valid option", "buttons": []},
    ("ERR_SC_VALID_OPTION", "te"): {"text": "దయచేసి సరైన ఎంపికను ఎంచుకోండి", "buttons": []},
    ("ERR_SC_VALID_OPTION", "hi"): {"text": "कृपया एक मान्य विकल्प चुनें", "buttons": []},

    ("ERR_SC_NO_DATA", "en"): {"text": "No data available", "buttons": []},
    ("ERR_SC_NO_DATA", "te"): {"text": "డేటా అందుబాటులో లేదు", "buttons": []},
    ("ERR_SC_NO_DATA", "hi"): {"text": "कोई डेटा उपलब्ध नहीं है", "buttons": []},

    ("ERR_SC_NO_AGE", "en"): {"text": "No age criteria available", "buttons": []},
    ("ERR_SC_NO_AGE", "te"): {"text": "వయస్సు ప్రమాణాలు అందుబాటులో లేవు", "buttons": []},
    ("ERR_SC_NO_AGE", "hi"): {"text": "कोई आयु मानदंड उपलब्ध नहीं है", "buttons": []},

    ("ERR_SC_NO_FEE", "en"): {"text": "No fee details available", "buttons": []},
    ("ERR_SC_NO_FEE", "te"): {"text": "ఫీజు వివరాలు అందుబాటులో లేవు", "buttons": []},
    ("ERR_SC_NO_FEE", "hi"): {"text": "कोई शुल्क विवरण उपलब्ध नहीं है", "buttons": []},

    ("TXT_SC_FEE_MULTI_INTRO", "en"): {
        "text": (
            "Summer Camp **fees and age limits vary by stadium**. Details for each venue below.\n\n"
            "**Coach / contact** depends on stadium and sport — e.g. *Who is the coach for Cricket at [stadium name]?* "
            "Or use the menu: **Disciplines** or **Venues & Officials** → pick stadium → pick sport."
        ),
        "buttons": [],
    },
    ("TXT_SC_FEE_MULTI_INTRO", "te"): {
        "text": (
            "సమ్మర్ క్యాంప్ **ఫీజులు మరియు వయస్సు పరిమితులు స్టేడియంపై ఆధారపడతాయి**. ప్రతి వేదిక వివరాలు క్రింద ఉన్నాయి.\n\n"
            "**కోచ్ / సంప్రదింపు** స్టేడియం మరియు క్రీడపై ఆధారపడుతుంది — ఉదా. *[స్టేడియం పేరు]లో క్రికెట్ కోచ్ ఎవరు?* "
            "లేదా మెనూ: **క్రీడా శాఖలు** లేదా **వేదికలు & అధికారులు** → స్టేడియం → క్రీడ."
        ),
        "buttons": [],
    },
    ("TXT_SC_FEE_MULTI_INTRO", "hi"): {
        "text": (
            "समर कैंप में **शुल्क और आयु सीमाएँ स्टेडियम के अनुसार अलग** होती हैं। प्रत्येक स्थान का विवरण नीचे है।\n\n"
            "**कोच / संपर्क** स्टेडियम और खेल पर निर्भर करता है — जैसे *[स्टेडियम] में क्रिकेट कोच कौन है?* "
            "या मेनू: **खेल / अनुशासन** या **स्थान और अधिकारी** → स्टेडियम → खेल चुनें।"
        ),
        "buttons": [],
    },
    ("TXT_SC_AGE_MULTI_INTRO", "en"): {
        "text": "Age criteria **vary by stadium** for this sport (Summer Camp):",
        "buttons": [],
    },
    ("TXT_SC_AGE_MULTI_INTRO", "te"): {
        "text": "ఈ క్రీడకు వయస్సు ప్రమాణాలు (సమ్మర్ క్యాంప్) **స్టేడియంపై ఆధారపడి** మారుతాయి:",
        "buttons": [],
    },
    ("TXT_SC_AGE_MULTI_INTRO", "hi"): {
        "text": "इस खेल के लिए (समर कैंप) आयु मानदंड **स्टेडियम के अनुसार** भिन्न होते हैं:",
        "buttons": [],
    },
    ("TXT_SC_MULTI_VENUE_HINT", "en"): {
        "text": "---\nFor **coach contacts** or one stadium only, name the stadium in your question or use **Venues & Officials** on the main menu.",
        "buttons": [],
    },
    ("TXT_SC_MULTI_VENUE_HINT", "te"): {
        "text": "---\n**కోచ్ సంప్రదింపు** లేదా ఒకే స్టేడియం కోసం, మీ ప్రశ్నలో స్టేడియం పేరు పేర్కొనండి లేదా ప్రధాన మెనూలో **వేదికలు & అధికారులు** వాడండి.",
        "buttons": [],
    },
    ("TXT_SC_MULTI_VENUE_HINT", "hi"): {
        "text": "---\n**कोच संपर्क** या एक ही स्टेडियम के लिए अपने प्रश्न में स्टेडियम का नाम लिखें या मुख्य मेनू में **स्थान और अधिकारी** चुनें।",
        "buttons": [],
    },
    ("TXT_SC_LBL_MIN", "en"): {"text": "Min.", "buttons": []},
    ("TXT_SC_LBL_MIN", "te"): {"text": "కనిష్టం", "buttons": []},
    ("TXT_SC_LBL_MIN", "hi"): {"text": "न्यूनतम", "buttons": []},
    ("TXT_SC_LBL_MAX", "en"): {"text": "Max.", "buttons": []},
    ("TXT_SC_LBL_MAX", "te"): {"text": "గరిష్టం", "buttons": []},
    ("TXT_SC_LBL_MAX", "hi"): {"text": "अधिकतम", "buttons": []},
    ("TXT_SC_LBL_FEE", "en"): {"text": "Fee", "buttons": []},
    ("TXT_SC_LBL_FEE", "te"): {"text": "ఫీజు", "buttons": []},
    ("TXT_SC_LBL_FEE", "hi"): {"text": "शुल्क", "buttons": []},

    ("TXT_SC_RAG_FALLBACK", "en"): {
        "text": (
            "The knowledge search service is not available right now.\n\n"
            "For **fees, age limits, or coach contacts**, type the **sport** (e.g. Cricket) and optionally the **stadium**, "
            "or use the main menu: **Disciplines** or **Venues & Officials** → stadium → sport."
        ),
        "buttons": [],
    },
    ("TXT_SC_RAG_FALLBACK", "te"): {
        "text": (
            "నాలెడ్జ్ శోధన ప్రస్తుతం అందుబాటులో లేదు.\n\n"
            "**ఫీజు, వయస్సు, కోచ్** వివరాలకు **క్రీడ** (ఉదా. క్రికెట్) మరియు అవసరమైతే **స్టేడియం** పేరు టైప్ చేయండి, "
            "లేదా ప్రధాన మెనూ: **క్రీడా శాఖలు** లేదా **వేదికలు & అధికారులు** → స్టేడియం → క్రీడ."
        ),
        "buttons": [],
    },
    ("TXT_SC_RAG_FALLBACK", "hi"): {
        "text": (
            "ज्ञान खोज सेवा अभी उपलब्ध नहीं है।\n\n"
            "**शुल्क, आयु सीमा या कोच** के लिए **खेल** (जैसे क्रिकेट) और यदि हो सके **स्टेडियम** लिखें, "
            "या मुख्य मेनू: **खेल / अनुशासन** या **स्थान और अधिकारी** → स्टेडियम → खेल।"
        ),
        "buttons": [],
    },
    ("TXT_RT_RAG_FALLBACK", "en"): {
        "text": (
            "The knowledge search service is not available right now.\n\n"
            "For **fees, age limits, or incharge contacts**, type the **sport** and optionally the **stadium**, "
            "or use **Disciplines** or **Venues & Officials** from the main menu."
        ),
        "buttons": [],
    },
    ("TXT_RT_RAG_FALLBACK", "te"): {
        "text": (
            "నాలెడ్జ్ శోధన ప్రస్తుతం అందుబాటులో లేదు.\n\n"
            "**ఫీజు, వయస్సు, ఇన్‌ఛార్జి** కోసం **క్రీడ** మరియు అవసరమైతే **స్టేడియం** టైప్ చేయండి, "
            "లేదా ప్రధాన మెనూలో **క్రీడా శాఖలు** లేదా **వేదికలు & అధికారులు** వాడండి."
        ),
        "buttons": [],
    },
    ("TXT_RT_RAG_FALLBACK", "hi"): {
        "text": (
            "ज्ञान खोज सेवा अभी उपलब्ध नहीं है।\n\n"
            "**शुल्क, आयु या प्रभारी संपर्क** के लिए **खेल** और यदि हो सके **स्टेडियम** लिखें, "
            "या मुख्य मेनू में **खेल / अनुशासन** या **स्थान और अधिकारी** चुनें।"
        ),
        "buttons": [],
    },

    # --- REGISTRATION FAQ ---
    ("MENU_REG_FAQ", "en"): {
        "text": "📝 **1. Registration & Eligibility**",
        "buttons": [
            {"name": "How to Register", "value": "1.1"},
            {"name": "Eligibility Rules", "value": "1.2"},
            {"name": "Documents Required", "value": "1.3"},
            {"name": "Registration Status", "value": "1.4"},
            {"name": "FAQs", "value": "1.5"}
        ]
    },
    ("MENU_REG_FAQ", "te"): {
        "text": "📝 **1. రిజిస్ట్రేషన్ & అర్హత**",
        "buttons": [
            {"name": "నమోదు ఎలా చేసుకోవాలి", "value": "1.1"},
            {"name": "అర్హత నియమాలు", "value": "1.2"},
            {"name": "అవసరమైన పత్రాలు", "value": "1.3"},
            {"name": "రిజిస్ట్రేషన్ స్థితి", "value": "1.4"},
            {"name": "తరచుగా అడిగే ప్రశ్నలు (FAQs)", "value": "1.5"}
        ]
    },
    ("MENU_REG_FAQ", "hi"): {
        "text": "📝 **1. पंजीकरण और पात्रता**",
        "buttons": [
            {"name": "पंजीकरण कैसे करें", "value": "1.1"},
            {"name": "पात्रता नियम", "value": "1.2"},
            {"name": "आवश्यक दस्तावेज", "value": "1.3"},
            {"name": "पंजीकरण स्थिति", "value": "1.4"},
            {"name": "अक्सर पूछे जाने वाले प्रश्न (FAQs)", "value": "1.5"}
        ]
    },


    # --- STATIC: REGISTRATION DETAILS ---
    ("TXT_REG_HOWTO", "en"): {"text": "**To Register:**\nVisit the [Official Portal](https://satg.telangana.gov.in/cmcup) and select 'New Registration'.", "buttons": []},
    ("TXT_REG_HOWTO", "te"): {"text": "**నమోదు చేసుకోవడానికి:**\n[అధికారిక పోర్టల్](https://satg.telangana.gov.in/cmcup) ను సందర్శించి 'New Registration' ఎంచుకోండి.", "buttons": []},
    ("TXT_REG_HOWTO", "hi"): {"text": "**पंजीकरण के लिए:**\n[आधिकारिक पोर्टल](https://satg.telangana.gov.in/cmcup) पर जाएं और 'New Registration' चुनें।", "buttons": []},

    ("TXT_REG_RULES", "en"): {"text": "📋 **Eligibility Rules:**\n\n- Age: 5-70 Years.\n- Must be a resident of Telangana.\n- Cannot represent multiple units.\n\n❓ **Want specific age rules?**\nPlease type the name of the sport (e.g., *Kabaddi, Athletics*) below to see specific eligibility criteria.", "buttons": []},
    ("TXT_REG_RULES", "te"): {"text": "📋 **అర్హత నియమాలు:**\n\n- వయస్సు: 5-70 సంవత్సరాలు.\n- తెలంగాణ నివాసి అయి ఉండాలి.\n- బహుళ యూనిట్లకు ప్రాతినిధ్యం వహించకూడదు.\n\n❓ **నిర్దిష్ట వయస్సు నియమాలు కావాలా?**\nనిర్దిష్ట అర్హత ప్రమాణాలను చూడటానికి దయచేసి క్రింద క్రీడ పేరును టైప్ చేయండి (ఉదా. *కబడ్డీ, అథ్లెటిక్స్*).", "buttons": []},
    ("TXT_REG_RULES", "hi"): {"text": "📋 **पात्रता नियम:**\n\n- आयु: 5-70 वर्ष।\n- तेलंगाना का निवासी होना चाहिए।\n- एक से अधिक इकाइयों का प्रतिनिधित्व नहीं कर सकते।\n\n❓ **विशिष्ट आयु नियम चाहते हैं?**\nविशिष्ट पात्रता मानदंड देखने के लिए कृपया नीचे खेल का नाम टाइप करें (जैसे, *कबड्डी, एथलेटिक्स*)।", "buttons": []},

    ("TXT_REG_DOCS", "en"): {"text": "**Documents Required:**\nAadhar Card, Photo, and Address Proof.", "buttons": []},
    ("TXT_REG_DOCS", "te"): {"text": "**అవసరమైన పత్రాలు:**\nఆధార్ కార్డ్, ఫోటో మరియు చిరునామా రుజువు.", "buttons": []},
    ("TXT_REG_DOCS", "hi"): {"text": "**आवश्यक दस्तावेज:**\nआधार कार्ड, फोटो और पते का प्रमाण।", "buttons": []},

    ("TXT_REG_STATUS", "en"): {"text": "🔍 **Check Registration Status:**\n\nPlease use **Option 4 (Player Status)** from the Main Menu to search by Phone or Acknowledgment No.", "buttons": []},
    ("TXT_REG_STATUS", "te"): {"text": "🔍 **రిజిస్ట్రేషన్ స్థితిని తనిఖీ చేయండి:**\n\nఫోన్ లేదా అక్నాలెడ్జ్‌మెంట్ నంబర్ ద్వారా శోధించడానికి దయచేసి ప్రధాన మెనూ నుండి **ఆప్షన్ 4 (ప్లేయర్ వివరాలు)** ని ఉపయోగించండి.", "buttons": []},
    ("TXT_REG_STATUS", "hi"): {"text": "🔍 **पंजीकरण स्थिति की जाँच करें:**\n\nकृपया फोन या पावती संख्या द्वारा खोजने के लिए मुख्य मेनू से **विकल्प 4 (खिलाड़ी की स्थिति)** का उपयोग करें।", "buttons": []},

    ("TXT_REG_FKQ", "en"): {"text": "❓ **General FAQs:**\n\n- *Is it free?* Yes.\n- *Can I play multiple sports?* Yes, if schedules allow.\n- *Where to report?* Check Venue details.", "buttons": []},
    ("TXT_REG_FKQ", "te"): {"text": "❓ **సాధారణ ప్రశ్నలు:**\n\n- *ఇది ఉచితమేనా?* అవును.\n- *నేను బహుళ క్రీడలలో పాల్గొనవచ్చా?* అవును, షెడ్యూల్ అనుమతిస్తే.\n- *ఎక్కడ రిపోర్ట్ చేయాలి?* వేదిక వివరాలను తనిఖీ చేయండి.", "buttons": []},
    ("TXT_REG_FKQ", "hi"): {"text": "❓ **सामान्य प्रश्न:**\n\n- *क्या यह मुफ़्त है?* हाँ।\n- *क्या मैं कई खेल खेल सकता हूँ?* हाँ, यदि समय सारिणी अनुमति देती है।\n- *कहाँ रिपोर्ट करें?* स्थान विवरण देखें।", "buttons": []},

    # --- SPORTS GROUP ---
    ("MENU_GROUP_SPORTS", "en"): {
        "text": "🏅 **2. Disciplines & Schedules**",
        "buttons": [
            {"name": "Disciplines", "value": "2.1"},
            {"name": "Schedules & Fixtures", "value": "2.2"},
            {"name": "Medal Tally", "value": "2.3"}
        ]
    },
    ("MENU_GROUP_SPORTS", "te"): {
        "text": "🏅 **2. క్రీడలు & మ్యాచ్‌లు**",
        "buttons": [
            {"name": "క్రీడా విభాగాలు", "value": "2.1"},
            {"name": "షెడ్యూల్ & ఫిక్చర్స్", "value": "2.2"},
            {"name": "పతకాల పట్టిక", "value": "2.3"}
        ]
    },
    ("MENU_GROUP_SPORTS", "hi"): {
        "text": "🏅 **2. खेल और मैच**",
        "buttons": [
            {"name": "खेल विधाएं", "value": "2.1"},
            {"name": "अनुसूची और जुड़नार", "value": "2.2"},
            {"name": "पदक तालिका", "value": "2.3"}
        ]
    },
    
    # --- VENUES GROUP ---
    ("MENU_GROUP_VENUES", "en"): {
        "text": "🏟️ **3. Venues & Officials - Select Level**\n\nChoose a level to view details:",
        "buttons": [
            {"name": "Gram Panchayat / Cluster Level", "value": "venue_cluster"},
            {"name": "Mandal Level", "value": "venue_mandal"},
            {"name": "Assembly Constituency Level", "value": "venue_assembly"},
            {"name": "District Level", "value": "venue_district"},
            {"name": "State Level", "value": "venue_state"}
        ]
    },
    ("MENU_GROUP_VENUES", "te"): {
        "text": "🏟️ **3. వేదికలు & అధికారులు - స్థాయిని ఎంచుకోండి**\n\nవివరాలను వీక్షించడానికి స్థాయిని ఎంచుకోండి:",
        "buttons": [
            {"name": "గ్రామ పంచాయతీ / క్లస్టర్ స్థాయి", "value": "venue_cluster"},
            {"name": "మండల స్థాయి", "value": "venue_mandal"},
            {"name": "అసెంబ్లీ నియోజకవర్గ స్థాయి", "value": "venue_assembly"},
            {"name": "జిల్లా స్థాయి", "value": "venue_district"},
            {"name": "రాష్ట్ర స్థాయి", "value": "venue_state"}
        ]
    },
    ("MENU_GROUP_VENUES", "hi"): {
        "text": "🏟️ **3. स्थान और अधिकारी - स्तर चुनें**\n\nविवरण देखने के लिए एक स्तर चुनें:",
        "buttons": [
            {"name": "ग्राम पंचायत / क्लस्टर स्तर", "value": "venue_cluster"},
            {"name": "मंडल स्तर", "value": "venue_mandal"},
            {"name": "विधानसभा क्षेत्र स्तर", "value": "venue_assembly"},
            {"name": "जिला स्तर", "value": "venue_district"},
            {"name": "राज्य स्तर", "value": "venue_state"}
        ]
    },

    # --- HELP GROUP ---
    ("MENU_GROUP_HELP", "en"): {
        "text": "📞 **5. Help & Language**",
        "buttons": [
            {"name": "Helpline Numbers", "value": "5.1"},
            {"name": "Email Support", "value": "5.2"},
            {"name": "Change Language", "value": "5.3"}
        ]
    },
    ("MENU_GROUP_HELP", "te"): {
        "text": "📞 **5. సహాయం & భాష**",
        "buttons": [
            {"name": "హెల్ప్‌లైన్ నంబర్లు", "value": "5.1"},
            {"name": "ఇమెయిల్ మద్దతు", "value": "5.2"},
            {"name": "భాషను మార్చండి", "value": "5.3"}
        ]
    },
    ("MENU_GROUP_HELP", "hi"): {
        "text": "📞 **5. सहायता और भाषा**",
        "buttons": [
            {"name": "हेल्पलाइन नंबर", "value": "5.1"},
            {"name": "ईमेल सहायता", "value": "5.2"},
            {"name": "भाषा बदलें", "value": "5.3"}
        ]
    },

    # --- LANGUAGE SELECT ---
    ("MENU_LANGUAGE", "en"): {
         "text": "🌐 **5.3 Select Language**",
         "buttons": [
             {"name": "English", "value": "1"},
             {"name": "తెలుగు (Telugu)", "value": "2"},
             {"name": "हिन्दी (Hindi)", "value": "3"}
         ]
    },
    ("MENU_LANGUAGE", "te"): {
         "text": "🌐 **5.3 భాషను ఎంచుకోండి**",
         "buttons": [
             {"name": "English", "value": "1"},
             {"name": "తెలుగు (Telugu)", "value": "2"},
             {"name": "हिन्दी (Hindi)", "value": "3"}
         ]
    },
    ("MENU_LANGUAGE", "hi"): {
         "text": "🌐 **5.3 भाषा चुनें**",
         "buttons": [
             {"name": "English", "value": "1"},
             {"name": "తెలుగు (Telugu)", "value": "2"},
             {"name": "हिन्दी (Hindi)", "value": "3"}
         ]
    },

    # --- LIST MENUS (Disciplines) ---
    ("MENU_DISCIPLINES", "en"): {
        "text": "📅 **2.1 Sports Disciplines - Select Level**\n\nChoose a level to view sports:",
        "buttons": [
            {"name": "Gram Panchayat / Cluster Level", "value": "LEVEL_1"},
            {"name": "Mandal Level", "value": "LEVEL_2"},
            {"name": "Assembly Constituency Level", "value": "LEVEL_3"},
            {"name": "District Level", "value": "LEVEL_4"},
            {"name": "State Level", "value": "LEVEL_5"}
        ]
    },
    ("MENU_DISCIPLINES", "te"): {
        "text": "📅 **2.1 క్రీడా విభాగాలు - స్థాయిని ఎంచుకోండి**\n\nక్రీడలను వీక్షించడానికి స్థాయిని ఎంచుకోండి:",
        "buttons": [
            {"name": "గ్రామ పంచాయతీ / క్లస్టర్ స్థాయి", "value": "LEVEL_1"},
            {"name": "మండల స్థాయి", "value": "LEVEL_2"},
            {"name": "అసెంబ్లీ నియోజకవర్గ స్థాయి", "value": "LEVEL_3"},
            {"name": "జిల్లా స్థాయి", "value": "LEVEL_4"},
            {"name": "రాష్ట్ర స్థాయి", "value": "LEVEL_5"}
        ]
    },
    ("MENU_DISCIPLINES", "hi"): {
        "text": "📅 **2.1 खेल विधाएं - स्तर चुनें**\n\nखेल देखने के लिए एक स्तर चुनें:",
        "buttons": [
            {"name": "ग्राम पंचायत / क्लस्टर स्तर", "value": "LEVEL_1"},
            {"name": "मंडल स्तर", "value": "LEVEL_2"},
            {"name": "विधानसभा क्षेत्र स्तर", "value": "LEVEL_3"},
            {"name": "जिला स्तर", "value": "LEVEL_4"},
            {"name": "राज्य स्तर", "value": "LEVEL_5"}
        ]
    },

    # --- SCHEDULE ---
    ("MENU_SCHEDULE", "en"): {
        "text": "🏆 **2.2 Schedules**",
        "buttons": [
            {"name": "Tournament Schedule", "value": "2.2.1"},
            {"name": "Games Schedule", "value": "2.2.2"}
        ]
    },
    ("MENU_SCHEDULE", "te"): {
        "text": "🏆 **2.2 షెడ్యూల్స్**",
        "buttons": [
            {"name": "టోర్నమెంట్ షెడ్యూల్", "value": "2.2.1"},
            {"name": "గేమ్స్ షెడ్యూల్", "value": "2.2.2"}
        ]
    },
    ("MENU_SCHEDULE", "hi"): {
        "text": "🏆 **2.2 अनुसूचियां**",
        "buttons": [
            {"name": "टूर्नामेंट अनुसूची", "value": "2.2.1"},
            {"name": "खेल अनुसूची", "value": "2.2.2"}
        ]
    },

    # --- VENUES ---
    ("MENU_VENUES", "en"): {
        "text": "📜 **Venues Information**\n\n⚠️ *Data coming soon for Venues.*",
        "buttons": []
    },
    ("MENU_VENUES", "te"): {
        "text": "📜 **వేదికల సమాచారం**\n\n⚠️ *వేదికల డేటా త్వరలో అందుబాటులోకి వస్తుంది.*",
        "buttons": []
    },
    ("MENU_VENUES", "hi"): {
        "text": "📜 **स्थान जानकारी**\n\n⚠️ *स्थान डेटा जल्द ही आ रहा है।*",
        "buttons": []
    },

    # --- OFFICERS ---
    ("MENU_OFFICERS", "en"): {
        "text": "📊 **Special Officers / In-Charge Details**",
        "buttons": [
            {"name": "District Officers", "value": "1"},
            {"name": "Venue In-Charge", "value": "2"}
        ]
    },
    ("MENU_OFFICERS", "te"): {
        "text": "📊 **స్పెషల్ ఆఫీసర్ / ఇన్-ఛార్జ్ వివరాలు**",
        "buttons": [
            {"name": "జిల్లా అధికారులు", "value": "1"},
            {"name": "వెన్యూ ఇన్-ఛార్జ్", "value": "2"}
        ]
    },
    ("MENU_OFFICERS", "hi"): {
        "text": "📊 **विशेष अधिकारी / इन-चार्ज विवरण**",
        "buttons": [
            {"name": "जिला अधिकारी", "value": "1"},
            {"name": "वेन्यू इन-चार्ज", "value": "2"}
        ]
    },

    # --- PLAYER STATUS ---
    ("MENU_PLAYER_STATUS", "en"): {
        "text": "📥 **4. Player Status**",
        "buttons": [
            {"name": "Search by Phone No", "value": "1"},
            {"name": "Search by Acknowledgment No", "value": "2"}
        ]
    },
    ("MENU_PLAYER_STATUS", "te"): {
        "text": "📥 **4. ప్లేయర్ స్థితి**",
        "buttons": [
            {"name": "ఫోన్ నంబర్ ద్వారా శోధించండి", "value": "1"},
            {"name": "అక్నాలెడ్జ్‌మెంట్ నంబర్ ద్వారా శోధించండి", "value": "2"}
        ]
    },
    ("MENU_PLAYER_STATUS", "hi"): {
        "text": "📥 **4. खिलाड़ी की स्थिति**",
        "buttons": [
            {"name": "फोन नंबर द्वारा खोजें", "value": "1"},
            {"name": "पावती संख्या द्वारा खोजें", "value": "2"}
        ]
    },

    # --- MEDALS ---
    ("MENU_MEDALS", "en"): {
        "text": "📍 **2.3 Medal Tally**\n\n🏆 District-wise Medal Tally will be available here:\n👉 [View Medal Tally](https://satg.telangana.gov.in/cmcup/getmedaltally)",
        "buttons": []
    },
    ("MENU_MEDALS", "te"): {
        "text": "📍 **2.3 పతకాల పట్టిక**\n\n🏆 రాష్ట్ర స్థాయి పోటీలు ప్రారంభమయ్యాక జిల్లా వారీగా పతకాల పట్టిక అందుబాటులోకి వస్తుంది.\nవేచి ఉండండి!",
        "buttons": []
    },
    ("MENU_MEDALS", "hi"): {
        "text": "📍 **2.3 पदक तालिका**\n\n🏆 राज्य स्तरीय प्रतियोगिताओं के शुरू होने के बाद जिलेवार पदक तालिका उपलब्ध होगी।\nबने रहें!",
        "buttons": []
    },

    ("TXT_MEDAL_TALLY_PUBLIC", "en"): {
        "text": "🏆 **Medal Tally**\n\nDistrict-wise medal tally is published on the official portal:\n👉 [View Medal Tally](https://satg.telangana.gov.in/cmcup/getmedaltally)",
        "buttons": [],
    },
    ("TXT_MEDAL_TALLY_PUBLIC", "te"): {
        "text": "🏆 **పతకాల పట్టిక**\n\nజిల్లా వారీగా పతకాల పట్టిక అధికారిక వెబ్‌సైట్‌లో అందుబాటులో ఉంటుంది:\n👉 [పతకాల పట్టిక చూడండి](https://satg.telangana.gov.in/cmcup/getmedaltally)",
        "buttons": [],
    },
    ("TXT_MEDAL_TALLY_PUBLIC", "hi"): {
        "text": "🏆 **पदक तालिका**\n\nजिलेवार पदक तालिका आधिकारिक पोर्टल पर उपलब्ध है:\n👉 [पदक तालिका देखें](https://satg.telangana.gov.in/cmcup/getmedaltally)",
        "buttons": [],
    },
    
    # --- HELPDESK ---
    ("MENU_HELPDESK", "en"): {
         "text": "📞 **Helpdesk & Support**",
         "buttons": [
             {"name": "State Helpline Numbers", "value": "1"},
             {"name": "District Sports Officers", "value": "2"},
             {"name": "Email Support", "value": "3"},
             {"name": "Email Support", "value": "3"}
         ]
    },
    ("MENU_HELPDESK", "te"): {
         "text": "📞 **హెల్ప్‌డెస్క్ & మద్దతు**",
         "buttons": [
             {"name": "రాష్ట్ర హెల్ప్‌లైన్ నంబర్లు", "value": "1"},
             {"name": "జిల్లా క్రీడా అధికారులు", "value": "2"},
             {"name": "ఇమెయిల్ మద్దతు", "value": "3"},
             {"name": "ఇమెయిల్ మద్దతు", "value": "3"}
         ]
    },
    ("MENU_HELPDESK", "hi"): {
         "text": "📞 **हेल्पडेस्क और सहायता**",
         "buttons": [
             {"name": "राज्य हेल्पलाइन नंबर", "value": "1"},
             {"name": "जिला खेल अधिकारी", "value": "2"},
             {"name": "ईमेल सहायता", "value": "3"},
             {"name": "ईमेल सहायता", "value": "3"}
         ]
    },

    # --- INPUT PROMPTS (No Buttons) ---
    ("MENU_OFFICERS_DISTRICT", "en"): {
        "text": "👮‍♂️ **3.2 District Sports Officers**\n\nPlease enter the **District Name** to find the District Sports Officer details.\nExample: *'Warangal', 'Khammam', 'Nalgonda'*",
    },
    ("MENU_OFFICERS_DISTRICT", "te"): {
        "text": "👮‍♂️ **3.2 జిల్లా క్రీడా అధికారులు**\n\nజిల్లా క్రీడా అధికారి వివరాలను కనుగొనడానికి దయచేసి **జిల్లా పేరు** నమోదు చేయండి.\nఉదాహరణ: *'వరంగల్', 'ఖమ్మం', 'నల్గొండ'*",
    },
    ("MENU_OFFICERS_DISTRICT", "hi"): {
        "text": "👮‍♂️ **3.2 जिला खेल अधिकारी**\n\nजिला खेल अधिकारी का विवरण खोजने के लिए कृपया **जिले का नाम** दर्ज करें।\nउदाहरण: *'वारंगल', 'खम्मम', 'नलगोंडा'*",
    },

    ("MENU_OFFICERS_CLUSTER", "en"): {
        "text": "🏟️ **3.3 Venue In-Charge (Cluster/Village)**\n\nPlease enter the **Cluster Name** to find the In-Charge details.\nExample: *'Akinepalli', 'Dammapeta', 'Allipalli'*",
    },
    ("MENU_OFFICERS_CLUSTER", "te"): {
        "text": "🏟️ **3.3 వెన్యూ ఇన్-ఛార్జ్ (క్లస్టర్/గ్రామం)**\n\nఇన్-ఛార్జ్ వివరాలను కనుగొనడానికి దయచేసి **క్లస్టర్ పేరు** నమోదు చేయండి.\nఉదాహరణ: *'అకినేపల్లి', 'దమ్మపేట', 'అల్లిపల్లి'*",
    },
    ("MENU_OFFICERS_CLUSTER", "hi"): {
        "text": "🏟️ **3.3 वेन्यू इन-चार्ज (क्लस्टर/गाँव)**\n\nइन-चार्ज विवरण खोजने के लिए कृपया **क्लस्टर का नाम** दर्ज करें।\nउदाहरण: *'अकिनेपल्ली', 'दम्मपेटा', 'अल्लीपल्ली'*",
    },

    ("MENU_OFFICERS_MANDAL", "en"): {
        "text": "🏫 **Mandal Level In-Charge**\n\nPlease enter the **Mandal Name** to find the Mandal Educational Officer (MEO) details.\nExample: *'Jainad', 'Bela', 'Bheempoor'*",
    },
    ("MENU_OFFICERS_MANDAL", "te"): {
        "text": "🏫 **మండల స్థాయి ఇన్-ఛార్జ్**\n\nమండల విద్యాధికారి (MEO) వివరాలను కనుగొనడానికి దయచేసి **మండలం పేరు** నమోదు చేయండి.\nఉదాహరణ: *'జైనథ్', 'బేల', 'భీంపూర్'*",
    },
    ("MENU_OFFICERS_MANDAL", "hi"): {
        "text": "🏫 **मंडल स्तर के इन-चार्ज**\n\nमंडल शिक्षा अधिकारी (MEO) का विवरण खोजने के लिए कृपया **मंडल का नाम** दर्ज करें।\nउदाहरण: *'जैनद', 'बेला', 'भीमपुर'*",
    },

    # --- TOURNAMENT SCHEDULE (STATIC) ---
    ("TXT_TOURNAMENT_SCHEDULE", "en"): {
        "text": "🗓️ **Tournament Schedule**\n\n🔸 **Gram Panchayat / Cluster:** 17 Jan - 22 Jan 2026\n🔸 **Mandal Level:** 28 Jan - 31 Jan 2026\n🔸 **Assembly Constituency:** 03 Feb - 07 Feb 2026\n🔸 **District Level:** 10 Feb - 14 Feb 2026\n🔸 **State Level:** 19 Feb - 26 Feb 2026\n\n🔙 *Type 'Back' to return to Main Menu*",
    },
    ("TXT_TOURNAMENT_SCHEDULE", "te"): {
        "text": "🗓️ **టోర్నమెంట్ షెడ్యూల్**\n\n🔸 **గ్రామ పంచాయతీ / క్లస్టర్:** 17 జనవరి - 22 జనవరి 2026\n🔸 **మండల స్థాయి:** 28 జనవరి - 31 జనవరి 2026\n🔸 **అసెంబ్లీ నియోజకవర్గం:** 03 ఫిబ్రవరి - 07 ఫిబ్రవరి 2026\n🔸 **జిల్లా స్థాయి:** 10 ఫిబ్రవరి - 14 ఫిబ్రవరి 2026\n🔸 **రాష్ట్ర స్థాయి:** 19 ఫిబ్రవరి - 26 ఫిబ్రవరి 2026\n\n🔙 *మెనూకి 'Back' అని టైప్ చేయండి*",
    },
    ("TXT_TOURNAMENT_SCHEDULE", "hi"): {
        "text": "🗓️ **टूर्नामेंट अनुसूची**\n\n🔸 **ग्राम पंचायत / क्लस्टर:** 17 जनवरी - 22 जनवरी 2026\n🔸 **मंडल स्तर:** 28 जनवरी - 31 जनवरी 2026\n🔸 **विधानसभा निर्वाचन क्षेत्र:** 03 फरवरी - 07 फरवरी 2026\n🔸 **जिला स्तर:** 10 फरवरी - 14 फरवरी 2026\n🔸 **राज्य स्तर:** 19 फरवरी - 26 फरवरी 2026\n\n🔙 *मुख्य मेनू के लिए 'Back' टाइप करें*",
    },

    # --- DYNAMIC PROMPTS ---
    ("TXT_SCHEDULE_GAME_SEARCH_PROMPT", "en"): {"text": "🏅 **Games Schedule**\n\nPlease enter the Name of the Game you are looking for.\nExample: *Kabaddi, Athletics, Cricket*"},
    ("TXT_SCHEDULE_GAME_SEARCH_PROMPT", "te"): {"text": "🏅 **గేమ్స్ షెడ్యూల్**\n\nదయచేసి మీరు వెతుకుతున్న గేమ్ పేరును నమోదు చేయండి.\nఉదాహరణ: *కబడ్డీ, అథ్లెటిక్స్, క్రికెట్*"},
    ("TXT_SCHEDULE_GAME_SEARCH_PROMPT", "hi"): {"text": "🏅 **खेल अनुसूची**\n\nकृपया उस खेल का नाम दर्ज करें जिसे आप ढूंढ रहे हैं।\nउदाहरण: *कबड्डी, एथलेटिक्स, क्रिकेट*"},

    ("TXT_PLAYER_STATUS_PHONE_PROMPT", "en"): {"text": "📱 **Search by Phone No**\n\nPlease enter your registered **Mobile Number** (10 digits)."},
    ("TXT_PLAYER_STATUS_PHONE_PROMPT", "te"): {"text": "📱 **ఫోన్ నంబర్ ద్వారా వెతకండి**\n\nదయచేసి మీ నమోదిత **మొబైల్ నంబర్** (10 అంకెలు) నమోదు చేయండి."},
    ("TXT_PLAYER_STATUS_PHONE_PROMPT", "hi"): {"text": "📱 **फोन नंबर से खोजें**\n\nकृपया अपना पंजीकृत **मोबाइल नंबर** (10 अंक) दर्ज करें।"},

    ("TXT_PLAYER_STATUS_ACK_PROMPT", "en"): {"text": "🔢 **Search by Acknowledgment No**\n\nPlease enter your **Acknowledgment Number** (e.g., SATGCMC-...)."},
    ("TXT_PLAYER_STATUS_ACK_PROMPT", "te"): {"text": "🔢 **అక్నాలెడ్జ్‌మెంట్ నంబర్ ద్వారా వెతకండి**\n\nదయచేసి మీ **అక్నాలెడ్జ్‌మెంట్ నంబర్** నమోదు చేయండి (ఉదా., SATGCMC-...)."},
    ("TXT_PLAYER_STATUS_ACK_PROMPT", "hi"): {"text": "🔢 **पावती संख्या से खोजें**\n\nकृपया अपनी **पावती संख्या** (जैसे, SATGCMC-...) दर्ज करें।"},

    ("TXT_VENUE_LIST_HEADER", "en"): {"text": "### 🏟️ Tournament Venues\n\nThe following venues are hosting matches:\n\n", "buttons": []},
    ("TXT_VENUE_LIST_HEADER", "te"): {"text": "### 🏟️ టోర్నమెంట్ వేదికలు\n\nఈ క్రింది వేదికలలో మ్యాచ్‌లు జరుగుతున్నాయి:\n\n", "buttons": []},
    ("TXT_VENUE_LIST_HEADER", "hi"): {"text": "### 🏟️ टूर्नामेंट के स्थान\n\nनिम्नलिखित स्थानों पर मैच आयोजित किए जा रहे हैं:\n\n", "buttons": []},

    # --- GENERIC BACK ---
    ("BACK_TO_MAIN", "en"): {"text": "🔙 *Type 'Back' for Main Menu*", "buttons": [{"name": "Main Menu", "value": "Menu"}]},
    ("BACK_TO_MAIN", "te"): {"text": "🔙 *ప్రధాన మెనూకి 'Back' అని టైప్ చేయండి*", "buttons": [{"name": "ప్రధాన మెనూ", "value": "Menu"}]},
    ("BACK_TO_MAIN", "hi"): {"text": "🔙 *मुख्य मेनू के लिए 'Back' टाइप करें*", "buttons": [{"name": "मुख्य मेनू", "value": "Menu"}]},

    # --- DYNAMIC MESSAGES & ERRORS ---
    # --- HELPDESK ANSWERS ---
    ("TXT_HELPLINE_ANSWER", "en"): {"text": "📞 **Helpline Numbers:** **+917286851734**", "buttons": []},
    ("TXT_HELPLINE_ANSWER", "te"): {"text": "📞 **హెల్ప్‌లైన్ నంబర్లు:** **+917286851734**", "buttons": []},
    ("TXT_HELPLINE_ANSWER", "hi"): {"text": "📞 **हेल्पलाइन नंबर:** **+917286851734**", "buttons": []},

    ("TXT_EMAIL_ANSWER", "en"): {"text": "📧 **Email Support:**\n\nPlease reach us at: **satgcmcup2026@gmail.com**", "buttons": []},
    ("TXT_EMAIL_ANSWER", "te"): {"text": "📧 **ఇమెయిల్ మద్దతు:**\n\nదయచేసి మమ్మల్ని సంప్రదించండి: **satgcmcup2026@gmail.com**", "buttons": []},
    ("TXT_EMAIL_ANSWER", "hi"): {"text": "📧 **ईमेल सहायता:**\n\nकृपया हमसे संपर्क करें: **satgcmcup2026@gmail.com**", "buttons": []},

    ("MSG_SESSION_ENDED", "en"): {"text": "👋 Chat Session Ended. Type 'Hi' to start again."},
    ("MSG_SESSION_ENDED", "te"): {"text": "👋 చాట్ సెషన్ ముగిసింది. మళ్లీ ప్రారంభించడానికి 'Hi' అని టైప్ చేయండి."},
    ("MSG_SESSION_ENDED", "hi"): {"text": "👋 चैट सत्र समाप्त हुआ। फिर से शुरू करने के लिए 'Hi' टाइप करें।"},

    ("ERR_INVALID_PHONE", "en"): {"text": "❌ Invalid Phone Number. Please enter a 10-digit mobile number starting with 6-9.\n\nType 'Back' to cancel."},
    ("ERR_INVALID_PHONE", "te"): {"text": "❌ చెల్లని ఫోన్ నంబర్. దయచేసి 6-9తో ప్రారంభమయ్యే 10 అంకెల మొబైల్ నంబర్‌ను నమోదు చేయండి.\n\nరద్దు చేయడానికి 'Back' అని టైప్ చేయండి."},
    ("ERR_INVALID_PHONE", "hi"): {"text": "❌ अमान्य फोन नंबर। कृपया 6-9 से शुरू होने वाला 10 अंकों का मोबाइल नंबर दर्ज करें।\n\nरद्द करने के लिए 'Back' टाइप करें।"},

    ("ERR_NO_REGISTRATION", "en"): {"text": "ℹ️ No registrations found for **{phone}**. Please check the number or register at the official site."},
    ("ERR_NO_REGISTRATION", "te"): {"text": "ℹ️ **{phone}** కోసం ఎటువంటి రిజిస్ట్రేషన్లు కనుగొనబడలేదు. దయచేసి నంబర్‌ను తనిఖీ చేయండి లేదా అధికారిక సైట్‌లో నమోదు చేసుకోండి."},
    ("ERR_NO_REGISTRATION", "hi"): {"text": "ℹ️ **{phone}** के लिए कोई पंजीकरण नहीं मिला। कृपया नंबर की जांच करें या आधिकारिक साइट पर पंजीकरण करें।"},

    ("MSG_COMING_SOON", "en"): {"text": "🚧 **Coming Soon!**\n\nThis feature is currently under development. Please check back later!"},
    ("MSG_COMING_SOON", "te"): {"text": "🚧 **త్వరలో వస్తుంది!**\n\nఈ ఫీచర్ ప్రస్తుతం అభివృద్ధిలో ఉంది. దయచేసి కాసేపటి తర్వాత తనిఖీ చేయండి!"},
    ("MSG_COMING_SOON", "hi"): {"text": "🚧 **जल्द ही आ रहा है!**\n\nयह सुविधा अभी विकास के अधीन है। कृपया बाद में चेक करें!"},

    ("MSG_LOC_NOT_FOUND", "en"): {"text": "🚫 **{name}** could not be found in our database.\n\nType another name or 'Back'."},
    ("MSG_LOC_NOT_FOUND", "te"): {"text": "🚫 మా డేటాబేస్‌లో **{name}** కనుగొనబడలేదు.\n\nమరొక పేరు లేదా 'Back' అని టైప్ చేయండి."},
    ("MSG_LOC_NOT_FOUND", "hi"): {"text": "🚫 **{name}** हमारे डेटाबेस में नहीं मिला।\n\nकोई अन्य नाम या 'Back' टाइप करें।"},

    ("MSG_NO_SCHEDULE", "en"): {"text": "ℹ️ No specific schedule found for **{name}**. It might not be scheduled yet or check spelling.\n\nType another sport or 'Back'."},
    ("MSG_NO_SCHEDULE", "te"): {"text": "ℹ️ **{name}** కోసం నిర్దిష్ట షెడ్యూల్ కనుగొనబడలేదు. ఇది ఇంకా షెడ్యూల్ చేయబడకపోవచ్చు లేదా స్పెల్లింగ్‌ను తనిఖీ చేయండి.\n\nమరొక క్రీడ లేదా 'Back' అని టైప్ చేయండి."},
    ("MSG_NO_SCHEDULE", "hi"): {"text": "ℹ️ **{name}** के लिए कोई विशिष्ट अनुसूची नहीं मिली। यह अभी तक निर्धारित नहीं हो सकता है या वर्तनी की जांच करें।\n\nकोई अन्य खेल या 'Back' टाइप करें।"},

    ("MSG_NO_RULES", "en"): {"text": "ℹ️ Could not find rules for **{name}**. Please check the spelling or try another sport."},
    ("MSG_NO_RULES", "te"): {"text": "ℹ️ **{name}** కోసం నియమాలు కనుగొనబడలేదు. దయచేసి స్పెల్లింగ్‌ను తనిఖీ చేయండి లేదా మరొక క్రీడను ప్రయత్నించండి."},
    ("MSG_NO_RULES", "hi"): {"text": "ℹ️ **{name}** के लिए नियम नहीं मिले। कृपया वर्तनी की जांच करें या किसी अन्य खेल का प्रयास करें।"},

    ("MSG_NO_DIST_OFFICER", "en"): {"text": "ℹ️ No District Sports Officer found for **{district}**. Please check the spelling or try another district.\n\nType another district or 'Back'."},
    ("MSG_NO_DIST_OFFICER", "te"): {"text": "ℹ️ **{district}** కోసం జిల్లా క్రీడా అధికారి కనుగొనబడలేదు. దయచేసి స్పెల్లింగ్‌ను తనిఖీ చేయండి లేదా మరొక జిల్లాను ప్రయత్నించండి.\n\nమరొక జిల్లా లేదా 'Back' అని టైప్ చేయండి."},
    ("MSG_NO_DIST_OFFICER", "hi"): {"text": "ℹ️ **{district}** के लिए कोई जिला खेल अधिकारी नहीं मिला। कृपया वर्तनी की जांच करें या किसी अन्य जिले का प्रयास करें।\n\nकोई अन्य जिला या 'Back' टाइप करें।"},

    ("ERR_GENERIC", "en"): {"text": "❌ An error occurred. Please try again later."},
    ("ERR_GENERIC", "te"): {"text": "❌ ఒక లోపం సంభవించింది. దయచేసి కాసేపటి తర్వాత మళ్ళీ ప్రయత్నించండి."},
    ("ERR_GENERIC", "hi"): {"text": "❌ एक त्रुटि हुई। कृपया बाद में पुन: प्रयास करें।"},
    
    ("MSG_PLAYER_FOUND_HEADER", "en"): {"text": "👤 **Player Details Found**\n\n"},
    ("MSG_PLAYER_FOUND_HEADER", "te"): {"text": "👤 **ప్లేయర్ వివరాలు కనుగొనబడ్డాయి**\n\n"},
    ("MSG_PLAYER_FOUND_HEADER", "hi"): {"text": "👤 **खिलाड़ी विवरण मिला**\n\n"},

    ("MSG_NO_SPORTS_LEVEL", "en"): {"text": "ℹ️ No sports found specifically for **{level}** in the database."},
    ("MSG_NO_SPORTS_LEVEL", "te"): {"text": "ℹ️ డేటాబేస్‌లో **{level}** కోసం నిర్దిష్ట క్రీడలు కనుగొనబడలేదు."},
    ("MSG_NO_SPORTS_LEVEL", "hi"): {"text": "ℹ️ डेटाबेस में **{level}** के लिए कोई खेल नहीं मिला।"},

    ("MSG_NO_MATCH_ID", "en"): {"text": "❌ No match found with ID **{id}**."},
    ("MSG_NO_MATCH_ID", "te"): {"text": "❌ ID **{id}** తో మ్యాచ్ కనుగొనబడలేదు."},
    ("MSG_NO_MATCH_ID", "hi"): {"text": "❌ ID **{id}** के साथ कोई मैच नहीं मिला।"},

    ("MSG_ALREADY_MAIN_MENU", "en"): {"text": "You are already at the Main Menu."},
    ("MSG_ALREADY_MAIN_MENU", "te"): {"text": "మీరు ఇప్పటికే ప్రధాన మెనూలో ఉన్నారు."},
    ("MSG_ALREADY_MAIN_MENU", "hi"): {"text": "आप पहले से ही मुख्य मेनू में हैं।"},

    # --- REGISTRATION DETAILS LABELS ---
    ("TXT_LABEL_NAME", "en"): {"text": "**Name:**"},
    ("TXT_LABEL_NAME", "te"): {"text": "**పేరు:**"},
    ("TXT_LABEL_NAME", "hi"): {"text": "**नाम:**"},

    ("TXT_LABEL_REG_ID", "en"): {"text": "**Reg ID:**"},
    ("TXT_LABEL_REG_ID", "te"): {"text": "**రిజిస్ట్రేషన్ ID:**"},
    ("TXT_LABEL_REG_ID", "hi"): {"text": "**पंजीकरण ID:**"},

    ("TXT_LABEL_LOCATION", "en"): {"text": "📍 **Location:**"},
    ("TXT_LABEL_LOCATION", "te"): {"text": "📍 **ప్రాంతం:**"},
    ("TXT_LABEL_LOCATION", "hi"): {"text": "📍 **स्थान:**"},

    ("TXT_LABEL_STATUS", "en"): {"text": "🏅 **Status:**"},
    ("TXT_LABEL_STATUS", "te"): {"text": "🏅 **స్థితి:**"},
    ("TXT_LABEL_STATUS", "hi"): {"text": "🏅 **स्थिति:**"},

    ("TXT_LABEL_VENUE_DETAILS", "en"): {"text": "🏟️ **Venue Details:**"},
    ("TXT_LABEL_VENUE_DETAILS", "te"): {"text": "🏟️ **వేదిక వివరాలు:**"},
    ("TXT_LABEL_VENUE_DETAILS", "hi"): {"text": "🏟️ **स्थान विवरण:**"},

    ("TXT_LABEL_SPORT", "en"): {"text": "Sport:"},
    ("TXT_LABEL_SPORT", "te"): {"text": "క్రీడ:"},
    ("TXT_LABEL_SPORT", "hi"): {"text": "खेल:"},

    ("TXT_LABEL_VENUE", "en"): {"text": "Venue:"},
    ("TXT_LABEL_VENUE", "te"): {"text": "వేదిక:"},
    ("TXT_LABEL_VENUE", "hi"): {"text": "स्थान:"},

    ("TXT_LABEL_DATE", "en"): {"text": "Date:"},
    ("TXT_LABEL_DATE", "te"): {"text": "తేదీ:"},
    ("TXT_LABEL_DATE", "hi"): {"text": "तारीख:"},

    ("TXT_LABEL_COACH", "en"): {"text": "👤 **Coach/Incharge:**"},
    ("TXT_LABEL_COACH", "te"): {"text": "👤 **కోచ్/ఇన్-ఛార్జ్:**"},
    ("TXT_LABEL_COACH", "hi"): {"text": "👤 **कोच/इन-चार्ज:**"},

    ("TXT_LABEL_CONTACT", "en"): {"text": "Contact:"},
    ("TXT_LABEL_CONTACT", "te"): {"text": "సంప్రదించండి:"},
    ("TXT_LABEL_CONTACT", "hi"): {"text": "संपर्क:"},

    ("TXT_VENUE_PENDING", "en"): {"text": "Venue details pending/TBD"},
    ("TXT_VENUE_PENDING", "te"): {"text": "వేదిక వివరాలు ఇంకా నిర్ణయించబడలేదు"},
    ("TXT_VENUE_PENDING", "hi"): {"text": "स्थान विवरण लंबित/TBD"},

    ("TXT_CHECK_SCHEDULE", "en"): {"text": "Check Schedule"},
    ("TXT_CHECK_SCHEDULE", "te"): {"text": "షెడ్యూల్ తనిఖీ చేయండి"},
    ("TXT_CHECK_SCHEDULE", "hi"): {"text": "अनुसूची जांचें"},

    ("TXT_STATUS_ASSIGNED", "en"): {"text": "To be assigned by District Sports Officer."},
    ("TXT_STATUS_ASSIGNED", "te"): {"text": "జిల్లా క్రీడా అధికారి ద్వారా కేటాయించబడుతుంది."},
    ("TXT_STATUS_ASSIGNED", "hi"): {"text": "जिला खेल अधिकारी द्वारा आवंटित किया जाएगा।"},

    ("TXT_CONTACT_HELPDESK", "en"): {"text": "Contact District Helpdesk."},
    ("TXT_CONTACT_HELPDESK", "te"): {"text": "జిల్లా హెల్ప్‌డెస్క్‌ని సంప్రదించండి."},
    ("TXT_CONTACT_HELPDESK", "hi"): {"text": "जिला हेल्पडेस्क से संपर्क करें।"},

    ("TXT_SELECTED_STATE", "en"): {"text": "Selected for State Level 🏆"},
    ("TXT_SELECTED_STATE", "te"): {"text": "రాష్ట్ర స్థాయికి ఎంపికయ్యారు 🏆"},
    ("TXT_SELECTED_STATE", "hi"): {"text": "राज्य स्तर के लिए चयनित 🏆"},

    ("TXT_SELECTED_DISTRICT", "en"): {"text": "Selected for District Level 🥇"},
    ("TXT_SELECTED_DISTRICT", "te"): {"text": "జిల్లా స్థాయికి ఎంపికయ్యారు 🥇"},
    ("TXT_SELECTED_DISTRICT", "hi"): {"text": "जिला स्तर के लिए चयनित 🥇"},

    ("TXT_SELECTED_MANDAL", "en"): {"text": "Selected for Mandal Level 🥈"},
    ("TXT_SELECTED_MANDAL", "te"): {"text": "మండల స్థాయికి ఎంపికయ్యారు 🥈"},
    ("TXT_SELECTED_MANDAL", "hi"): {"text": "मंडल स्तर के लिए चयनित 🥈"},

    ("TXT_NOT_ASSIGNED", "en"): {"text": "Not assigned yet."},
    ("TXT_NOT_ASSIGNED", "te"): {"text": "ఇంకా కేటాయించబడలేదు."},
    ("TXT_NOT_ASSIGNED", "hi"): {"text": "अभी आवंटित नहीं किया गया।"},

    ("TXT_RETRIEVED_AI", "en"): {"text": "(Retrieved via AI)"},
    ("TXT_RETRIEVED_AI", "te"): {"text": "(AI ద్వారా పొందబడింది)"},
    ("TXT_RETRIEVED_AI", "hi"): {"text": "(AI के माध्यम से प्राप्त)"},

    # --- LEVELS & DYNAMIC HEADERS ---
    ("TXT_LEVEL_CLUSTER", "en"): {"text": "Cluster / Gram Panchayat Level"},
    ("TXT_LEVEL_CLUSTER", "te"): {"text": "క్లస్టర్ / గ్రామ పంచాయతీ స్థాయి"},
    ("TXT_LEVEL_CLUSTER", "hi"): {"text": "ग्राम पंचायत / क्लस्टर स्तर"},

    ("TXT_LEVEL_MANDAL", "en"): {"text": "Mandal Level"},
    ("TXT_LEVEL_MANDAL", "te"): {"text": "మండల స్థాయి"},
    ("TXT_LEVEL_MANDAL", "hi"): {"text": "मंडल स्तर"},

    ("TXT_LEVEL_ASSEMBLY", "en"): {"text": "Assembly Constituency Level"},
    ("TXT_LEVEL_ASSEMBLY", "te"): {"text": "అసెంబ్లీ నియోజకవర్గ స్థాయి"},
    ("TXT_LEVEL_ASSEMBLY", "hi"): {"text": "विधानसभा क्षेत्र स्तर"},

    ("TXT_LEVEL_DISTRICT", "en"): {"text": "District Level"},
    ("TXT_LEVEL_DISTRICT", "te"): {"text": "జిల్లా స్థాయి"},
    ("TXT_LEVEL_DISTRICT", "hi"): {"text": "जिला स्तर"},

    ("TXT_LEVEL_STATE", "en"): {"text": "State Level"},
    ("TXT_LEVEL_STATE", "te"): {"text": "రాష్ట్ర స్థాయి"},
    ("TXT_LEVEL_STATE", "hi"): {"text": "राज्य स्तर"},

    ("TXT_SPORTS_AT_LEVEL", "en"): {"text": "🏅 Sports at **{level}**"},
    ("TXT_SPORTS_AT_LEVEL", "te"): {"text": "🏅 **{level}** లో క్రీడలు"},
    ("TXT_SPORTS_AT_LEVEL", "hi"): {"text": "🏅 **{level}** पर खेल"},

    ("TXT_SELECT_SPORT_BELOW", "en"): {"text": "Select a sport below:"},
    ("TXT_SELECT_SPORT_BELOW", "te"): {"text": "దిగువన ఉన్న క్రీడను ఎంచుకోండి:"},
    ("TXT_SELECT_SPORT_BELOW", "hi"): {"text": "नीचे एक खेल चुनें:"},

    # --- GAME OPTIONS BUTTONS ---
    ("TXT_BTN_AGE_CRITERIA", "en"): {"text": "Age Criteria"},
    ("TXT_BTN_AGE_CRITERIA", "te"): {"text": "వయో పరిమితి"},
    ("TXT_BTN_AGE_CRITERIA", "hi"): {"text": "आयु मानदंड"},

    ("TXT_BTN_GAME_EVENTS", "en"): {"text": "Events of the Game"},
    ("TXT_BTN_GAME_EVENTS", "te"): {"text": "క్రీడా అంశాలు"},
    ("TXT_BTN_GAME_EVENTS", "hi"): {"text": "खेल की स्पर्धाएं"},

    ("TXT_BTN_RULES", "en"): {"text": "Rules of Game"},
    ("TXT_BTN_RULES", "te"): {"text": "క్రీడా నియమాలు"},
    ("TXT_BTN_RULES", "hi"): {"text": "खेल के नियम"},

    ("TXT_GAME_OPTIONS_HEADER", "en"): {"text": "🏅 **{sport}** - Options\n\nSelect an option below:"},
    ("TXT_GAME_OPTIONS_HEADER", "te"): {"text": "🏅 **{sport}** - ఎంపికలు\n\nదయచేసి ఎంపిక చేసుకోండి:"},
    ("TXT_GAME_OPTIONS_HEADER", "hi"): {"text": "🏅 **{sport}** - विकल्प\n\nकृपया एक विकल्प चुनें:"},

    ("TXT_RULES_UPDATE_PENDING", "en"): {"text": "📜 **Rules of Game**\n\nThe rulebook is currently being updated. Please check back later!"},    # --- VENUE SEARCH PROMPTS ---
    ("TXT_VENUE_SEARCH_CLUSTER", "en"): {"text": "Please type your Village(Based on the Level you select)"},
    ("TXT_VENUE_SEARCH_CLUSTER", "te"): {"text": "దయచేసి మీ గ్రామం పేరు టైప్ చేయండి (మీరు ఎంచుకున్న స్థాయి ఆధారంగా)"},
    ("TXT_VENUE_SEARCH_CLUSTER", "hi"): {"text": "कृपया अपना गाँव टाइप करें (आपके द्वारा चुने गए स्तर के आधार पर)"},

    ("TXT_VENUE_SEARCH_MANDAL", "en"): {"text": "Please type your Mandal Name"},
    ("TXT_VENUE_SEARCH_MANDAL", "te"): {"text": "దయచేసి మీ మండలం పేరు టైప్ చేయండి"},
    ("TXT_VENUE_SEARCH_MANDAL", "hi"): {"text": "कृपया अपने मंडल का नाम टाइप करें"},
    
    ("TXT_VENUE_SEARCH_ASSEMBLY", "en"): {"text": "Please type your Assembly Constituency Name"},
    ("TXT_VENUE_SEARCH_ASSEMBLY", "te"): {"text": "దయచేసి మీ అసెంబ్లీ నియోజకవర్గం పేరు టైప్ చేయండి"},
    ("TXT_VENUE_SEARCH_ASSEMBLY", "hi"): {"text": "कृपया अपने विधानसभा क्षेत्र का नाम टाइप करें"},

    ("TXT_VENUE_SEARCH_DISTRICT", "en"): {"text": "Please type your District Name"},
    ("TXT_VENUE_SEARCH_DISTRICT", "te"): {"text": "దయచేసి మీ జిల్లా పేరు టైప్ చేయండి"},
    ("TXT_VENUE_SEARCH_DISTRICT", "hi"): {"text": "कृपया अपने जिले का नाम टाइप करें"},

    ("TXT_VENUE_STATE_INFO", "en"): {"text": "🏆 **State Level Venues**\n\nState level venue details will be announced soon.\nStay tuned!"},
    ("TXT_VENUE_STATE_INFO", "te"): {"text": "🏆 **రాష్ట్ర స్థాయి వేదికలు**\n\nరాష్ట్ర స్థాయి వేదిక వివరాలు త్వరలో ప్రకటించబడతాయి.\nవేచి ఉండండి!"},
    ("TXT_VENUE_STATE_INFO", "hi"): {"text": "🏆 **राज्य स्तर के स्थान**\n\nराज्य स्तरीय स्थान का विवरण जल्द ही घोषित किया जाएगा।\nबने रहें!"},

    ("TXT_RULES_UPDATE_PENDING", "te"): {"text": "📜 **క్రీడా నియమాలు**\n\nనియమావళి ప్రస్తుతం అప్‌డేట్ చేయబడుతోంది. దయచేసి కాసేపటి తర్వాత తనిఖీ చేయండి!"},
    ("TXT_RULES_UPDATE_PENDING", "hi"): {"text": "📜 **खेल के नियम**\n\nनियम पुस्तिका अभी अपडेट की जा रही है। कृपया बाद में चेक करें!"},

    ("TXT_RT_PICK_STADIUM", "en"): {"text": "🏟️ **Step 1: Select Stadium**\n\nPlease select an option:", "buttons": []},
    ("TXT_RT_PICK_STADIUM", "te"): {"text": "🏟️ **దశ 1: స్టేడియం ఎంచుకోండి**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి:", "buttons": []},
    ("TXT_RT_PICK_STADIUM", "hi"): {"text": "🏟️ **चरण 1: स्टेडियम चुनें**\n\nकृपया एक विकल्प चुनें:", "buttons": []},

    ("TXT_RT_PICK_DISCIPLINE", "en"): {"text": "🏅 **Step 2: Select Discipline**\n\nPlease select an option:", "buttons": []},
    ("TXT_RT_PICK_DISCIPLINE", "te"): {"text": "🏅 **దశ 2: క్రీడ ఎంచుకోండి**\n\nదయచేసి ఒక ఎంపికను ఎంచుకోండి:", "buttons": []},
    ("TXT_RT_PICK_DISCIPLINE", "hi"): {"text": "🏅 **चरण 2: खेल चुनें**\n\nकृपया एक विकल्प चुनें:", "buttons": []},

    ("TXT_RT_AGE_HEADER", "en"): {"text": "📊 **Age Criteria:**", "buttons": []},
    ("TXT_RT_AGE_HEADER", "te"): {"text": "📊 **వయస్సు ప్రమాణాలు:**", "buttons": []},
    ("TXT_RT_AGE_HEADER", "hi"): {"text": "📊 **आयु मानदंड:**", "buttons": []},

    ("TXT_RT_FEE_HEADER", "en"): {"text": "💰 **Fee Details:**", "buttons": []},
    ("TXT_RT_FEE_HEADER", "te"): {"text": "💰 **ఫీజు వివరాలు:**", "buttons": []},
    ("TXT_RT_FEE_HEADER", "hi"): {"text": "💰 **शुल्क विवरण:**", "buttons": []},

    ("TXT_RT_INCHARGE_HEADER", "en"): {"text": "👤 **Incharge Details:**", "buttons": []},
    ("TXT_RT_INCHARGE_HEADER", "te"): {"text": "👤 **ఇన్‌ఛార్జి వివరాలు:**", "buttons": []},
    ("TXT_RT_INCHARGE_HEADER", "hi"): {"text": "👤 **प्रभारी विवरण:**", "buttons": []},

    ("TXT_RT_FEE_MULTI_INTRO", "en"): {
        "text": (
            "Fees and age limits **vary by stadium**. Below is a breakdown for each venue.\n\n"
            "**Incharge details** also depend on stadium and sport — e.g. *Who is the incharge for Handball at L.B Stadium?* "
            "Or use the menu: **Venues & Officials** → select stadium → select sport."
        ),
        "buttons": [],
    },
    ("TXT_RT_FEE_MULTI_INTRO", "te"): {
        "text": (
            "ఫీజులు మరియు వయస్సు పరిమితులు **స్టేడియంపై ఆధారపడి ఉంటాయి**. ప్రతి వేదిక వివరాలు క్రింద ఉన్నాయి.\n\n"
            "**ఇన్‌ఛార్జి వివరాలు** కూడా స్టేడియం మరియు క్రీడపై ఆధారపడతాయి — ఉదా. *L.B స్టేడియంలో హ్యాండ్‌బాల్‌కు ఇన్‌ఛార్జి ఎవరు?* "
            "లేదా మెనూ: **వేదికలు & అధికారులు** → స్టేడియం → క్రీడ."
        ),
        "buttons": [],
    },
    ("TXT_RT_FEE_MULTI_INTRO", "hi"): {
        "text": (
            "शुल्क और आयु सीमाएँ **स्टेडियम के अनुसार अलग-अलग** होती हैं। नीचे प्रत्येक स्थान का विवरण है।\n\n"
            "**प्रभारी विवरण** भी स्टेडियम और खेल पर निर्भर करते हैं — जैसे *L.B स्टेडियम में हैंडबॉल के प्रभारी कौन हैं?* "
            "या मेनू: **स्थान व अधिकारी** → स्टेडियम → खेल चुनें।"
        ),
        "buttons": [],
    },
    ("TXT_RT_AGE_MULTI_INTRO", "en"): {
        "text": "Age criteria **vary by stadium** for this sport:",
        "buttons": [],
    },
    ("TXT_RT_AGE_MULTI_INTRO", "te"): {
        "text": "ఈ క్రీడకు వయస్సు ప్రమాణాలు **స్టేడియంపై ఆధారపడి** మారుతాయి:",
        "buttons": [],
    },
    ("TXT_RT_AGE_MULTI_INTRO", "hi"): {
        "text": "इस खेल के लिए आयु मानदंड **स्टेडियम के अनुसार** भिन्न होते हैं:",
        "buttons": [],
    },
    ("TXT_RT_LBL_AGE_RANGE", "en"): {"text": "Age eligibility (years):", "buttons": []},
    ("TXT_RT_LBL_AGE_RANGE", "te"): {"text": "వయస్సు అర్హత (సంవత్సరాలు):", "buttons": []},
    ("TXT_RT_LBL_AGE_RANGE", "hi"): {"text": "आयु पात्रता (वर्ष):", "buttons": []},
    ("TXT_RT_LBL_NEW_PARTICIPANT", "en"): {"text": "New participant (admin + monthly):", "buttons": []},
    ("TXT_RT_LBL_NEW_PARTICIPANT", "te"): {"text": "కొత్త పాల్గొనేవారు (అడ్మిన్ + నెలవారీ):", "buttons": []},
    ("TXT_RT_LBL_NEW_PARTICIPANT", "hi"): {"text": "नए प्रतिभागी (प्रशासन + मासिक):", "buttons": []},
    ("TXT_RT_LBL_EXISTING_MONTHLY", "en"): {"text": "Existing participant (monthly only):", "buttons": []},
    ("TXT_RT_LBL_EXISTING_MONTHLY", "te"): {"text": "ఇప్పటికే ఉన్న పాల్గొనేవారు (నెలవారీ మాత్రమే):", "buttons": []},
    ("TXT_RT_LBL_EXISTING_MONTHLY", "hi"): {"text": "मौजूदा प्रतिभागी (केवल मासिक):", "buttons": []},
    ("TXT_RT_LBL_BELOW_14", "en"): {"text": "below 14 yrs", "buttons": []},
    ("TXT_RT_LBL_BELOW_14", "te"): {"text": "14 సం. కంటే తక్కువ", "buttons": []},
    ("TXT_RT_LBL_BELOW_14", "hi"): {"text": "14 वर्ष से कम", "buttons": []},
    ("TXT_RT_LBL_14_PLUS", "en"): {"text": "14+ yrs", "buttons": []},
    ("TXT_RT_LBL_14_PLUS", "te"): {"text": "14+ సం.", "buttons": []},
    ("TXT_RT_LBL_14_PLUS", "hi"): {"text": "14+ वर्ष", "buttons": []},
    ("TXT_RT_LBL_MIN", "en"): {"text": "Min.", "buttons": []},
    ("TXT_RT_LBL_MIN", "te"): {"text": "కనిష్టం", "buttons": []},
    ("TXT_RT_LBL_MIN", "hi"): {"text": "न्यूनतम", "buttons": []},
    ("TXT_RT_LBL_MAX", "en"): {"text": "Max.", "buttons": []},
    ("TXT_RT_LBL_MAX", "te"): {"text": "గరిష్టం", "buttons": []},
    ("TXT_RT_LBL_MAX", "hi"): {"text": "अधिकतम", "buttons": []},
    ("TXT_RT_MULTI_STADIUM_HINT", "en"): {
        "text": "---\n**Need incharge or venue-specific help?** Use **Venues & Officials** on the main menu, then choose your stadium and sport. To limit answers to one stadium, include its name in your question.",
        "buttons": [],
    },
    ("TXT_RT_MULTI_STADIUM_HINT", "te"): {
        "text": "---\n**ఇన్‌ఛార్జి లేదా వేదిక-నిర్దిష్ట సహాయం కావాలా?** ప్రధాన మెనూలో **వేదికలు & అధికారులు** ఎంచుకుని, స్టేడియం మరియు క్రీడను ఎంచుకోండి. ఒకే స్టేడియానికి పరిమితం చేయడానికి మీ ప్రశ్నలో దాని పేరు పేర్కొనండి.",
        "buttons": [],
    },
    ("TXT_RT_MULTI_STADIUM_HINT", "hi"): {
        "text": "---\n**प्रभारी या स्थान-विशिष्ट सहायता चाहिए?** मुख्य मेनू में **स्थान व अधिकारी** चुनें, फिर अपना स्टेडियम और खेल चुनें। एक ही स्टेडियम तक सीमित करने के लिए अपने प्रश्न में उसका नाम लिखें।",
        "buttons": [],
    },

    ("TXT_RT_PAYMENT_ID", "en"): {
        "text": (
            "💳 **Payment Status & ID Card**\n\n"
            "**Payment Status**\n\n"
            "To check payment status:\n"
            "* [Verify Regular Trainee payment (official portal)](https://satg.telangana.gov.in/regular/verifyrtrpayment)\n"
            "* Enter your registered mobile number\n\n"
            "**Download ID Card**\n\n"
            "To download your ID card:\n"
            "* [Download Regular Trainee ID card (official portal)](https://satg.telangana.gov.in/regular/rtrdownload)\n"
            "* Enter your registered mobile number"
        ),
        "buttons": []
    },
    ("TXT_RT_PAYMENT_ID", "te"): {
        "text": (
            "💳 **చెల్లింపు స్థితి & ID కార్డ్**\n\n"
            "**చెల్లింపు స్థితి**\n\n"
            "చెల్లింపు స్థితిని తనిఖీ చేయడానికి:\n"
            "* [రెగ్యులర్ ట్రైనీ చెల్లింపు ధృవీకరణ (అధికారిక పోర్టల్)](https://satg.telangana.gov.in/regular/verifyrtrpayment)\n"
            "* మీ నమోదు చేసిన మొబైల్ నంబర్ నమోదు చేయండి\n\n"
            "**ID కార్డ్ డౌన్‌లోడ్**\n\n"
            "మీ ID కార్డ్ డౌన్‌లోడ్ చేయడానికి:\n"
            "* [రెగ్యులర్ ట్రైనీ ID కార్డ్ డౌన్‌లోడ్ (అధికారిక పోర్టల్)](https://satg.telangana.gov.in/regular/rtrdownload)\n"
            "* మీ నమోదు చేసిన మొబైల్ నంబర్ నమోదు చేయండి"
        ),
        "buttons": []
    },
    ("TXT_RT_PAYMENT_ID", "hi"): {
        "text": (
            "💳 **भुगतान स्थिति और आईडी कार्ड**\n\n"
            "**भुगतान स्थिति**\n\n"
            "भुगतान स्थिति जाँचने के लिए:\n"
            "* [नियमित प्रशिक्षु भुगतान सत्यापन (आधिकारिक पोर्टल)](https://satg.telangana.gov.in/regular/verifyrtrpayment)\n"
            "* अपना पंजीकृत मोबाइल नंबर दर्ज करें\n\n"
            "**आईडी कार्ड डाउनलोड**\n\n"
            "अपना आईडी कार्ड डाउनलोड करने के लिए:\n"
            "* [नियमित प्रशिक्षु आईडी कार्ड डाउनलोड (आधिकारिक पोर्टल)](https://satg.telangana.gov.in/regular/rtrdownload)\n"
            "* अपना पंजीकृत मोबाइल नंबर दर्ज करें"
        ),
        "buttons": []
    },

    ("TXT_RT_REG_HOWTO", "en"): {
        "text": (
            "📝 **How to Register**\n\n"
            "Register online through the official portal:\n"
            "[Register for Regular Trainee (official portal)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },
    ("TXT_RT_REG_HOWTO", "te"): {
        "text": (
            "📝 **నమోదు ఎలా**\n\n"
            "అధికారిక పోర్టల్ ద్వారా ఆన్‌లైన్‌లో నమోదు చేసుకోండి:\n"
            "[రెగ్యులర్ ట్రైనీ నమోదు (అధికారిక పోర్టల్)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },
    ("TXT_RT_REG_HOWTO", "hi"): {
        "text": (
            "📝 **पंजीकरण कैसे करें**\n\n"
            "आधिकारिक पोर्टल के माध्यम से ऑनलाइन पंजीकरण करें:\n"
            "[नियमित प्रशिक्षु पंजीकरण (आधिकारिक पोर्टल)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },

    ("TXT_RT_REG_ELIG", "en"): {
        "text": (
            "📋 **Eligibility Criteria**\n\n"
            "- Age: 5 to 70 Years\n"
            "- For sport-specific rules → go to **Disciplines**\n\n"
            "To register online:\n"
            "[Register for Regular Trainee (official portal)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },
    ("TXT_RT_REG_ELIG", "te"): {
        "text": (
            "📋 **అర్హత ప్రమాణాలు**\n\n"
            "- వయస్సు: 5 నుండి 70 సంవత్సరాలు\n"
            "- క్రీడా నిర్దిష్ట నియమాలకు → **క్రీడా శాఖలు** మెనూకి వెళ్లండి\n\n"
            "ఆన్‌లైన్ నమోదు:\n"
            "[రెగ్యులర్ ట్రైనీ నమోదు (అధికారిక పోర్టల్)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },
    ("TXT_RT_REG_ELIG", "hi"): {
        "text": (
            "📋 **पात्रता मानदंड**\n\n"
            "- आयु: 5 से 70 वर्ष\n"
            "- खेल-विशिष्ट नियमों के लिए → **अनुशासन** मेनू देखें\n\n"
            "ऑनलाइन पंजीकरण:\n"
            "[नियमित प्रशिक्षु पंजीकरण (आधिकारिक पोर्टल)](https://satg.telangana.gov.in/regular/newrtr)"
        ),
        "buttons": []
    },

    ("TXT_RT_REG_DOCS", "en"): {"text": "**Documents Required**\n\n- Passport Photo", "buttons": []},
    ("TXT_RT_REG_DOCS", "te"): {"text": "**అవసరమైన పత్రాలు**\n\n- పాస్‌పోర్ట్ ఫోటో", "buttons": []},
    ("TXT_RT_REG_DOCS", "hi"): {"text": "**आवश्यक दस्तावेज़**\n\n- पासपोर्ट फोटो", "buttons": []},

    ("TXT_RT_REG_FAQ_BLOCK", "en"): {
        "text": "**FAQs**\n\n- *Is it free?* → No, fee required\n\n- *Can I play multiple sports?* → Yes, contact coach once\n\n- *Where to report?* → Report to coach",
        "buttons": []
    },
    ("TXT_RT_REG_FAQ_BLOCK", "te"): {
        "text": "**FAQs**\n\n- *ఇది ఉచితమా?* → కాదు, ఫీజు అవసరం\n\n- *నేను బహుళ క్రీడలు ఆడగలనా?* → అవును, ఒకసారి కోచ్‌ను సంప్రదించండి\n\n- *ఎక్కడ రిపోర్ట్ చేయాలి?* → కోచ్‌కు రిపోర్ట్ చేయండి",
        "buttons": []
    },
    ("TXT_RT_REG_FAQ_BLOCK", "hi"): {
        "text": "**FAQs**\n\n- *क्या यह मुफ़्त है?* → नहीं, शुल्क लगता है\n\n- *क्या मैं कई खेल खेल सकता हूँ?* → हाँ, एक बार कोच से संपर्क करें\n\n- *कहाँ रिपोर्ट करें?* → कोच को रिपोर्ट करें",
        "buttons": []
    },

    ("ERR_RT_VALID_OPTION", "en"): {"text": "Please select a valid option", "buttons": []},
    ("ERR_RT_VALID_OPTION", "te"): {"text": "దయచేసి సరైన ఎంపికను ఎంచుకోండి", "buttons": []},
    ("ERR_RT_VALID_OPTION", "hi"): {"text": "कृपया एक मान्य विकल्प चुनें", "buttons": []},

    ("ERR_RT_NO_DATA", "en"): {"text": "No data available", "buttons": []},
    ("ERR_RT_NO_DATA", "te"): {"text": "డేటా అందుబాటులో లేదు", "buttons": []},
    ("ERR_RT_NO_DATA", "hi"): {"text": "कोई डेटा उपलब्ध नहीं है", "buttons": []},

    ("TXT_EXTENDED_CHAT", "en"): {
        "text": "Looking for something else? 🔍\n\nCheck all options in Main Menu",
        "buttons": []
    },
    ("TXT_EXTENDED_CHAT", "te"): {
        "text": "వేరే ఏదైనా వెతుకుతున్నారా? 🔍\n\nమెయిన్ మెనూలోని అన్ని ఆప్షన్లను చూడండి",
        "buttons": []
    },
    ("TXT_EXTENDED_CHAT", "hi"): {
        "text": "क्या आप कुछ और खोज रहे हैं? 🔍\n\nमुख्य मेनू में सभी विकल्प देखें",
        "buttons": []
    },
}

def get_translation(menu_key, lang_code, default_text=None):
    """
    Safely retrieve structured translation.
    Returns: {"text": str, "buttons": list}
    """
    # Medal Tally pages are rebuilt when the CSVs in data/medals change (no restart needed)
    if str(menu_key).startswith("MENU_KI_MT"):
        try:
            from bots.ki_medals import refresh as _mt_refresh
            _mt_refresh(MENU_TRANSLATIONS)
        except Exception as e:
            print(f"Medal tally refresh failed: {e}")
    # 1. Try exact match
    if (menu_key, lang_code) in MENU_TRANSLATIONS:
        return MENU_TRANSLATIONS[(menu_key, lang_code)]
    
    # 2. Fallback to English
    if (menu_key, "en") in MENU_TRANSLATIONS:
        if lang_code != "en" and "buttons" in MENU_TRANSLATIONS[(menu_key, "en")]:
             # Optional: Translate buttons dynamically? (Too complex for now)
             pass
        return MENU_TRANSLATIONS[(menu_key, "en")]
    
    # 3. Fallback to provided default or empty structure
    return {
        "text": default_text if default_text else "Content not available.",
        "buttons": []
    }

# --- SPORT NAME MAPPING (For SQL Lookup) ---
SPORT_NAME_MAPPING = {
    # Telugu
    "కబడ్డీ": "Kabaddi",
    "అథ్లెటిక్స్": "Athletics",
    "క్రికెట్": "Cricket",
    "వాలీబాల్": "Volleyball",
    "ఫుట్‌బాల్": "Football",
    "ఖో-ఖో": "Kho-Kho",
    "బ్యాడ్మింటన్": "Badminton",
    "బాస్కెట్‌బాల్": "Basketball",
    "బాక్సింగ్": "Boxing",
    "ఆర్చరీ": "Archery",
    "రెజ్లింగ్": "Wrestling",
    "హాకీ": "Hockey",
    "స్విమ్మింగ్": "Swimming",
    "టేబుల్ టెన్నిస్": "Table Tennis",
    
    # Hindi
    "कबड्डी": "Kabaddi",
    "एथलेटिक्स": "Athletics",
    "क्रिकेट": "Cricket",
    "वॉलीबॉल": "Volleyball",
    "फुटबॉल": "Football",
    "खो-खो": "Kho-Kho",
    "बैडमिंटन": "Badminton",
    "बास्केटबॉल": "Basketball",
    "बॉक्सिंग": "Boxing",
    "तीरंदाजी": "Archery",
    "कुश्ती": "Wrestling",
    "हॉकी": "Hockey",
    "तैराकी": "Swimming",
    "टेबल टेनिस": "Table Tennis"
}

def normalize_sport_name(query):
    '''
    Normalizes a sport name from local language to English.
    Returns the English name if found, else original query.
    '''
    if not query: return query
    
    clean_query = query.strip()
    
    # Direct Lookup
    if clean_query in SPORT_NAME_MAPPING:
        return SPORT_NAME_MAPPING[clean_query]
    
    # Case-insensitive Lookup (though keys are mostly non-ascii)
    for key, val in SPORT_NAME_MAPPING.items():
        if key.lower() == clean_query.lower():
            return val
            
    return clean_query

# Khelo India 8th Edition data (bots/ki_data.py)
from bots.ki_data import KI_TRANSLATIONS
MENU_TRANSLATIONS.update(KI_TRANSLATIONS)
