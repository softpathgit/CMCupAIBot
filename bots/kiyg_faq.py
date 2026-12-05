"""Khelo India Youth Games 2026 (Telangana) - general questions for the Sports Mithra bot.

Source: "Question_KIYG" sheet shared by the SATG team (event poster + official announcements,
5 December 2026). Every answer is in English, Telugu and Hindi, so the answer follows the
language the user picked (Help & Language) whatever language the question is typed in.

How matching works: each entry lists keyword groups. An entry matches when every group has at
least one keyword in the question. The first matching entry wins, so more specific entries are
listed before general ones. English keywords match at
the start of a word ("organis" matches "organising"); Telugu/Hindi keywords match anywhere.

To add a question: add an entry to FAQ below (keywords + answer in en/te/hi) and restart.
"""

from __future__ import annotations

import re

# ---------------------------------------------------------------- shared keyword groups
KHELO = ("khelo", "kiyg", "youth games", "ఖేలో", "యూత్ గేమ్స్", "खेलो", "यूथ गेम्स")
WHEN = ("when", "date", "day", "ఎప్పుడు", "తేదీ", "कब", "तारीख", "तिथि")
WHERE = ("where", "location", "place", "ఎక్కడ", "ప్రదేశ", "कहाँ", "कहां", "जगह")
HOW_MANY = ("how many", "number of", "count", "total", "ఎన్ని", "ఎంత మంది", "సంఖ్య", "कितने", "कितनी", "संख्या")
START = ("start", "begin", "commence", "ప్రారంభం", "ప్రారంభమ", "మొదల", "शुरू", "आरंभ", "प्रारंभ")
MASCOT = ("mascot", "neelamani", "neelmani", "nilamani", "మస్కట్", "నీలమణి", "शुभंकर", "मैस्कॉट", "मस्कट", "नीलमणि")
CHAIR = ("chairman", "chairperson", "chair person", "chair", "ఛైర్మన్", "చైర్మన్", "అధ్యక్ష", "अध्यक्ष", "चेयरमैन")
VICE = ("vice", "managing director", "md of", "వైస్", "ఉపాధ్యక్ష", "మేనేజింగ్ డైరెక్టర్", "वाइस", "उपाध्यक्ष", "प्रबंध निदेशक")
ROLE = ("role", "responsib", "duty", "duties", "job", "work", "పాత్ర", "బాధ్యత", "విధి", "भूमिका", "जिम्मेदारी", "ज़िम्मेदारी", "कार्य")
SATG = ("satg", "sports authority", "స్పోర్ట్స్ అథారిటీ", "క్రీడా ప్రాధికార", "स्पोर्ट्स अथॉरिटी", "खेल प्राधिकरण")
MINISTER = ("minister", "మంత్రి", "मंत्री")
SPORT_WORD = ("discipline", "sport", "game", "క్రీడ", "ఆట", "విభాగ", "खेल", "विधा", "स्पर्धा")
VENUE_WORD = ("venue", "stadium", "ground", "వేదిక", "స్టేడియం", "स्थान", "स्थल", "स्टेडियम", "मैदान")

# ---------------------------------------------------------------- questions and answers
# id, keyword groups, (English, Telugu, Hindi), options
FAQ: list[tuple] = []


def _add(fid, groups, en, te, hi, **opts):
    FAQ.append((fid, groups, (en, te, hi), opts))


# --- Opening / closing ceremonies
_add("opening", [("opening", "inaugur", "ప్రారంభోత్సవ", "ప్రారంభ వేడుక", "उद्घाटन")],
     "🎉 The **Opening Ceremony** will take place on **11 December 2026** at **LB Stadium, Hyderabad**.",
     "🎉 **ప్రారంభోత్సవం** **11 డిసెంబర్ 2026**న **LB స్టేడియం, హైదరాబాద్**లో జరుగుతుంది.",
     "🎉 **उद्घाटन समारोह** **11 दिसंबर 2026** को **LB स्टेडियम, हैदराबाद** में होगा।")
_add("closing", [("closing", "ముగింపు", "समापन")],
     "🏁 The **Closing Ceremony** will take place on **22 December 2026** at **Gachibowli Stadium, Rangareddy**.",
     "🏁 **ముగింపు వేడుక** **22 డిసెంబర్ 2026**న **గచ్చిబౌలి స్టేడియం, రంగారెడ్డి**లో జరుగుతుంది.",
     "🏁 **समापन समारोह** **22 दिसंबर 2026** को **गाचीबौली स्टेडियम, रंगारेड्डी** में होगा।")
_add("ceremonies", [("ceremon", "వేడుక", "समारोह")],
     "🎉 **Opening Ceremony:** 11 December 2026 · LB Stadium, Hyderabad\n"
     "🏁 **Closing Ceremony:** 22 December 2026 · Gachibowli Stadium, Rangareddy",
     "🎉 **ప్రారంభోత్సవం:** 11 డిసెంబర్ 2026 · LB స్టేడియం, హైదరాబాద్\n"
     "🏁 **ముగింపు వేడుక:** 22 డిసెంబర్ 2026 · గచ్చిబౌలి స్టేడియం, రంగారెడ్డి",
     "🎉 **उद्घाटन समारोह:** 11 दिसंबर 2026 · LB स्टेडियम, हैदराबाद\n"
     "🏁 **समापन समारोह:** 22 दिसंबर 2026 · गाचीबौली स्टेडियम, रंगारेड्डी")

# --- Mascot (specific questions first, then the general one)
_add("m_colour", [MASCOT, ("colour", "color", "రంగు", "रंग")],
     "🎨 Neelamani's colours are **blue and turquoise**.",
     "🎨 నీలమణి రంగులు **నీలం మరియు టర్కోయిస్ (నీలి-ఆకుపచ్చ)**.",
     "🎨 नीलमणि के रंग **नीला और फ़िरोज़ी** हैं।")
_add("m_crest", [("crest", "కిరీట", "శిఖ", "కలగీ", "कलगी", "शिखा")],
     "Neelamani's crest symbolises **energy and forward movement**.",
     "నీలమణి కిరీటం (శిఖ) **శక్తి మరియు ముందుకు సాగడానికి** ప్రతీక.",
     "नीलमणि की कलगी **ऊर्जा और आगे बढ़ने** का प्रतीक है।")
_add("m_eyes", [MASCOT, ("eye", "కళ్ళు", "కళ్లు", "కన్ను", "आँख", "आंख")],
     "Neelamani's eyes represent **focus, intelligence and spirit**.",
     "నీలమణి కళ్ళు **ఏకాగ్రత, తెలివి మరియు ఉత్సాహానికి** ప్రతీక.",
     "नीलमणि की आँखें **एकाग्रता, बुद्धिमत्ता और जोश** को दर्शाती हैं।")
_add("m_beak", [("beak", "ముక్కు", "చంచు", "चोंच")],
     "Neelamani's beak signifies **determination and leadership**.",
     "నీలమణి ముక్కు **పట్టుదల మరియు నాయకత్వానికి** ప్రతీక.",
     "नीलमणि की चोंच **दृढ़ संकल्प और नेतृत्व** का प्रतीक है।")
_add("m_feather", [("feather", "ఈక", "पंख")],
     "Neelamani's blue and turquoise feathers represent **vibrancy, freedom and confidence**.",
     "నీలమణి నీలం, టర్కోయిస్ ఈకలు **ఉత్సాహం, స్వేచ్ఛ మరియు ఆత్మవిశ్వాసానికి** ప్రతీక.",
     "नीलमणि के नीले और फ़िरोज़ी पंख **जीवंतता, स्वतंत्रता और आत्मविश्वास** को दर्शाते हैं।")
_add("m_qualities", [MASCOT, ("qualit", "trait", "characteristic", "లక్షణ", "గుణ", "गुण", "विशेषता")],
     "Neelamani's four defining qualities: **Vibrant, Courageous, Agile and Pride**.",
     "నీలమణి నాలుగు ముఖ్య లక్షణాలు: **ఉత్సాహం (Vibrant), ధైర్యం (Courageous), చురుకుదనం (Agile), గర్వం (Pride)**.",
     "नीलमणि के चार प्रमुख गुण: **जीवंत (Vibrant), साहसी (Courageous), फुर्तीला (Agile) और गौरव (Pride)**।")
_add("m_why", [MASCOT, ("why", "selected", "chosen", "choose", "ఎందుకు", "ఎంచుకు", "क्यों", "चुना")],
     "Neelamani was selected to represent the **sporting spirit, cultural pride and aspirations of young athletes**.",
     "యువ క్రీడాకారుల **క్రీడా స్ఫూర్తి, సాంస్కృతిక గర్వం మరియు ఆకాంక్షలకు** ప్రతీకగా నీలమణిని ఎంచుకున్నారు.",
     "नीलमणि को युवा खिलाड़ियों की **खेल भावना, सांस्कृतिक गौरव और आकांक्षाओं** का प्रतिनिधित्व करने के लिए चुना गया।")
_add("m_message", [MASCOT, ("message", "convey", "సందేశ", "संदेश")],
     "Neelamani's message to young athletes: **stay confident, courageous, energetic and determined** while pursuing sporting excellence.",
     "యువ క్రీడాకారులకు నీలమణి సందేశం: క్రీడా శ్రేష్ఠత సాధనలో **ఆత్మవిశ్వాసంతో, ధైర్యంగా, ఉత్సాహంగా, పట్టుదలతో** ఉండండి.",
     "युवा खिलाड़ियों के लिए नीलमणि का संदेश: खेल में उत्कृष्टता पाने के लिए **आत्मविश्वासी, साहसी, ऊर्जावान और दृढ़** रहें।")
_add("unveil", [("unveil", "launched the", "launch", "ఆవిష్కర", "अनावरण", "लॉन्च")],
     "The KIYG 2026 logo and mascot were unveiled by **Union Sports Minister Dr. Mansukh Mandaviya** and "
     "**Telangana Chief Minister Sri A. Revanth Reddy**.",
     "KIYG 2026 లోగో, మస్కట్‌ను **కేంద్ర క్రీడా మంత్రి డా. మన్సుఖ్ మాండవీయ** మరియు "
     "**తెలంగాణ ముఖ్యమంత్రి శ్రీ ఎ. రేవంత్ రెడ్డి** ఆవిష్కరించారు.",
     "KIYG 2026 के लोगो और शुभंकर का अनावरण **केंद्रीय खेल मंत्री डॉ. मनसुख मांडविया** और "
     "**तेलंगाना के मुख्यमंत्री श्री ए. रेवंत रेड्डी** ने किया।")
_add("m_represent", [MASCOT, ("represent", "symbol", "stand for", "signif", "mean", "ప్రతీక", "సూచ", "అర్థం", "प्रतीक", "दर्शा", "अर्थ", "प्रतिनिधित्व")],
     "Neelamani represents **energy, agility, determination, youth and sportsmanship**.",
     "నీలమణి **శక్తి, చురుకుదనం, పట్టుదల, యువత మరియు క్రీడా స్ఫూర్తికి** ప్రతీక.",
     "नीलमणि **ऊर्जा, फुर्ती, दृढ़ संकल्प, युवा और खेल भावना** का प्रतीक है।")
_add("mascot", [MASCOT],
     "🦚 **Neelamani** is the official mascot of KIYG 2026.\n"
     "It represents energy, agility, determination, youth and sportsmanship.\n"
     "🎨 Colours: blue and turquoise · ⭐ Qualities: Vibrant, Courageous, Agile and Pride.",
     "🦚 **నీలమణి** KIYG 2026 అధికారిక మస్కట్.\n"
     "ఇది శక్తి, చురుకుదనం, పట్టుదల, యువత మరియు క్రీడా స్ఫూర్తికి ప్రతీక.\n"
     "🎨 రంగులు: నీలం, టర్కోయిస్ · ⭐ లక్షణాలు: ఉత్సాహం, ధైర్యం, చురుకుదనం, గర్వం.",
     "🦚 **नीलमणि** KIYG 2026 का आधिकारिक शुभंकर है।\n"
     "यह ऊर्जा, फुर्ती, दृढ़ संकल्प, युवा और खेल भावना का प्रतीक है।\n"
     "🎨 रंग: नीला और फ़िरोज़ी · ⭐ गुण: जीवंत, साहसी, फुर्तीला और गौरव।")

# --- Government leaders
_add("union_minister", [("union", "central", "india's", "కేంద్ర", "केंद्रीय", "केन्द्रीय"), MINISTER],
     "The Union Minister for Youth Affairs and Sports is **Dr. Mansukh Mandaviya**.",
     "కేంద్ర యువజన వ్యవహారాలు & క్రీడల మంత్రి **డా. మన్సుఖ్ మాండవీయ**.",
     "केंद्रीय युवा कार्यक्रम एवं खेल मंत्री **डॉ. मनसुख मांडविया** हैं।")
_add("sports_minister", [("sport", "youth", "క్రీడ", "యువజన", "खेल", "युवा"), MINISTER],
     "The Sports and Youth Services Minister of Telangana is **Sri Vakiti Srihari**.",
     "తెలంగాణ క్రీడలు & యువజన సేవల మంత్రి **శ్రీ వాకిటి శ్రీహరి**.",
     "तेलंगाना के खेल एवं युवा सेवा मंत्री **श्री वाकिटि श्रीहरि** हैं।")
_add("chief_minister", [("chief minister", "cm of telangana", "telangana cm", "ముఖ్యమంత్రి", "సీఎం", "मुख्यमंत्री", "सीएम")],
     "The Chief Minister of Telangana is **Sri Anumula Revanth Reddy**.",
     "తెలంగాణ ముఖ్యమంత్రి **శ్రీ అనుముల రేవంత్ రెడ్డి**.",
     "तेलंगाना के मुख्यमंत्री **श्री अनुमुला रेवंत रेड्डी** हैं।")
_add("special_cs", [("special", "ప్రత్యేక", "विशेष"), ("chief secretary", "secretary", "ప్రధాన కార్యదర్శి", "కార్యదర్శి", "मुख्य सचिव", "सचिव")],
     "The Special Chief Secretary associated with the Sports Department is **Sri Jayesh Ranjan**.",
     "క్రీడా శాఖకు సంబంధించిన ప్రత్యేక ప్రధాన కార్యదర్శి **శ్రీ జయేష్ రంజన్**.",
     "खेल विभाग से जुड़े विशेष मुख्य सचिव **श्री जयेश रंजन** हैं।")
_add("chief_secretary", [("chief secretary", "cs of telangana", "ప్రధాన కార్యదర్శి", "मुख्य सचिव")],
     "The Chief Secretary of Telangana is **Sri Sanjay Jaju, IAS**.",
     "తెలంగాణ ప్రధాన కార్యదర్శి **శ్రీ సంజయ్ జాజు, IAS**.",
     "तेलंगाना के मुख्य सचिव **श्री संजय जाजू, IAS** हैं।")
_add("advisor", [("advisor", "adviser", "advisory", "సలహాదారు", "सलाहकार")],
     "The Government Sports Affairs Advisor mentioned in the KIYG preparations is **Sri A. P. Jithender Reddy**.",
     "KIYG ఏర్పాట్లలో పేర్కొన్న ప్రభుత్వ క్రీడా వ్యవహారాల సలహాదారు **శ్రీ ఎ. పి. జితేందర్ రెడ్డి**.",
     "KIYG की तैयारियों में उल्लिखित सरकारी खेल मामलों के सलाहकार **श्री ए. पी. जितेंद्र रेड्डी** हैं।")

# --- SATG officials and administration
_add("vice_role", [VICE, ROLE],
     "The SATG Vice-Chairperson and Managing Director handles **administrative leadership, coordination and "
     "implementation** of sports programmes and activities.",
     "SATG వైస్-ఛైర్‌పర్సన్ & మేనేజింగ్ డైరెక్టర్ క్రీడా కార్యక్రమాల **పరిపాలనా నాయకత్వం, సమన్వయం మరియు అమలు** బాధ్యతలు చూస్తారు.",
     "SATG के उपाध्यक्ष एवं प्रबंध निदेशक खेल कार्यक्रमों और गतिविधियों के **प्रशासनिक नेतृत्व, समन्वय और क्रियान्वयन** की जिम्मेदारी संभालते हैं।")
_add("chair_role", [CHAIR, ROLE],
     "The SATG Chairman **provides leadership and oversees the organisation's strategic direction**.",
     "SATG ఛైర్మన్ **నాయకత్వం అందిస్తూ సంస్థ వ్యూహాత్మక దిశను పర్యవేక్షిస్తారు**.",
     "SATG अध्यक्ष **नेतृत्व प्रदान करते हैं और संगठन की रणनीतिक दिशा की देखरेख करते हैं**।")
_add("vice", [VICE],
     "The Vice-Chairperson and Managing Director of SATG is **Dr. A. Sonibala Devi, IFS**.",
     "SATG వైస్-ఛైర్‌పర్సన్ & మేనేజింగ్ డైరెక్టర్ **డా. ఎ. సోనీబాల దేవి, IFS**.",
     "SATG की उपाध्यक्ष एवं प्रबंध निदेशक **डॉ. ए. सोनीबाला देवी, IFS** हैं।")
_add("chair", [CHAIR],
     "The Chairman of SATG is **Sri Shiva Sena Reddy**.",
     "SATG ఛైర్మన్ **శ్రీ శివసేన రెడ్డి**.",
     "SATG के अध्यक्ष **श्री शिवसेना रेड्डी** हैं।")
_add("satg_full", [("full form", "stand for", "stands for", "expand", "abbreviation", "పూర్తి పేరు", "విస్తరణ", "पूरा नाम", "फुल फॉर्म"), ("satg",)],
     "SATG stands for **Sports Authority of Telangana Government**.",
     "SATG పూర్తి పేరు **Sports Authority of Telangana Government (తెలంగాణ ప్రభుత్వ క్రీడా ప్రాధికార సంస్థ)**.",
     "SATG का पूरा नाम **Sports Authority of Telangana Government (तेलंगाना सरकार खेल प्राधिकरण)** है।")
_add("associations", [("association", "federation", "సంఘ", "संघ")],
     "Yes. SATG coordinates with **state sports associations and other stakeholders**.",
     "అవును. SATG **రాష్ట్ర క్రీడా సంఘాలు మరియు ఇతర భాగస్వాములతో** సమన్వయం చేస్తుంది.",
     "हाँ। SATG **राज्य खेल संघों और अन्य हितधारकों** के साथ समन्वय करता है।")
_add("technical", [("technical", "సాంకేతిక", "तकनीकी")],
     "Technical sports coordination is handled by the **designated SATG technical officials, sports associations "
     "and the respective competition authorities**.",
     "సాంకేతిక క్రీడా సమన్వయాన్ని **నియమిత SATG సాంకేతిక అధికారులు, క్రీడా సంఘాలు మరియు సంబంధిత పోటీ అధికారులు** చూస్తారు.",
     "तकनीकी खेल समन्वय **नामित SATG तकनीकी अधिकारी, खेल संघ और संबंधित प्रतियोगिता प्राधिकरण** संभालते हैं।")
_add("venue_arr", [("venue-level", "venue level", "arrangement", "venue manager", "ఏర్పాట్ల", "ఏర్పాటు", "व्यवस्था")],
     "Venue-level arrangements are handled by the **designated venue managers, sport managers and event "
     "coordination teams**.",
     "వేదిక స్థాయి ఏర్పాట్లను **నియమిత వేదిక మేనేజర్లు, స్పోర్ట్ మేనేజర్లు మరియు ఈవెంట్ సమన్వయ బృందాలు** చూస్తాయి.",
     "स्थल-स्तरीय व्यवस्थाएँ **नामित स्थल प्रबंधक, खेल प्रबंधक और आयोजन समन्वय टीमें** संभालती हैं।")
_add("satg_role", [SATG, ROLE],
     "SATG coordinates **sports arrangements, infrastructure, athlete preparation, venue readiness and "
     "event-related activities** for KIYG 2026 in Telangana.",
     "తెలంగాణలో KIYG 2026 కోసం SATG **క్రీడా ఏర్పాట్లు, మౌలిక సదుపాయాలు, క్రీడాకారుల సన్నద్ధత, వేదికల సిద్ధత "
     "మరియు ఈవెంట్ సంబంధిత కార్యకలాపాలను** సమన్వయం చేస్తుంది.",
     "तेलंगाना में KIYG 2026 के लिए SATG **खेल व्यवस्थाओं, बुनियादी ढांचे, खिलाड़ियों की तैयारी, स्थलों की तैयारी "
     "और आयोजन से जुड़ी गतिविधियों** का समन्वय करता है।")

# --- Safety and visitor assistance
_add("harassment", [("harass", "abuse", "complain", "complaint", "grievance", "unsafe", "misbehav", "report",
                     "వేధింప", "ఫిర్యాదు", "उत्पीड़न", "शिकायत", "दुर्व्यवहार")],
     "If an athlete faces harassment or a safety concern, contact the **designated Safeguarding Officer** or the "
     "**authorised event grievance-support team**. Complaints can be raised with the designated safeguarding and "
     "grievance redressal authorities.",
     "వేధింపులు లేదా భద్రతా సమస్య ఎదురైతే **నియమిత సేఫ్‌గార్డింగ్ అధికారిని** లేదా **అధీకృత ఈవెంట్ ఫిర్యాదు సహాయ "
     "బృందాన్ని** సంప్రదించండి. ఫిర్యాదులను నియమిత సేఫ్‌గార్డింగ్, ఫిర్యాదుల పరిష్కార అధికారులకు ఇవ్వవచ్చు.",
     "उत्पीड़न या सुरक्षा संबंधी समस्या होने पर **नामित सेफगार्डिंग अधिकारी** या **अधिकृत शिकायत सहायता टीम** से "
     "संपर्क करें। शिकायतें नामित सेफगार्डिंग और शिकायत निवारण अधिकारियों के पास दर्ज की जा सकती हैं।")
_add("emergency", [("emergency", "medical", "ambulance", "first aid", "injur", "అత్యవసర", "వైద్య", "आपात", "आपातकाल", "चिकित्सा", "इमरजेंसी")],
     "🚑 In an emergency, contact the **venue helpdesk, event security or medical personnel immediately**.",
     "🚑 అత్యవసర పరిస్థితిలో వెంటనే **వేదిక హెల్ప్‌డెస్క్, ఈవెంట్ భద్రతా సిబ్బంది లేదా వైద్య సిబ్బందిని** సంప్రదించండి.",
     "🚑 आपात स्थिति में तुरंत **स्थल हेल्पडेस्क, आयोजन सुरक्षा या चिकित्सा कर्मियों** से संपर्क करें।")
_add("committee", [("committee", "కమిటీ", "समिति")],
     "Yes. A dedicated **Safeguarding Committee** has been constituted for KIYG 2026.",
     "అవును. KIYG 2026 కోసం ప్రత్యేక **సేఫ్‌గార్డింగ్ కమిటీ** ఏర్పాటు చేశారు.",
     "हाँ। KIYG 2026 के लिए एक समर्पित **सेफगार्डिंग समिति** गठित की गई है।")
_add("safety", [("safety", "safe sport", "safeguard", "security", "secure", "భద్రత", "రక్షణ", "सुरक्षा")],
     "🛡️ Yes. SATG is introducing a **Safe Sport Safeguarding Framework** for KIYG 2026: a dedicated Safeguarding "
     "Committee has been constituted and **trained safeguarding officers will be deployed at every competition venue**.",
     "🛡️ అవును. KIYG 2026 కోసం SATG **సేఫ్ స్పోర్ట్ సేఫ్‌గార్డింగ్ ఫ్రేమ్‌వర్క్** ప్రవేశపెడుతోంది: ప్రత్యేక సేఫ్‌గార్డింగ్ "
     "కమిటీ ఏర్పాటైంది, **ప్రతి పోటీ వేదిక వద్ద శిక్షణ పొందిన సేఫ్‌గార్డింగ్ అధికారులు** ఉంటారు.",
     "🛡️ हाँ। SATG, KIYG 2026 के लिए **सेफ स्पोर्ट सेफगार्डिंग फ्रेमवर्क** ला रहा है: एक समर्पित सेफगार्डिंग समिति गठित "
     "की गई है और **हर प्रतियोगिता स्थल पर प्रशिक्षित सेफगार्डिंग अधिकारी** तैनात होंगे।")
_add("parents", [("parent", "తల్లిదండ్రు", "माता-पिता", "माता पिता", "अभिभावक")],
     "Parents can get athlete-related information through the **respective team management and the authorised "
     "event information desk**.",
     "క్రీడాకారుల సమాచారాన్ని తల్లిదండ్రులు **సంబంధిత టీమ్ మేనేజ్‌మెంట్ మరియు అధీకృత ఈవెంట్ సమాచార కేంద్రం** ద్వారా పొందవచ్చు.",
     "अभिभावक खिलाड़ियों से जुड़ी जानकारी **संबंधित टीम प्रबंधन और अधिकृत आयोजन सूचना डेस्क** से प्राप्त कर सकते हैं।")
_add("contact", [("contact", "assistance", "helpdesk", "help desk", "who should", "reach out", "సంప్రదించ", "హెల్ప్‌డెస్క్", "संपर्क", "हेल्पडेस्क")],
     "Athletes should contact their **team managers, sport officials or the authorised event helpdesk** for "
     "event-related assistance.\n\n📞 SATG helpline: +91 72868 51734",
     "ఈవెంట్ సంబంధిత సహాయం కోసం క్రీడాకారులు తమ **టీమ్ మేనేజర్లు, క్రీడా అధికారులు లేదా అధీకృత ఈవెంట్ హెల్ప్‌డెస్క్‌ను** "
     "సంప్రదించాలి.\n\n📞 SATG హెల్ప్‌లైన్: +91 72868 51734",
     "आयोजन संबंधी सहायता के लिए खिलाड़ी अपने **टीम मैनेजर, खेल अधिकारियों या अधिकृत आयोजन हेल्पडेस्क** से संपर्क "
     "करें।\n\n📞 SATG हेल्पलाइन: +91 72868 51734")

# --- Sports and competitions
_add("softball_debut", [("softball", "సాఫ్ట్‌బాల్", "सॉफ्टबॉल"),
                        ("debut", "new", "first time", "included", "include", "కొత్త", "మొదటిసారి", "नया", "पहली बार", "शामिल")],
     "Yes. **Softball makes its debut as a competitive sport** in this edition.\n"
     "🗓️ 17–21 December 2026 · 🏟️ Gachibowli Main Stadium, Rangareddy",
     "అవును. ఈ ఎడిషన్‌లో **సాఫ్ట్‌బాల్ మొదటిసారి పోటీ క్రీడగా** చేరింది.\n"
     "🗓️ 17–21 డిసెంబర్ 2026 · 🏟️ గచ్చిబౌలి మెయిన్ స్టేడియం, రంగారెడ్డి",
     "हाँ। इस संस्करण में **सॉफ्टबॉल पहली बार प्रतिस्पर्धी खेल** के रूप में शामिल है।\n"
     "🗓️ 17–21 दिसंबर 2026 · 🏟️ गाचीबौली मुख्य स्टेडियम, रंगारेड्डी", sport_ok=True)
_add("karrasamu", [("karra samu", "karrasamu", "karra", "కర్ర సాము", "కర్రసాము", "कर्रा सामु", "करा सामु", "कर्रासामु")],
     "🥢 **Karra Samu** (demonstration sport) will be held at **TGSS, Hakimpet, Medchal-Malkajgiri** "
     "on **18–19 December 2026** (2 days).",
     "🥢 **కర్ర సాము** (ప్రదర్శన క్రీడ) **TGSS, హకీంపేట్, మేడ్చల్-మల్కాజ్‌గిరి**లో "
     "**18–19 డిసెంబర్ 2026** (2 రోజులు) జరుగుతుంది.",
     "🥢 **कर्रा सामु** (प्रदर्शन खेल) **TGSS, हकीमपेट, मेडचल-मलकाजगिरी** में "
     "**18–19 दिसंबर 2026** (2 दिन) को होगा।")
_add("sailing", [("sailing", "sail", "సెయిలింగ్", "నౌకాయాన", "सेलिंग", "नौकायन")],
     "⛵ **Sailing** is a **demonstration sport** at KIYG 2026.\n🗓️ 19–20 December 2026 (2 days)",
     "⛵ **సెయిలింగ్** KIYG 2026లో **ప్రదర్శన క్రీడ**.\n🗓️ 19–20 డిసెంబర్ 2026 (2 రోజులు)",
     "⛵ **सेलिंग (नौकायन)** KIYG 2026 में एक **प्रदर्शन खेल** है।\n🗓️ 19–20 दिसंबर 2026 (2 दिन)")
_add("demo", [("demonstration", "demo", "ప్రదర్శన క్రీడ", "ప్రదర్శన", "प्रदर्शन")],
     "There are **2 demonstration sports**: **Sailing** (19–20 Dec) and **Karra Samu** (18–19 Dec, TGSS Hakimpet).\n\n"
     "Demonstration sports are showcased as part of the event but are distinct from the competitive medal disciplines.",
     "**2 ప్రదర్శన క్రీడలు** ఉన్నాయి: **సెయిలింగ్** (19–20 డిసెంబర్) మరియు **కర్ర సాము** (18–19 డిసెంబర్, TGSS హకీంపేట్).\n\n"
     "ప్రదర్శన క్రీడలను ఈవెంట్‌లో ప్రదర్శిస్తారు, కానీ ఇవి పతకాల పోటీ క్రీడల నుండి వేరు.",
     "**2 प्रदर्शन खेल** हैं: **सेलिंग** (19–20 दिसंबर) और **कर्रा सामु** (18–19 दिसंबर, TGSS हकीमपेट)।\n\n"
     "प्रदर्शन खेल आयोजन का हिस्सा होते हैं, लेकिन ये पदक वाली प्रतिस्पर्धी विधाओं से अलग होते हैं।")
_add("cricket", [("cricket", "క్రికెట్", "क्रिकेट")],
     "🏏 Cricket is **not** part of KIYG 2026. Tap *Disciplines* to see the 27 sports.",
     "🏏 KIYG 2026లో క్రికెట్ **లేదు**. 27 క్రీడల కోసం *క్రీడా విభాగాలు* నొక్కండి.",
     "🏏 KIYG 2026 में क्रिकेट **शामिल नहीं** है। 27 खेल देखने के लिए *खेल विधाएं* दबाएँ।")
_add("traditional", [("traditional", "indigenous", "indian sport", "desi", "సాంప్రదాయ", "దేశీయ", "पारंपरिक", "देसी", "स्वदेशी")],
     "Yes. Traditional disciplines include **Mallakhamb, Gatka, Thang-Ta, Kalaripayattu, Yogasana and Karra Samu**.",
     "అవును. సాంప్రదాయ క్రీడలు: **మల్లఖంబ్, గట్కా, థాంగ్-టా, కలరిపయట్టు, యోగాసనం మరియు కర్ర సాము**.",
     "हाँ। पारंपरिक खेलों में **मल्लखंब, गतका, थांग-ता, कलारीपयट्टू, योगासन और कर्रा सामु** शामिल हैं।")
_add("longest", [("longest", "most days", "longest duration", "ఎక్కువ రోజులు", "అత్యధిక రోజులు", "सबसे लंबी", "सबसे लंबा", "सबसे ज्यादा दिन", "सबसे अधिक दिन")],
     "⚽ **Football** has the longest competition: **10 days** (12–21 December).",
     "⚽ **ఫుట్‌బాల్** పోటీలు ఎక్కువ కాలం: **10 రోజులు** (12–21 డిసెంబర్).",
     "⚽ **फुटबॉल** की प्रतियोगिता सबसे लंबी है: **10 दिन** (12–21 दिसंबर)।")
_add("seven_day", [("7-day", "7 day", "seven day", "seven-day", "7 రోజుల", "ఏడు రోజుల", "7 दिन", "सात दिन")],
     "🏑 **Hockey** has a 7-day competition (12–18 December).",
     "🏑 **హాకీ** పోటీలు 7 రోజులు (12–18 డిసెంబర్).",
     "🏑 **हॉकी** की प्रतियोगिता 7 दिन की है (12–18 दिसंबर)।")
_add("final_day", [("final day", "last day", "చివరి రోజు", "ఆఖరి రోజు", "अंतिम दिन", "आखिरी दिन")],
     "🏁 On the final day, **22 December 2026**: Wrestling, Volleyball, Kho Kho, Cycling (Road) and Mallakhamb, "
     "followed by the Closing Ceremony at Gachibowli Stadium.",
     "🏁 చివరి రోజు **22 డిసెంబర్ 2026**: రెజ్లింగ్, వాలీబాల్, ఖో-ఖో, సైక్లింగ్ (రోడ్), మల్లఖంబ్; "
     "తర్వాత గచ్చిబౌలి స్టేడియంలో ముగింపు వేడుక.",
     "🏁 अंतिम दिन **22 दिसंबर 2026** को: कुश्ती, वॉलीबॉल, खो-खो, साइकिलिंग (रोड) और मल्लखंब, "
     "इसके बाद गाचीबौली स्टेडियम में समापन समारोह।")
_add("multi_sport", [("multiple sport", "more than one", "two sports", "multiple", "ఒకటి కంటే ఎక్కువ", "రెండు క్రీడ", "एक से अधिक", "दो खेल")],
     "Participation in more than one sport depends on the **eligibility rules and competition schedules** of the respective sports.",
     "ఒకటి కంటే ఎక్కువ క్రీడల్లో పాల్గొనడం సంబంధిత క్రీడల **అర్హత నియమాలు మరియు పోటీ షెడ్యూల్‌పై** ఆధారపడి ఉంటుంది.",
     "एक से अधिक खेलों में भागीदारी संबंधित खेलों के **पात्रता नियमों और प्रतियोगिता कार्यक्रम** पर निर्भर करती है।")
_add("medals", [("medal", "award", "prize", "పతక", "బహుమతి", "पदक", "पुरस्कार")],
     "🥇 Medals and awards are given according to the **official competition rules and results**.",
     "🥇 పతకాలు, బహుమతులు **అధికారిక పోటీ నియమాలు మరియు ఫలితాల** ప్రకారం ఇస్తారు.",
     "🥇 पदक और पुरस्कार **आधिकारिक प्रतियोगिता नियमों और परिणामों** के अनुसार दिए जाते हैं।")
_add("rules", [("rule", "regulation", "నియమ", "నిబంధన", "नियम")],
     "Competition rules are decided by the **respective recognised sports authorities and competition technical officials**.",
     "పోటీ నియమాలను **సంబంధిత గుర్తింపు పొందిన క్రీడా సంస్థలు మరియు పోటీ సాంకేతిక అధికారులు** నిర్ణయిస్తారు.",
     "प्रतियोगिता के नियम **संबंधित मान्यता प्राप्त खेल प्राधिकरण और प्रतियोगिता तकनीकी अधिकारी** तय करते हैं।")
_add("selection", [("selected", "selection", "select", "qualif", "ఎంపిక", "अर्हता", "चयन", "चुने")],
     "Athletes are selected through the **applicable selection and qualification procedures for each sport**.",
     "ప్రతి క్రీడకు వర్తించే **ఎంపిక మరియు అర్హత ప్రక్రియల** ద్వారా క్రీడాకారులను ఎంపిక చేస్తారు.",
     "खिलाड़ियों का चयन **प्रत्येक खेल की लागू चयन और अर्हता प्रक्रियाओं** के माध्यम से होता है।")
_add("register", [("register", "registration", "apply", "enrol", "enroll", "నమోదు", "రిజిస్ట్రేషన్", "पंजीकरण", "रजिस्ट्रेशन", "आवेदन")],
     "Athlete registration details are not given in the event poster. Athletes take part through their state/UT "
     "teams under the selection rules of each sport. Please follow official SATG and Khelo India announcements.",
     "క్రీడాకారుల నమోదు వివరాలు ఈవెంట్ పోస్టర్‌లో లేవు. ప్రతి క్రీడ ఎంపిక నియమాల ప్రకారం క్రీడాకారులు తమ రాష్ట్ర/కేంద్రపాలిత "
     "ప్రాంత జట్ల ద్వారా పాల్గొంటారు. దయచేసి SATG, ఖేలో ఇండియా అధికారిక ప్రకటనలను చూడండి.",
     "खिलाड़ी पंजीकरण की जानकारी आयोजन पोस्टर में नहीं दी गई है। खिलाड़ी प्रत्येक खेल के चयन नियमों के अनुसार अपनी "
     "राज्य/केंद्र शासित प्रदेश टीमों के माध्यम से भाग लेते हैं। कृपया SATG और खेलो इंडिया की आधिकारिक घोषणाएँ देखें।")
_add("eligibility", [("who can participate", "eligib", "who can take part", "can i participate", "participate", "age limit",
                      "అర్హత", "పాల్గొన", "पात्र", "भाग ले", "हिस्सा ले")],
     "Eligible young athletes who meet the competition's **age, qualification and selection criteria** can "
     "participate. Athletes from States and Union Territories across India take part.",
     "పోటీ **వయస్సు, అర్హత మరియు ఎంపిక ప్రమాణాలను** పూర్తి చేసే యువ క్రీడాకారులు పాల్గొనవచ్చు. "
     "దేశంలోని అన్ని రాష్ట్రాలు, కేంద్రపాలిత ప్రాంతాల క్రీడాకారులు పాల్గొంటారు.",
     "प्रतियोगिता के **आयु, अर्हता और चयन मानदंड** पूरे करने वाले युवा खिलाड़ी भाग ले सकते हैं। "
     "देश भर के राज्यों और केंद्र शासित प्रदेशों के खिलाड़ी भाग लेते हैं।")

# --- Visitors
_add("ticket", [("ticket", "pass", "entry fee", "టికెట్", "పాస్", "टिकट", "पास")],
     "🎟️ Ticket information has not been announced in the event poster. Please follow official SATG announcements "
     "or ask at the venue helpdesk.",
     "🎟️ టికెట్ సమాచారం ఈవెంట్ పోస్టర్‌లో ప్రకటించలేదు. దయచేసి SATG అధికారిక ప్రకటనలు చూడండి లేదా వేదిక హెల్ప్‌డెస్క్‌లో అడగండి.",
     "🎟️ टिकट की जानकारी आयोजन पोस्टर में घोषित नहीं की गई है। कृपया SATG की आधिकारिक घोषणाएँ देखें या स्थल हेल्पडेस्क पर पूछें।")
_add("accommodation", [("accommodation", "accomodation", "stay", "hotel", "lodging", "hostel", "వసతి", "బస", "आवास", "ठहर", "रहने")],
     "🏨 Accommodation details are not mentioned in the event poster. Athletes should check with their team management.",
     "🏨 వసతి వివరాలు ఈవెంట్ పోస్టర్‌లో లేవు. క్రీడాకారులు తమ టీమ్ మేనేజ్‌మెంట్‌ను సంప్రదించాలి.",
     "🏨 आवास की जानकारी आयोजन पोस्टर में नहीं दी गई है। खिलाड़ी अपने टीम प्रबंधन से पता करें।")
_add("timings", [("timing", "what time", "match time", "start time", "సమయం", "సమయాలు", "టైమింగ్", "समय", "टाइमिंग")],
     "⏰ Individual competition timings are not given in the poster yet. Tap *Schedule* to see the dates of every sport.",
     "⏰ ఒక్కో పోటీ సమయాలు పోస్టర్‌లో ఇంకా ఇవ్వలేదు. ప్రతి క్రీడ తేదీల కోసం *షెడ్యూల్* నొక్కండి.",
     "⏰ प्रत्येक प्रतियोगिता का समय अभी पोस्टर में नहीं दिया गया है। सभी खेलों की तारीखें देखने के लिए *कार्यक्रम* दबाएँ।")
_add("website", [("website", "web site", "official site", "portal", "url", "link", "వెబ్‌సైట్", "వెబ్ సైట్", "वेबसाइट")],
     "🌐 The poster does not list an official website. For updates, follow Sports Authority of Telangana "
     "announcements and https://www.kheloindia.gov.in",
     "🌐 పోస్టర్‌లో అధికారిక వెబ్‌సైట్ లేదు. తాజా సమాచారం కోసం స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ ప్రకటనలు మరియు "
     "https://www.kheloindia.gov.in చూడండి.",
     "🌐 पोस्टर में कोई आधिकारिक वेबसाइट नहीं दी गई है। ताज़ा जानकारी के लिए स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना की घोषणाएँ और "
     "https://www.kheloindia.gov.in देखें।")
_add("visit", [("visit", "visitor", "spectator", "watch", "public", "audience", "entry", "సందర్శ", "ప్రేక్షక", "చూడవచ్చ", "दर्शक", "देखने", "प्रवेश")],
     "👀 The 20 competition venues are listed under *Venues*. Visitor entry and access details have not been "
     "announced yet; please check official KIYG/SATG channels or the venue helpdesk.",
     "👀 20 పోటీ వేదికలు *వేదికలు* విభాగంలో ఉన్నాయి. సందర్శకుల ప్రవేశ వివరాలు ఇంకా ప్రకటించలేదు; దయచేసి KIYG/SATG "
     "అధికారిక సమాచారం లేదా వేదిక హెల్ప్‌డెస్క్‌ను చూడండి.",
     "👀 20 प्रतियोगिता स्थल *स्थान* में दिए गए हैं। दर्शकों के प्रवेश की जानकारी अभी घोषित नहीं हुई है; कृपया KIYG/SATG "
     "के आधिकारिक माध्यम या स्थल हेल्पडेस्क देखें।")

# --- General event information (after the specific ones)
_add("venues_hyd", [VENUE_WORD, HOW_MANY, ("hyderabad", "హైదరాబాద్", "हैदराबाद")],
     "🏟️ Hyderabad has **6 venues**: KVBR Stadium (Yousufguda), RRC Indoor Stadium (Secunderabad), LB Indoor Stadium "
     "(Basheerbagh), Tennis Complex (LB Stadium), Water Sports Facility (Hussain Sagar) and OU Velodrome / Tukuguda ORR.",
     "🏟️ హైదరాబాద్‌లో **6 వేదికలు**: KVBR స్టేడియం (యూసుఫ్‌గూడ), RRC ఇండోర్ స్టేడియం (సికింద్రాబాద్), LB ఇండోర్ స్టేడియం "
     "(బషీర్‌బాగ్), టెన్నిస్ కాంప్లెక్స్ (LB స్టేడియం), వాటర్ స్పోర్ట్స్ ఫెసిలిటీ (హుస్సేన్ సాగర్), OU వెలోడ్రోమ్ / తుక్కుగూడ ORR.",
     "🏟️ हैदराबाद में **6 स्थल** हैं: KVBR स्टेडियम (यूसुफगुडा), RRC इंडोर स्टेडियम (सिकंदराबाद), LB इंडोर स्टेडियम "
     "(बशीरबाग), टेनिस कॉम्प्लेक्स (LB स्टेडियम), वॉटर स्पोर्ट्स फैसिलिटी (हुसैन सागर) और OU वेलोड्रोम / तुक्कुगुडा ORR।")
_add("venues_rr", [VENUE_WORD, HOW_MANY, ("rangareddy", "ranga reddy", "rangareddi", "రంగారెడ్డి", "रंगारेड्डी", "रंगारेड्डी")],
     "🏟️ Rangareddy has **8 venues**: Gachibowli Indoor Stadium, Gachibowli Main Stadium, Gachibowli Hockey Stadium, "
     "Gachibowli Aquatic Complex, Saroornagar Indoor Stadium, SATG Shooting Range (HCU), PJR Indoor Stadium "
     "(Chandanagar) and Sreenidhi Deccan Football Club.",
     "🏟️ రంగారెడ్డిలో **8 వేదికలు**: గచ్చిబౌలి ఇండోర్ స్టేడియం, గచ్చిబౌలి మెయిన్ స్టేడియం, గచ్చిబౌలి హాకీ స్టేడియం, "
     "గచ్చిబౌలి ఆక్వాటిక్ కాంప్లెక్స్, సరూర్‌నగర్ ఇండోర్ స్టేడియం, SATG షూటింగ్ రేంజ్ (HCU), PJR ఇండోర్ స్టేడియం "
     "(చందానగర్), శ్రీనిధి డెక్కన్ ఫుట్‌బాల్ క్లబ్.",
     "🏟️ रंगारेड्डी में **8 स्थल** हैं: गाचीबौली इंडोर स्टेडियम, गाचीबौली मुख्य स्टेडियम, गाचीबौली हॉकी स्टेडियम, "
     "गाचीबौली एक्वाटिक कॉम्प्लेक्स, सरूरनगर इंडोर स्टेडियम, SATG शूटिंग रेंज (HCU), PJR इंडोर स्टेडियम "
     "(चंदानगर) और श्रीनिधि डेक्कन फुटबॉल क्लब।")
_add("venues_mm", [VENUE_WORD, HOW_MANY, ("medchal", "malkajgiri", "hakimpet", "మేడ్చల్", "మల్కాజ్‌గిరి", "मेडचल", "मलकाजगिरी")],
     "🏟️ Medchal-Malkajgiri has **1 venue**: TGSS, Hakimpet (Weightlifting, Fencing, Mallakhamb and Karra Samu).",
     "🏟️ మేడ్చల్-మల్కాజ్‌గిరిలో **1 వేదిక**: TGSS, హకీంపేట్ (వెయిట్‌లిఫ్టింగ్, ఫెన్సింగ్, మల్లఖంబ్, కర్ర సాము).",
     "🏟️ मेडचल-मलकाजगिरी में **1 स्थल** है: TGSS, हकीमपेट (भारोत्तोलन, फेंसिंग, मल्लखंब और कर्रा सामु)।")
_add("other_districts", [("other district", "other host", "other place", "outside hyderabad", "ఇతర జిల్లా", "అన్య జిల్లా", "अन्य जिल", "दूसरे जिल")],
     "📍 Besides Hyderabad, Rangareddy and Medchal-Malkajgiri, competitions are hosted in **Hanumakonda** (Athletics), "
     "**Karimnagar** (Judo), **Khammam** (Archery), **Mahabubnagar** (Kabaddi) and **Nizamabad** (Table Tennis).",
     "📍 హైదరాబాద్, రంగారెడ్డి, మేడ్చల్-మల్కాజ్‌గిరి కాకుండా **హనుమకొండ** (అథ్లెటిక్స్), **కరీంనగర్** (జూడో), "
     "**ఖమ్మం** (ఆర్చరీ), **మహబూబ్‌నగర్** (కబడ్డీ), **నిజామాబాద్** (టేబుల్ టెన్నిస్) జిల్లాల్లో పోటీలు జరుగుతాయి.",
     "📍 हैदराबाद, रंगारेड्डी और मेडचल-मलकाजगिरी के अलावा **हनमकोंडा** (एथलेटिक्स), **करीमनगर** (जूडो), "
     "**खम्मम** (तीरंदाजी), **महबूबनगर** (कबड्डी) और **निज़ामाबाद** (टेबल टेनिस) में प्रतियोगिताएँ होंगी।")
_add("sports_list", [("which sports", "what sports", "which games", "what games", "list of sports", "sports list",
                      "sports included", "sports are included", "all sports", "ఏ క్రీడలు", "ఏయే క్రీడలు", "క్రీడల జాబితా",
                      "कौन से खेल", "कौन-कौन से खेल", "खेलों की सूची")],
     "🏅 **Sports at KIYG 2026:** Basketball, Boxing, Wrestling, Thang-Ta, Gatka, Tennis, Rowing, Sailing, Cycling, "
     "Badminton, Volleyball, Softball, Hockey, Swimming, Gymnastics, Kho Kho, Shooting, Yogasana, Kalaripayattu, "
     "Football, Weightlifting, Fencing, Karra Samu, Mallakhamb, Athletics, Judo, Archery, Kabaddi and Table Tennis.\n\n"
     "27 competitive sports + 2 demonstration sports (Sailing, Karra Samu). Tap *Disciplines* for venue and dates.",
     "🏅 **KIYG 2026 క్రీడలు:** బాస్కెట్‌బాల్, బాక్సింగ్, రెజ్లింగ్, థాంగ్-టా, గట్కా, టెన్నిస్, రోయింగ్, సెయిలింగ్, సైక్లింగ్, "
     "బ్యాడ్మింటన్, వాలీబాల్, సాఫ్ట్‌బాల్, హాకీ, స్విమ్మింగ్, జిమ్నాస్టిక్స్, ఖో-ఖో, షూటింగ్, యోగాసనం, కలరిపయట్టు, "
     "ఫుట్‌బాల్, వెయిట్‌లిఫ్టింగ్, ఫెన్సింగ్, కర్ర సాము, మల్లఖంబ్, అథ్లెటిక్స్, జూడో, ఆర్చరీ, కబడ్డీ, టేబుల్ టెన్నిస్.\n\n"
     "27 పోటీ క్రీడలు + 2 ప్రదర్శన క్రీడలు (సెయిలింగ్, కర్ర సాము). వేదిక, తేదీల కోసం *క్రీడా విభాగాలు* నొక్కండి.",
     "🏅 **KIYG 2026 के खेल:** बास्केटबॉल, मुक्केबाजी, कुश्ती, थांग-ता, गतका, टेनिस, रोइंग, सेलिंग, साइकिलिंग, "
     "बैडमिंटन, वॉलीबॉल, सॉफ्टबॉल, हॉकी, तैराकी, जिम्नास्टिक्स, खो-खो, निशानेबाजी, योगासन, कलारीपयट्टू, "
     "फुटबॉल, भारोत्तोलन, फेंसिंग, कर्रा सामु, मल्लखंब, एथलेटिक्स, जूडो, तीरंदाजी, कबड्डी और टेबल टेनिस।\n\n"
     "27 प्रतिस्पर्धी खेल + 2 प्रदर्शन खेल (सेलिंग, कर्रा सामु)। स्थान और तारीखों के लिए *खेल विधाएं* दबाएँ।",
     more="ki_2")
_add("venue_count", [VENUE_WORD, HOW_MANY],
     "🏟️ There are **20 competition venues** across 8 districts:\n"
     "• Hyderabad – 6 · Rangareddy – 8 · Medchal-Malkajgiri – 1\n"
     "• Hanumakonda, Karimnagar, Khammam, Mahabubnagar, Nizamabad – 1 each",
     "🏟️ 8 జిల్లాల్లో **20 పోటీ వేదికలు** ఉన్నాయి:\n"
     "• హైదరాబాద్ – 6 · రంగారెడ్డి – 8 · మేడ్చల్-మల్కాజ్‌గిరి – 1\n"
     "• హనుమకొండ, కరీంనగర్, ఖమ్మం, మహబూబ్‌నగర్, నిజామాబాద్ – ఒక్కొక్కటి 1",
     "🏟️ 8 जिलों में **20 प्रतियोगिता स्थल** हैं:\n"
     "• हैदराबाद – 6 · रंगारेड्डी – 8 · मेडचल-मलकाजगिरी – 1\n"
     "• हनमकोंडा, करीमनगर, खम्मम, महबूबनगर, निज़ामाबाद – 1-1")
_add("district", [("district", "జిల్లా", "జిల్లాల", "जिला", "जिले", "ज़िला", "ज़िले")],
     "📍 **8 host districts:** Hyderabad, Rangareddy, Medchal-Malkajgiri, Hanumakonda, Karimnagar, Khammam, "
     "Mahabubnagar and Nizamabad.\nCompetitions are not only in Hyderabad – they are spread across these districts.",
     "📍 **8 ఆతిథ్య జిల్లాలు:** హైదరాబాద్, రంగారెడ్డి, మేడ్చల్-మల్కాజ్‌గిరి, హనుమకొండ, కరీంనగర్, ఖమ్మం, "
     "మహబూబ్‌నగర్, నిజామాబాద్.\nపోటీలు హైదరాబాద్‌లో మాత్రమే కాదు – ఈ జిల్లాలన్నింటిలో జరుగుతాయి.",
     "📍 **8 मेज़बान जिले:** हैदराबाद, रंगारेड्डी, मेडचल-मलकाजगिरी, हनमकोंडा, करीमनगर, खम्मम, "
     "महबूबनगर और निज़ामाबाद।\nप्रतियोगिताएँ केवल हैदराबाद में नहीं, इन सभी जिलों में होंगी।")
_add("only_hyd", [("only in hyderabad", "only hyderabad", "హైదరాబాద్‌లో మాత్రమే", "केवल हैदराबाद", "सिर्फ हैदराबाद")],
     "No. Competitions are held across **8 host districts** in Telangana: Hyderabad, Rangareddy, Medchal-Malkajgiri, "
     "Hanumakonda, Karimnagar, Khammam, Mahabubnagar and Nizamabad.",
     "కాదు. పోటీలు తెలంగాణలోని **8 ఆతిథ్య జిల్లాల్లో** జరుగుతాయి: హైదరాబాద్, రంగారెడ్డి, మేడ్చల్-మల్కాజ్‌గిరి, "
     "హనుమకొండ, కరీంనగర్, ఖమ్మం, మహబూబ్‌నగర్, నిజామాబాద్.",
     "नहीं। प्रतियोगिताएँ तेलंगाना के **8 मेज़बान जिलों** में होंगी: हैदराबाद, रंगारेड्डी, मेडचल-मलकाजगिरी, "
     "हनमकोंडा, करीमनगर, खम्मम, महबूबनगर और निज़ामाबाद।")
_add("athletes", [("athlete", "player", "participant", "క్రీడాకారు", "అథ్లెట్", "ఆటగాళ్ల", "खिलाड़ी", "एथलीट", "प्रतिभागी"), HOW_MANY],
     "🏃 More than **7,000 young athletes** are expected to participate.",
     "🏃 **7,000 మందికి పైగా యువ క్రీడాకారులు** పాల్గొంటారని అంచనా.",
     "🏃 **7,000 से अधिक युवा खिलाड़ियों** के भाग लेने की उम्मीद है।")
_add("disc_count", [SPORT_WORD, HOW_MANY],
     "🏅 **29 disciplines** in total: **27 competitive sports** and **2 demonstration sports** (Sailing and Karra Samu).",
     "🏅 మొత్తం **29 క్రీడా విభాగాలు**: **27 పోటీ క్రీడలు** మరియు **2 ప్రదర్శన క్రీడలు** (సెయిలింగ్, కర్ర సాము).",
     "🏅 कुल **29 खेल विधाएं**: **27 प्रतिस्पर्धी खेल** और **2 प्रदर्शन खेल** (सेलिंग और कर्रा सामु)।")
_add("days_count", [("how many days", "duration", "how long", "ఎన్ని రోజులు", "ఎంత కాలం", "వ్యవధి", "कितने दिन", "अवधि", "कब तक")],
     "📅 KIYG 2026 runs from **11 to 22 December 2026** (12 days).",
     "📅 KIYG 2026 **11 నుండి 22 డిసెంబర్ 2026** వరకు (12 రోజులు) జరుగుతుంది.",
     "📅 KIYG 2026 **11 से 22 दिसंबर 2026** तक (12 दिन) चलेगा।")
_add("start", [START, WHEN + KHELO],
     "📅 KIYG 2026 starts on **11 December 2026**, with the Opening Ceremony at LB Stadium, Hyderabad.",
     "📅 KIYG 2026 **11 డిసెంబర్ 2026**న ప్రారంభమవుతుంది; ప్రారంభోత్సవం LB స్టేడియం, హైదరాబాద్‌లో.",
     "📅 KIYG 2026 **11 दिसंबर 2026** को शुरू होगा; उद्घाटन समारोह LB स्टेडियम, हैदराबाद में होगा।")
_add("end", [("end", "conclude", "finish", "over", "ముగుస్త", "ముగిస", "పూర్తవు", "समाप्त", "खत्म", "ख़त्म"), WHEN + KHELO],
     "📅 KIYG 2026 concludes on **22 December 2026**, with the Closing Ceremony at Gachibowli Stadium, Rangareddy.",
     "📅 KIYG 2026 **22 డిసెంబర్ 2026**న ముగుస్తుంది; ముగింపు వేడుక గచ్చిబౌలి స్టేడియం, రంగారెడ్డిలో.",
     "📅 KIYG 2026 **22 दिसंबर 2026** को समाप्त होगा; समापन समारोह गाचीबौली स्टेडियम, रंगारेड्डी में होगा।")
_add("edition", [("edition", "ఎడిషన్", "ఎన్నవ", "संस्करण")],
     "This is the **8th edition** of the Khelo India Youth Games.",
     "ఇది ఖేలో ఇండియా యూత్ గేమ్స్ **8వ ఎడిషన్**.",
     "यह खेलो इंडिया यूथ गेम्स का **8वां संस्करण** है।")
_add("tagline", [("tagline", "tag line", "slogan", "motto", "theme", "ట్యాగ్‌లైన్", "నినాదం", "टैगलाइन", "नारा", "स्लोगन")],
     "The official tagline of KIYG 2026 is **\"Khel Ka Junoon, Telangana Ki Jaan Aur Pehchaan\"**.",
     "KIYG 2026 అధికారిక ట్యాగ్‌లైన్ **\"ఖేల్ కా జునూన్, తెలంగాణ కీ జాన్ ఔర్ పెహచాన్\"** (Khel Ka Junoon, Telangana Ki Jaan Aur Pehchaan).",
     "KIYG 2026 की आधिकारिक टैगलाइन **\"खेल का जुनून, तेलंगाना की जान और पहचान\"** है।")
_add("objective", [("objective", "aim", "purpose", "goal", "why is", "లక్ష్య", "ఉద్దేశ", "उद्देश्य", "लक्ष्य", "मकसद")],
     "🎯 The main objective of KIYG 2026 is to **identify, encourage and promote young sporting talent** across India.",
     "🎯 దేశవ్యాప్తంగా **యువ క్రీడా ప్రతిభను గుర్తించడం, ప్రోత్సహించడం మరియు ముందుకు తీసుకెళ్లడం** KIYG 2026 ప్రధాన లక్ష్యం.",
     "🎯 KIYG 2026 का मुख्य उद्देश्य देश भर में **युवा खेल प्रतिभाओं की पहचान करना, उन्हें प्रोत्साहित करना और बढ़ावा देना** है।")
_add("special", [("special", "significance", "importance", "why telangana", "ప్రత్యేకత", "ప్రాముఖ్యత", "विशेष", "खास", "महत्व")],
     "Hosting KIYG lets Telangana **showcase its sporting infrastructure, culture and hospitality** to the nation.",
     "KIYG ఆతిథ్యం ద్వారా తెలంగాణ తన **క్రీడా మౌలిక సదుపాయాలు, సంస్కృతి మరియు ఆతిథ్యాన్ని** దేశానికి చూపించే అవకాశం.",
     "KIYG की मेज़बानी से तेलंगाना को देश के सामने अपनी **खेल अवसंरचना, संस्कृति और आतिथ्य** दिखाने का अवसर मिलता है।")
_add("national", [("national", "other state", "states", "union territor", "all over india", "జాతీయ", "ఇతర రాష్ట్ర", "రాష్ట్రాల", "राष्ट्रीय", "अन्य राज्य", "राज्यों")],
     "Yes. KIYG is a **national-level youth sporting competition**. Athletes representing **States and Union "
     "Territories across India** are expected to participate.",
     "అవును. KIYG **జాతీయ స్థాయి యువ క్రీడా పోటీ**. **దేశంలోని రాష్ట్రాలు, కేంద్రపాలిత ప్రాంతాల** క్రీడాకారులు పాల్గొంటారు.",
     "हाँ। KIYG एक **राष्ट्रीय स्तर की युवा खेल प्रतियोगिता** है। **देश भर के राज्यों और केंद्र शासित प्रदेशों** के "
     "खिलाड़ी भाग लेंगे।")
_add("organiser", [("organis", "organiz", "host", "conduct", "coordinat", "responsible", "నిర్వహ", "ఆతిథ్య", "ఆతిథ్యం",
                    "आयोजन", "आयोजक", "मेज़बान", "मेजबान", "समन्वय")],
     "🏛️ KIYG 2026 is hosted by the **Government of Telangana**, and the **Sports Authority of Telangana (SATG)** "
     "coordinates the event.",
     "🏛️ KIYG 2026కు **తెలంగాణ ప్రభుత్వం** ఆతిథ్యం ఇస్తోంది; **స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ (SATG)** ఈవెంట్‌ను సమన్వయం చేస్తుంది.",
     "🏛️ KIYG 2026 की मेज़बानी **तेलंगाना सरकार** कर रही है और **स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना (SATG)** आयोजन का "
     "समन्वय कर रहा है।")
_add("where", [WHERE, KHELO + ("event", "held", "ఈవెంట్", "జరుగు", "आयोजन", "होगा", "होंगे")],
     "📍 KIYG 2026 will be held in **Telangana**, across **20 competition venues in 8 districts**: Hyderabad, "
     "Rangareddy, Medchal-Malkajgiri, Hanumakonda, Karimnagar, Khammam, Mahabubnagar and Nizamabad.",
     "📍 KIYG 2026 **తెలంగాణలో**, **8 జిల్లాల్లోని 20 పోటీ వేదికల్లో** జరుగుతుంది: హైదరాబాద్, రంగారెడ్డి, "
     "మేడ్చల్-మల్కాజ్‌గిరి, హనుమకొండ, కరీంనగర్, ఖమ్మం, మహబూబ్‌నగర్, నిజామాబాద్.",
     "📍 KIYG 2026 **तेलंगाना** में **8 जिलों के 20 प्रतियोगिता स्थलों** पर होगा: हैदराबाद, रंगारेड्डी, "
     "मेडचल-मलकाजगिरी, हनमकोंडा, करीमनगर, खम्मम, महबूबनगर और निज़ामाबाद।")
_add("satg", [SATG],
     "SATG is the **Sports Authority of Telangana Government**. For KIYG 2026 it coordinates sports arrangements, "
     "infrastructure, athlete preparation, venue readiness and event activities in Telangana.\n"
     "👤 Chairman: Sri Shiva Sena Reddy · Vice-Chairperson & MD: Dr. A. Sonibala Devi, IFS",
     "SATG అంటే **Sports Authority of Telangana Government**. KIYG 2026 కోసం ఇది తెలంగాణలో క్రీడా ఏర్పాట్లు, మౌలిక సదుపాయాలు, "
     "క్రీడాకారుల సన్నద్ధత, వేదికల సిద్ధత మరియు ఈవెంట్ కార్యకలాపాలను సమన్వయం చేస్తుంది.\n"
     "👤 ఛైర్మన్: శ్రీ శివసేన రెడ్డి · వైస్-ఛైర్‌పర్సన్ & MD: డా. ఎ. సోనీబాల దేవి, IFS",
     "SATG यानी **Sports Authority of Telangana Government**। KIYG 2026 के लिए यह तेलंगाना में खेल व्यवस्थाओं, बुनियादी ढांचे, "
     "खिलाड़ियों की तैयारी, स्थलों की तैयारी और आयोजन गतिविधियों का समन्वय करता है।\n"
     "👤 अध्यक्ष: श्री शिवसेना रेड्डी · उपाध्यक्ष एवं MD: डॉ. ए. सोनीबाला देवी, IFS")
_add("about", [("what is", "what's", "whats", "about", "tell me", "explain", "information", "details", "info",
                "గురించి", "ఏమిటి", "అంటే", "వివరాలు", "क्या है", "बारे में", "जानकारी"), KHELO],
     "🏅 **Khelo India Youth Games 2026** is the **8th edition** of the Khelo India Youth Games, hosted by the "
     "**Government of Telangana** and coordinated by the **Sports Authority of Telangana (SATG)**.\n\n"
     "📅 11–22 December 2026\n🏃 7,000+ young athletes\n🏅 27 competitive sports + 2 demonstration sports\n"
     "🏟️ 20 venues across 8 districts\n🦚 Mascot: Neelamani",
     "🏅 **ఖేలో ఇండియా యూత్ గేమ్స్ 2026** ఖేలో ఇండియా యూత్ గేమ్స్ **8వ ఎడిషన్**; **తెలంగాణ ప్రభుత్వం** ఆతిథ్యం ఇస్తోంది, "
     "**స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ (SATG)** సమన్వయం చేస్తోంది.\n\n"
     "📅 11–22 డిసెంబర్ 2026\n🏃 7,000+ యువ క్రీడాకారులు\n🏅 27 పోటీ క్రీడలు + 2 ప్రదర్శన క్రీడలు\n"
     "🏟️ 8 జిల్లాల్లో 20 వేదికలు\n🦚 మస్కట్: నీలమణి",
     "🏅 **खेलो इंडिया यूथ गेम्स 2026** खेलो इंडिया यूथ गेम्स का **8वां संस्करण** है, जिसकी मेज़बानी **तेलंगाना सरकार** "
     "कर रही है और समन्वय **स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना (SATG)** कर रहा है।\n\n"
     "📅 11–22 दिसंबर 2026\n🏃 7,000+ युवा खिलाड़ी\n🏅 27 प्रतिस्पर्धी खेल + 2 प्रदर्शन खेल\n"
     "🏟️ 8 जिलों में 20 स्थल\n🦚 शुभंकर: नीलमणि", generic=True)


# Counting questions ("how many ...") are checked first, so words like "participate" or
# "districts" inside them don't pick a different answer.
_FIRST = ("longest", "sports_list", "other_districts", "venues_hyd", "venues_rr", "venues_mm", "days_count", "athletes", "venue_count", "district", "only_hyd", "disc_count", "national")
FAQ.sort(key=lambda e: 0 if e[0] in _FIRST else 1)  # stable: keeps the order within each part
FAQ.sort(key=lambda e: _FIRST.index(e[0]) if e[0] in _FIRST else len(_FIRST))

# ---------------------------------------------------------------- matching
def _norm(text: str) -> str:
    t = (text or "").lower().replace("’", "'").replace("–", "-")
    return " " + re.sub(r"\s+", " ", t).strip() + " "


def _hit(kw: str, q: str) -> bool:
    if kw.isascii():
        # English: match at the start of a word ("organis" -> "organising")
        return re.search(r"(?<![a-z0-9])" + re.escape(kw), q) is not None
    return kw in q


def find_faq(query: str, has_sport: bool = False, has_menu_intent: bool = False):
    """First FAQ entry (in list order) whose keyword groups all match the question, or None.

    has_sport: the question names a sport (those are answered by the sport card instead,
               unless the entry is marked sport_ok).
    has_menu_intent: the question asks for a whole list (schedule / venues / disciplines);
               entries marked generic then step aside so the list menu is shown.
    """
    q = _norm(query)
    for entry in FAQ:
        fid, groups, answers, opts = entry
        if has_sport and not opts.get("sport_ok"):
            continue
        if has_menu_intent and opts.get("generic"):
            continue
        if all(any(_hit(k, q) for k in g) for g in groups):
            return entry
    return None


def faq_answer(query: str, lang_index: int, has_sport: bool = False, has_menu_intent: bool = False):
    entry = find_faq(query, has_sport, has_menu_intent)
    if not entry:
        return None
    return entry[2][lang_index]


def faq_more(query: str, has_sport: bool = False, has_menu_intent: bool = False):
    """Button value to show with the answer (e.g. "ki_2" = Disciplines), or None."""
    entry = find_faq(query, has_sport, has_menu_intent)
    return entry[3].get("more") if entry else None


# ---------------------------------------------------------------- RAG knowledge file
# Example question per entry (headings in the RAG knowledge file)
QUESTIONS = {
    "opening": "When and where is the KIYG 2026 opening ceremony?",
    "closing": "When and where is the KIYG 2026 closing ceremony?",
    "ceremonies": "What are the KIYG 2026 ceremonies?",
    "m_colour": "What are the colours of Neelamani, the KIYG mascot?",
    "m_crest": "What does Neelamani's crest symbolise?",
    "m_eyes": "What do Neelamani's eyes represent?",
    "m_beak": "What does Neelamani's beak signify?",
    "m_feather": "What do Neelamani's blue and turquoise feathers represent?",
    "m_qualities": "What are the four defining qualities of Neelamani?",
    "m_why": "Why was Neelamani selected as the mascot?",
    "m_message": "What message does Neelamani convey to young athletes?",
    "unveil": "Who unveiled the KIYG 2026 logo and mascot?",
    "m_represent": "What does Neelamani represent?",
    "mascot": "What is the name of the KIYG 2026 mascot?",
    "union_minister": "Who is the Union Minister for Youth Affairs and Sports?",
    "sports_minister": "Who is the Sports and Youth Services Minister of Telangana?",
    "chief_minister": "Who is the Chief Minister of Telangana?",
    "special_cs": "Who is the Special Chief Secretary associated with the Sports Department?",
    "chief_secretary": "Who is the Chief Secretary of Telangana?",
    "advisor": "Who is the Government Sports Affairs Advisor in the KIYG preparations?",
    "vice_role": "What is the role of the SATG Vice-Chairperson and Managing Director?",
    "chair_role": "What is the responsibility of the SATG Chairman?",
    "vice": "Who is the Vice-Chairperson and Managing Director of SATG?",
    "chair": "Who is the Chairman of SATG?",
    "satg_full": "What is the full form of SATG?",
    "associations": "Does SATG coordinate with sports associations?",
    "technical": "Who is responsible for technical sports coordination?",
    "venue_arr": "Who handles venue-level arrangements?",
    "satg_role": "What is the role of SATG in KIYG 2026?",
    "harassment": "What should an athlete do if they face harassment or safety concerns? How to report complaints?",
    "emergency": "What should visitors do in an emergency?",
    "committee": "Is there a safeguarding committee?",
    "safety": "Are athlete safety measures being introduced? Will safeguarding officers be at venues?",
    "parents": "Where can parents obtain athlete-related information?",
    "contact": "Who should athletes contact for event-related assistance?",
    "softball_debut": "Is Softball included in KIYG 2026?",
    "karrasamu": "What is Karra Samu at KIYG 2026?",
    "sailing": "Is Sailing part of KIYG 2026?",
    "demo": "Which are the demonstration sports? What are demonstration sports?",
    "cricket": "Is cricket included in KIYG 2026?",
    "traditional": "Are traditional Indian sports included?",
    "longest": "Which sport has the longest competition duration?",
    "seven_day": "Which sport has a 7-day competition?",
    "final_day": "Which competitions take place on the final day?",
    "multi_sport": "Can an athlete participate in multiple sports?",
    "medals": "Will medals be awarded?",
    "rules": "Who decides the competition rules?",
    "selection": "How are athletes selected?",
    "register": "How can I register as an athlete?",
    "eligibility": "Who can participate in KIYG 2026?",
    "ticket": "Are tickets available for KIYG 2026?",
    "accommodation": "Is accommodation provided for athletes?",
    "timings": "What are the timings of the competitions?",
    "website": "What is the official website for KIYG 2026?",
    "visit": "Can I visit the competition venues?",
    "venues_hyd": "How many venues are in Hyderabad?",
    "venues_rr": "How many venues are in Rangareddy?",
    "venues_mm": "How many venues are in Medchal-Malkajgiri?",
    "other_districts": "Which other districts are hosting competitions?",
    "sports_list": "Which sports are included in KIYG 2026?",
    "venue_count": "How many competition venues are there? How many venues are in each district?",
    "district": "Which districts are hosting KIYG 2026?",
    "only_hyd": "Will competitions take place only in Hyderabad?",
    "athletes": "How many athletes are expected to participate?",
    "disc_count": "How many sports disciplines are included?",
    "days_count": "What is the duration of KIYG 2026?",
    "start": "When will KIYG 2026 start?",
    "end": "When will KIYG 2026 end?",
    "edition": "Which edition of Khelo India Youth Games is this?",
    "tagline": "What is the official tagline of KIYG 2026?",
    "objective": "What is the main objective of KIYG 2026?",
    "special": "What is special about Telangana hosting KIYG?",
    "national": "Is KIYG a national-level event? Will athletes from other states participate?",
    "organiser": "Who is hosting and organising KIYG 2026?",
    "where": "Where will KIYG 2026 be held?",
    "satg": "What is SATG?",
    "about": "What is Khelo India Youth Games 2026?",
}

def as_markdown() -> str:
    """English Q&A text for RAG ingestion (data/mdFiles/KIYG_2026_FAQ.md)."""
    lines = ["# Khelo India Youth Games 2026 (KIYG 2026, 8th Edition, Telangana) - FAQ", "",
             "Source: Sports Authority of Telangana (SATG) event poster and official announcements (5 December 2026).", ""]
    for fid, groups, answers, opts in FAQ:
        lines += [f"## {QUESTIONS.get(fid, fid)}", answers[0].replace("**", ""), ""]
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    for q in sys.argv[1:]:
        e = find_faq(q)
        print(q, "->", e[0] if e else None)
