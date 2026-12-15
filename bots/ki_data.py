"""Khelo India Youth Games 2026 (8th Edition, Telangana) - chatbot data.

Source: Sports Authority of Telangana posters (venues + competition schedule).
Everything the "Your Khelo Telangana Sports Mithra" bot shows, in English,
Telugu and Hindi. rag/translations.py merges KI_TRANSLATIONS into
MENU_TRANSLATIONS, so to change the data, edit only this file and restart.
"""

import datetime as _dt
from urllib.parse import quote_plus as _q

LANGS = ("en", "te", "hi")
YEAR, MONTH = 2026, 12

DISTRICTS = {
    "hyd":  ("Hyderabad", "హైదరాబాద్", "हैदराबाद"),
    "rr":   ("Rangareddy", "రంగారెడ్డి", "रंगारेड्डी"),
    "mm":   ("Medchal-Malkajgiri", "మేడ్చల్-మల్కాజ్‌గిరి", "मेडचल-मलकाजगिरी"),
    "hnk":  ("Hanumakonda", "హనుమకొండ", "हनमकोंडा"),
    "knr":  ("Karimnagar", "కరీంనగర్", "करीमनगर"),
    "kmm":  ("Khammam", "ఖమ్మం", "खम्मम"),
    "mbnr": ("Mahabubnagar", "మహబూబ్‌నగర్", "महबूबनगर"),
    "nzb":  ("Nizamabad", "నిజామాబాద్", "निज़ामाबाद"),
}
MAIN_DISTRICTS = ("hyd", "rr", "mm")

SPORTS = {
    "archery":       ("Archery", "ఆర్చరీ", "तीरंदाजी"),
    "athletics":     ("Athletics", "అథ్లెటిక్స్", "एथलेटिक्स"),
    "badminton":     ("Badminton", "బ్యాడ్మింటన్", "बैडमिंटन"),
    "basketball":    ("Basketball", "బాస్కెట్‌బాల్", "बास्केटबॉल"),
    "boxing":        ("Boxing", "బాక్సింగ్", "मुक्केबाजी"),
    "cycling":       ("Cycling", "సైక్లింగ్", "साइकिलिंग"),
    "fencing":       ("Fencing", "ఫెన్సింగ్", "फेंसिंग"),
    "football":      ("Football", "ఫుట్‌బాల్", "फुटबॉल"),
    "gatka":         ("Gatka", "గట్కా", "गतका"),
    "gymnastics":    ("Gymnastics", "జిమ్నాస్టిక్స్", "जिम्नास्टिक्स"),
    "hockey":        ("Hockey", "హాకీ", "हॉकी"),
    "judo":          ("Judo", "జూడో", "जूडो"),
    "kabaddi":       ("Kabaddi", "కబడ్డీ", "कबड्डी"),
    "kalaripayattu": ("Kalaripayattu", "కలరిపయట్టు", "कलारीपयट्टू"),
    "khokho":        ("Kho Kho", "ఖో-ఖో", "खो-खो"),
    "mallakhamb":    ("Mallakhamb", "మల్లఖంబ్", "मल्लखंब"),
    "rowing":        ("Rowing", "రోయింగ్", "रोइंग"),
    "shooting":      ("Shooting", "షూటింగ్", "निशानेबाजी"),
    "softball":      ("Softball", "సాఫ్ట్‌బాల్", "सॉफ्टबॉल"),
    "swimming":      ("Swimming", "స్విమ్మింగ్", "तैराकी"),
    "tabletennis":   ("Table Tennis", "టేబుల్ టెన్నిస్", "टेबल टेनिस"),
    "tennis":        ("Tennis", "టెన్నిస్", "टेनिस"),
    "thangta":       ("Thang-Ta", "థాంగ్-టా", "थांग-ता"),
    "volleyball":    ("Volleyball", "వాలీబాల్", "वॉलीबॉल"),
    "weightlifting": ("Weightlifting", "వెయిట్‌లిఫ్టింగ్", "भारोत्तोलन"),
    "wrestling":     ("Wrestling", "రెజ్లింగ్", "कुश्ती"),
    "yogasana":      ("Yogasana", "యోగాసనం", "योगासन"),
}

# (number, district, venue, sports, km from Hyderabad or None)
VENUES = [
    (1,  "hyd",  "KVBR Stadium, Yousufguda", ["basketball", "judo"], None),
    (2,  "hyd",  "RRC Indoor Stadium, Secunderabad", ["boxing", "wrestling"], None),
    (3,  "hyd",  "LB Indoor Stadium, Basheerbagh", ["gatka", "thangta"], None),
    (4,  "hyd",  "Tennis Complex, LB Stadium", ["tennis"], None),
    (5,  "hyd",  "Water Sports Facility, Hussain Sagar", ["rowing"], None),
    (6,  "hyd",  "OU Velodrome (track) & Tukuguda ORR (road)", ["cycling"], None),
    (7,  "rr",   "Gachibowli Indoor Stadium", ["badminton", "volleyball"], None),
    (8,  "rr",   "Gachibowli Main Stadium", ["softball"], None),
    (9,  "rr",   "Gachibowli Hockey Stadium", ["hockey"], None),
    (10, "rr",   "Gachibowli Aquatic Complex", ["swimming"], None),
    (11, "rr",   "Saroornagar Indoor Stadium", ["gymnastics", "khokho"], None),
    (12, "rr",   "SATG Shooting Range, HCU", ["shooting"], None),
    (13, "rr",   "PJR Indoor Stadium, Chandanagar", ["kalaripayattu", "yogasana"], None),
    (14, "rr",   "Sreenidhi Deccan Football Club", ["football"], None),
    (15, "mm",   "TGSS, Hakimpet", ["mallakhamb", "weightlifting", "fencing"], None),
    (16, "hnk",  "JN Stadium", ["athletics"], 135),
    (17, "knr",  "Ambedkar Indoor Stadium", [], 150),   # no games: Judo moved to KVBR Stadium (Prathap, 13 Dec)
    (18, "kmm",  "Sardar Patel Stadium", ["archery"], 180),
    (19, "mbnr", "Indoor Stadium", ["kabaddi"], 90),
    (20, "nzb",  "Navya Bharati Global School", ["tabletennis"], 150),
]

# Venue names shown in Telugu / Hindi (English names above are used for search and Google Maps)
VENUE_NAMES = {
    1: ("KVBR స్టేడియం, యూసుఫ్‌గూడ", "KVBR स्टेडियम, यूसुफगुडा"),
    2: ("RRC ఇండోర్ స్టేడియం, సికింద్రాబాద్", "RRC इंडोर स्टेडियम, सिकंदराबाद"),
    3: ("LB ఇండోర్ స్టేడియం, బషీర్‌బాగ్", "LB इंडोर स्टेडियम, बशीरबाग"),
    4: ("టెన్నిస్ కాంప్లెక్స్, LB స్టేడియం", "टेनिस कॉम्प्लेक्स, LB स्टेडियम"),
    5: ("వాటర్ స్పోర్ట్స్ ఫెసిలిటీ, హుస్సేన్ సాగర్", "वॉटर स्पोर्ट्स फैसिलिटी, हुसैन सागर"),
    6: ("OU వెలోడ్రోమ్ (ట్రాక్) & తుక్కుగూడ ORR (రోడ్)", "OU वेलोड्रोम (ट्रैक) और तुक्कुगुडा ORR (रोड)"),
    7: ("గచ్చిబౌలి ఇండోర్ స్టేడియం", "गाचीबौली इंडोर स्टेडियम"),
    8: ("గచ్చిబౌలి మెయిన్ స్టేడియం", "गाचीबौली मुख्य स्टेडियम"),
    9: ("గచ్చిబౌలి హాకీ స్టేడియం", "गाचीबौली हॉकी स्टेडियम"),
    10: ("గచ్చిబౌలి ఆక్వాటిక్ కాంప్లెక్స్", "गाचीबौली एक्वाटिक कॉम्प्लेक्स"),
    11: ("సరూర్‌నగర్ ఇండోర్ స్టేడియం", "सरूरनगर इंडोर स्टेडियम"),
    12: ("SATG షూటింగ్ రేంజ్, HCU", "SATG शूटिंग रेंज, HCU"),
    13: ("PJR ఇండోర్ స్టేడియం, చందానగర్", "PJR इंडोर स्टेडियम, चंदानगर"),
    14: ("శ్రీనిధి డెక్కన్ ఫుట్‌బాల్ క్లబ్", "श्रीनिधि डेक्कन फुटबॉल क्लब"),
    15: ("TGSS, హకీంపేట్", "TGSS, हकीमपेट"),
    16: ("JN స్టేడియం", "JN स्टेडियम"),
    17: ("అంబేద్కర్ ఇండోర్ స్టేడియం", "अंबेडकर इंडोर स्टेडियम"),
    18: ("సర్దార్ పటేల్ స్టేడియం", "सरदार पटेल स्टेडियम"),
    19: ("ఇండోర్ స్టేడియం", "इंडोर स्टेडियम"),
    20: ("నవ్య భారతి గ్లోబల్ స్కూల్", "नव्य भारती ग्लोबल स्कूल"),
}


def _vn(num, i):
    """Venue name in the chosen language (0 = English, 1 = Telugu, 2 = Hindi)."""
    for n, d, venue, sports, km in VENUES:
        if n == num:
            return venue if i == 0 else VENUE_NAMES.get(n, (venue, venue))[i - 1]
    return ""


# What to search on Google Maps for each venue (edit here if a pin is wrong)
MAPQ = {
    1: "KVBR Indoor Stadium, Yousufguda, Hyderabad",
    2: "RRC Indoor Stadium, Secunderabad",
    3: "LB Stadium, Basheerbagh, Hyderabad",
    4: "Tennis Complex, LB Stadium, Hyderabad",
    5: "Hussain Sagar, Hyderabad",
    6: "Osmania University Velodrome, Hyderabad",
    7: "Gachibowli Indoor Stadium, Hyderabad",
    8: "GMC Balayogi Athletic Stadium, Gachibowli, Hyderabad",
    9: "Gachibowli Hockey Stadium, Hyderabad",
    10: "Gachibowli Aquatic Complex, Hyderabad",
    11: "Saroornagar Indoor Stadium, Hyderabad",
    12: "Shooting Range, University of Hyderabad, Gachibowli",
    13: "PJR Indoor Stadium, Chandanagar, Hyderabad",
    14: "Sreenidhi Deccan Football Club, Hyderabad",
    15: "Telangana Sports School, Hakimpet",
    16: "JNS Stadium, Hanumakonda",
    17: "Ambedkar Stadium, Karimnagar",
    18: "Sardar Patel Stadium, Khammam",
    19: "Indoor Stadium, Mahabubnagar",
    20: "Navya Bharati Global School, Nizamabad",
}

# Exact map pins (latitude, longitude) where known; these win over the MAPQ name search.
MAP_PINS = {
    18: (17.2528868, 80.1616117),   # Sardar Patel Stadium, Khammam (pin from Prathap)
}

# Competition schedule (December 2026): sport -> [(first day, last day, part)]
SCHEDULE = {
    "basketball":    [(11, 16, None)],
    "boxing":        [(12, 16, None)],
    "wrestling":     [(19, 22, None)],
    "thangta":       [(13, 15, None)],
    "gatka":         [(19, 21, None)],
    "tennis":        [(17, 21, None)],
    "rowing":        [(12, 16, None)],
    "cycling":       [(11, 13, "track"), (21, 22, "road")],
    "badminton":     [(12, 15, None)],
    "volleyball":    [(18, 22, None)],
    "softball":      [(17, 21, None)],
    "hockey":        [(12, 18, None)],
    "swimming":      [(12, 16, None)],
    "gymnastics":    [(11, 15, None)],
    "khokho":        [(18, 22, None)],
    "shooting":      [(16, 21, None)],
    "yogasana":      [(12, 15, None)],
    "kalaripayattu": [(19, 21, None)],
    "football":      [(12, 21, None)],
    "weightlifting": [(12, 16, None)],
    "fencing":       [(11, 15, None)],
    "mallakhamb":    [(19, 22, None)],
    "athletics":     [(18, 21, None)],
    "judo":          [(17, 20, None)],
    "archery":       [(17, 20, None)],
    "kabaddi":       [(17, 21, None)],
    "tabletennis":   [(13, 17, None)],
}

TITLE = ("Khelo Telangana", "ఖేలో తెలంగాణ", "खेलो तेलंगाना")
SUBTITLE = ("8th Edition | 11-22 December 2026", "8వ ఎడిషన్ | 11-22 డిసెంబర్ 2026", "8वां संस्करण | 11-22 दिसंबर 2026")

BOT_NAME = ("Your Khelo Telangana Sports Mithra",
            "మీ ఖేలో తెలంగాణ స్పోర్ట్స్ మిత్ర",
            "आपका खेलो तेलंगाना स्पोर्ट्स मित्र")

L = {
    "head": ("Khelo India Youth Games 2026 (8th Edition)",
             "ఖేలో ఇండియా యూత్ గేమ్స్ 2026 (8వ ఎడిషన్)",
             "खेलो इंडिया यूथ गेम्स 2026 (8वां संस्करण)"),
    "venues": ("Venues (19)", "వేదికలు (19)", "स्थान (19)"),
    "disc": ("Disciplines (27)", "క్రీడా విభాగాలు (27)", "खेल विधाएं (27)"),
    "sched": ("Competition Schedule", "పోటీల షెడ్యూల్", "प्रतियोगिता कार्यक्रम"),
    "dates": ("📅 11–22 December 2026 · Telangana",
              "📅 11–22 డిసెంబర్ 2026 · తెలంగాణ",
              "📅 11–22 दिसंबर 2026 · तेलंगाना"),
    "opening": ("🎉 Opening Ceremony: 11 December 2026 · LB Stadium",
                "🎉 ప్రారంభోత్సవం: 11 డిసెంబర్ 2026 · LB స్టేడియం",
                "🎉 उद्घाटन समारोह: 11 दिसंबर 2026 · LB स्टेडियम"),
    "closing": ("🏁 Closing Ceremony: 22 December 2026 · Gachibowli Stadium",
                "🏁 ముగింపు వేడుక: 22 డిసెంబర్ 2026 · గచ్చిబౌలి స్టేడియం",
                "🏁 समापन समारोह: 22 दिसंबर 2026 · गाचीबौली स्टेडियम"),
    "other": ("Other host districts", "ఇతర ఆతిథ్య జిల్లాలు", "अन्य मेज़बान जिले"),
    "month": ("Dec", "డిసెంబర్", "दिसंबर"),
    "month_full": ("December", "డిసెంబర్", "दिसंबर"),
    "day": ("day", "రోజు", "दिन"),
    "days": ("days", "రోజులు", "दिन"),
    "track": ("Track", "ట్రాక్", "ट्रैक"),
    "road": ("Road", "రోడ్", "रोड"),
    "venue": ("Venue", "వేదిక", "स्थान"),
    "district": ("District", "జిల్లా", "जिला"),
    "starts": ("Starts", "ప్రారంభం", "शुरुआत"),
    "ends": ("Ends", "ముగింపు", "समाप्ति"),
    "dur": ("Duration", "వ్యవధి", "अवधि"),
    "wd": (("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"),
           ("సోమవారం", "మంగళవారం", "బుధవారం", "గురువారం", "శుక్రవారం", "శనివారం", "ఆదివారం"),
           ("सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार")),
    "km": ("{km} km from Hyderabad", "హైదరాబాద్ నుండి {km} కి.మీ", "हैदराबाद से {km} किमी"),
    "map": ("📍 Get directions (Google Maps)", "📍 దారి చూపించు (Google Maps)", "📍 रास्ता देखें (Google Maps)"),
    "hint": ("💡 Type a sport name (e.g. *Basketball*) to see its venue and schedule.",
             "💡 క్రీడ పేరు టైప్ చేయండి (ఉదా. *బాస్కెట్‌బాల్*) — వేదిక, షెడ్యూల్ కనిపిస్తాయి.",
             "💡 खेल का नाम टाइप करें (जैसे *बास्केटबॉल*) — स्थान और कार्यक्रम दिखेगा।"),
    "pick_venue": ("Select a venue to see its games and schedule:",
                   "ఆటలు, షెడ్యూల్ చూడటానికి వేదికను ఎంచుకోండి:",
                   "खेल और कार्यक्रम देखने के लिए स्थान चुनें:"),
    "games": ("Games & schedule", "ఆటలు & షెడ్యూల్", "खेल और कार्यक्रम"),
    "pick_disc": ("Select a discipline to see its venue and schedule:",
                  "వేదిక మరియు షెడ్యూల్ చూడటానికి ఒక క్రీడను ఎంచుకోండి:",
                  "स्थान और कार्यक्रम देखने के लिए एक खेल चुनें:"),
    "pick_day": ("Select a date to see the games on that day:",
                 "ఆ రోజు జరిగే పోటీలను చూడటానికి ఒక తేదీని ఎంచుకోండి:",
                 "उस दिन के खेल देखने के लिए एक तारीख चुनें:"),
    "on_day": ("Games on this day ({n})", "ఈ రోజు పోటీలు ({n})", "इस दिन के खेल ({n})"),
    "day_of": ("Day {x} of {y}", "{y} రోజుల్లో {x}వ రోజు", "{y} में से दिन {x}"),
    "back_dates": ("⬅️ Back to dates", "⬅️ తేదీలకు వెనక్కి", "⬅️ तारीखों पर वापस"),
    "back": ("⬅️ Back", "⬅️ వెనక్కి", "⬅️ वापस"),
    "back_hint": ("⬅️ Tap *Venues* again to pick another venue.",
                  "⬅️ మరో వేదిక కోసం మళ్లీ *వేదికలు* నొక్కండి.",
                  "⬅️ दूसरा स्थान चुनने के लिए फिर से *स्थान* दबाएँ।"),
    "choose": ("Which **{sport}** details do you want?",
               "మీకు ఏ **{sport}** వివరాలు కావాలి?",
               "आपको कौन-सी **{sport}** जानकारी चाहिए?"),
    "btn_ki": ("🏅 Khelo India 2026 – {sport}", "🏅 ఖేలో ఇండియా 2026 – {sport}", "🏅 खेलो इंडिया 2026 – {sport}"),
    "btn_rt": ("🏋️ Regular Trainee – {sport}", "🏋️ రెగ్యులర్ ట్రైనీ – {sport}", "🏋️ नियमित प्रशिक्षु – {sport}"),
    "rt_none": ("ℹ️ No Regular Trainee details found for **{sport}**. Try *Regular Trainee → Disciplines*.",
                "ℹ️ **{sport}** కోసం రెగ్యులర్ ట్రైనీ వివరాలు లేవు. *రెగ్యులర్ ట్రైనీ → క్రీడా శాఖలు* చూడండి.",
                "ℹ️ **{sport}** के लिए नियमित प्रशिक्षु जानकारी नहीं मिली। *नियमित प्रशिक्षु → खेल* देखें।"),
    "foot": ("ℹ️ Source: Sports Authority of Telangana. Check kheloindia.gov.in for updates.",
             "ℹ️ మూలం: స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ. తాజా సమాచారం కోసం kheloindia.gov.in చూడండి.",
             "ℹ️ स्रोत: स्पोर्ट्स अथॉरिटी ऑफ तेलंगाना। ताज़ा जानकारी के लिए kheloindia.gov.in देखें।"),
}


# ---------------------------------------------------------------- helpers
def _lang_index(lang):
    return {"en": 0, "english": 0, "te": 1, "telugu": 1, "hi": 2, "hindi": 2}.get((lang or "en").lower(), 0)


def _venue_of(sport):
    """(number, venue, district, km) of the venue where a sport is held."""
    for n, d, venue, sports, km in VENUES:
        if sport in sports:
            return n, venue, d, km
    return None, "", "", None


def _dates(sport, i):
    """Short form: '11–16 Dec (6 days)'."""
    parts = []
    for start, end, part in SCHEDULE[sport]:
        n = end - start + 1
        span = f"{start}–{end} {L['month'][i]}" if n > 1 else f"{start} {L['month'][i]}"
        span += f" ({n} {L['days'][i] if n > 1 else L['day'][i]})"
        parts.append(f"{L[part][i]}: {span}" if part else span)
    return ", ".join(parts)


def _full_date(day, i):
    """'Friday, 11 December 2026'."""
    wd = L["wd"][i][_dt.date(YEAR, MONTH, day).weekday()]
    return f"{wd}, {day} {L['month_full'][i]} {YEAR}"


def _maps_line(num, i):
    for n, d, venue, sports, km in VENUES:
        if n == num:
            if n in MAP_PINS:
                lat, lng = MAP_PINS[n]
                url = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lng}"
            else:
                q = MAPQ.get(n, f"{venue}, {DISTRICTS[d][0]}, Telangana")
                url = "https://www.google.com/maps/dir/?api=1&destination=" + _q(q, safe="")
            return f"[{L['map'][i]}]({url})"
    return ""


# ---------------------------------------------------------------- menu pages
# Main menu: (button value, label). "ki_4" stays Switch Bot so the Khelo website can keep hiding it.
MAIN_MENU_ITEMS = (
    ("ki_1", ("1. Venues", "1. వేదికలు", "1. स्थान")),
    ("ki_2", ("2. Disciplines", "2. క్రీడా విభాగాలు", "2. खेल विधाएं")),
    ("ki_3", ("3. Schedule", "3. షెడ్యూల్", "3. कार्यक्रम")),
    ("ki_fx", ("4. Fixtures", "4. ఫిక్స్చర్స్", "4. फिक्स्चर")),
    ("ki_mt", ("5. Medal Tally", "5. పతకాల పట్టిక", "5. पदक तालिका")),
    ("ki_help", ("6. Help & Language", "6. సహాయం & భాష", "6. सहायता और भाषा")),
    ("ki_4", ("7. Switch Bot", "7. బాట్ మార్చండి", "7. बॉट बदलें")),
)

# Single-bot mode (bots/registry.py SINGLE_BOT_ID): hide "Switch Bot" since there is nothing to switch to.
import os as _os
if _os.getenv("SINGLE_BOT_ID", "khelo_india").strip() == "khelo_india":
    MAIN_MENU_ITEMS = tuple(item for item in MAIN_MENU_ITEMS if item[0] != "ki_4")


def main_menu(i):
    ask = ("Please select an option:", "దయచేసి ఒక ఎంపికను ఎంచుకోండి:", "कृपया एक विकल्प चुनें:")[i]
    # Two bold lines with no gap; chatbot-Khelo.php / chatbot-cmcup.php center them as a header (any other page shows them bold)
    return {"text": f"**🏆 {TITLE[i]} 👋**\n**📅 {SUBTITLE[i]}**\n\n{ask}",
            "buttons": [{"name": names[i], "value": value} for value, names in MAIN_MENU_ITEMS]}


MENU_KI_HELP = "MENU_KI_HELP"
HELPLINE = "+91 80310 88800"   # KIYG customer care (no email is shown)
# Language buttons on the Help & Language menu: value -> language code
LANG_BUTTONS = (("ki_lang_en", "en", "English"), ("ki_lang_te", "te", "తెలుగు (Telugu)"), ("ki_lang_hi", "hi", "हिन्दी (Hindi)"))


def help_menu(i):
    """Help & Language: customer care number and one button per language."""
    text = (
        "🌐 **Help & Language**\n\n**Customer Care**\n📞 {tel}\n\n**Change Language** — choose below:",
        "🌐 **సహాయం & భాష**\n\n**కస్టమర్ కేర్**\n📞 {tel}\n\n**భాష మార్చండి** — క్రింద ఒకదాన్ని ఎంచుకోండి:",
        "🌐 **सहायता और भाषा**\n\n**कस्टमर केयर**\n📞 {tel}\n\n**भाषा बदलें** — नीचे चुनें:",
    )[i].format(tel=HELPLINE)
    buttons = [{"name": name, "value": value} for value, code, name in LANG_BUTTONS]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    return {"text": text, "buttons": buttons}


def venues_text(i):
    lines = [f"🏟️ **{L['head'][i]} – {L['venues'][i]}**", L["dates"][i], ""]
    for dkey in MAIN_DISTRICTS:
        lines.append(f"📍 **{DISTRICTS[dkey][i]}**")
        for n, d, venue, sports, km in VENUES:
            if d == dkey:
                lines.append(f"• {_vn(n, i)} – {', '.join(SPORTS[s][i] for s in sports)}")
        lines.append("")
    lines.append(f"📍 **{L['other'][i]}**")
    for n, d, venue, sports, km in VENUES:
        if d not in MAIN_DISTRICTS and sports:
            lines.append(f"• {DISTRICTS[d][i]} – {_vn(n, i)} – "
                         f"{', '.join(SPORTS[s][i] for s in sports)} ({km} km)")
    return "\n".join(lines)


def disciplines_text(i):
    lines = [f"🏅 **{L['head'][i]} – {L['disc'][i]}**", L["dates"][i], ""]
    for k in sorted(SPORTS, key=lambda s: SPORTS[s][0]):
        n, venue, d, km = _venue_of(k)
        lines.append(f"• **{SPORTS[k][i]}** – {_vn(n, i)}, {DISTRICTS[d][i]}")
    lines += ["", L["hint"][i]]
    return "\n".join(lines)


def schedule_text(i):
    """Competition schedule grouped by start day (11 Dec first), sports A-Z within a day."""
    lines = [f"📅 **{L['head'][i]} – {L['sched'][i]}**", "",
             L["opening"][i], L["closing"][i]]
    events = []  # (start, end, sport name, part, district)
    for s, parts in SCHEDULE.items():
        n, venue, d, km = _venue_of(s)
        for start, end, part in parts:
            events.append((start, SPORTS[s][i], end, part, DISTRICTS[d][i]))
    events.sort()
    day = None
    for start, name, end, part, dist in events:
        if start != day:
            day = start
            lines += ["", f"🗓️ **{_full_date(start, i)}**"]
        days = end - start + 1
        span = f"{start}–{end} {L['month'][i]}" if days > 1 else f"{start} {L['month'][i]}"
        span += f" ({days} {L['days'][i] if days > 1 else L['day'][i]})"
        tag = f" ({L[part][i]})" if part else ""
        lines.append(f"• **{name}**{tag} – {span} · {dist}")
    lines += ["", L["hint"][i]]
    return "\n".join(lines)


MENU_KI_SCHEDULE = "MENU_KI_SCHEDULE"
FIRST_DAY, LAST_DAY = 11, 22


def _day_label(day, i):
    """'Fri, 11 Dec'."""
    wd = L["wd"][i][_dt.date(YEAR, MONTH, day).weekday()]
    return f"{wd}, {day} {L['month'][i]}"


# First date offered on the Schedule list (11 and 12 Dec are over). Typed dates still work for every day.
SCHEDULE_MENU_FROM = 13


def schedule_menu(i):
    """Header + ceremonies, then one button per date (value ki_d_<day>) plus Back."""
    text = (f"📅 **{L['head'][i]} – {L['sched'][i]}**\n\n{L['opening'][i]}\n{L['closing'][i]}"
            f"\n\n{L['pick_day'][i]}")
    buttons = [{"name": f"🗓️ {_day_label(d, i)}", "value": f"ki_d_{d}"}
               for d in range(max(FIRST_DAY, SCHEDULE_MENU_FROM), LAST_DAY + 1)]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    return {"text": text, "buttons": buttons}


def day_menu(day, i):
    """Every sport running on <day>, A-Z, with day x of y, venue and district; Back to dates."""
    lines = [f"🗓️ **{_full_date(day, i)}**", ""]
    if day == FIRST_DAY:
        lines += [L["opening"][i], ""]
    if day == LAST_DAY:
        lines += [L["closing"][i], ""]
    rows = []
    for s, parts in SCHEDULE.items():
        n, venue, d, km = _venue_of(s)
        for start, end, part in parts:
            if start <= day <= end:
                tag = f" ({L[part][i]})" if part else ""
                rows.append((SPORTS[s][i], f"• **{SPORTS[s][i]}**{tag} – {L['day_of'][i].format(x=day - start + 1, y=end - start + 1)}"
                                           f"\n   🏟️ {_vn(n, i)}, {DISTRICTS[d][i]}"))
    rows.sort()
    lines.append(f"🏅 **{L['on_day'][i].format(n=len(rows))}**")
    lines += [r for _, r in rows]
    return {"text": "\n".join(lines),
            "buttons": [{"name": L["back_dates"][i], "value": "ki_3"}]}


MENU_KI_VENUES = "MENU_KI_VENUES"

# Sport categories: Venues and Disciplines first ask for a category, so every list fits one
# WhatsApp list (max 10 rows). Category titles stay within WhatsApp's 24-character row limit
# (with the "1. " prefix); the full list of sports is in the description and the message text.
# (key, titles en/te/hi, sports)
GROUPS = (
    ("team",   ("Team Games", "టీమ్ గేమ్స్", "टीम गेम्स"),
     ("basketball", "football", "hockey", "kabaddi", "khokho", "softball", "volleyball")),
    ("racket", ("Racket Sports", "రాకెట్ క్రీడలు", "रैकेट खेल"),
     ("badminton", "tabletennis", "tennis")),
    ("combat", ("Combat & Martial Arts", "పోరాట క్రీడలు", "युद्ध कला खेल"),
     ("boxing", "fencing", "gatka", "judo", "kalaripayattu", "thangta", "wrestling")),
    ("race",   ("Athletics & Water", "అథ్లెటిక్స్ & ఈత", "एथलेटिक्स और जल खेल"),
     ("athletics", "cycling", "rowing", "swimming")),
    ("aim",    ("Shooting & Archery", "షూటింగ్ & ఆర్చరీ", "शूटिंग और तीरंदाजी"),
     ("archery", "shooting", "weightlifting")),
    ("gym",    ("Gymnastics & Yoga", "జిమ్నాస్టిక్స్ & యోగా", "जिम्नास्टिक्स और योग"),
     ("gymnastics", "mallakhamb", "yogasana")),
)
_ZL = {
    "pick_group": ("Select a category:", "ఒక విభాగాన్ని ఎంచుకోండి:", "एक श्रेणी चुनें:"),
    "back_groups": ("⬅️ Back", "⬅️ వెనక్కి", "⬅️ वापस"),
}


def _group_sports(sports, i):
    return ", ".join(SPORTS[s][i] for s in sports)


def group_venues(sports):
    """Venue numbers hosting any of these sports, in venue order."""
    return [n for n, d, venue, vs, km in VENUES if any(s in vs for s in sports)]


def _group_picker(i, kind):
    """kind 'v' (venues) or 'd' (disciplines): one numbered button per category, plus Back."""
    buttons, lines = [], []
    for g, (key, titles, sports) in enumerate(GROUPS, 1):
        buttons.append({"name": f"{g}. {titles[i]}", "value": f"ki_{kind}g_{key}",
                        "description": _group_sports(sports, i)[:72]})
        lines.append(f"• **{titles[i]}:** {_group_sports(sports, i)}")
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    title = L["venues"][i] if kind == "v" else L["disc"][i]
    icon = "🏟️" if kind == "v" else "🏅"
    return {"text": f"{icon} **{L['head'][i]} – {title}**\n{L['dates'][i]}\n\n{_ZL['pick_group'][i]}",
            "buttons": buttons}


def group_venue_menu(group, i):
    key, titles, sports = group
    buttons = []
    for n, d, venue, vs, km in VENUES:
        if n in group_venues(sports):
            here = ", ".join(SPORTS[s][i] for s in vs if s in sports)
            buttons.append({"name": _vn(n, i), "value": f"ki_v_{n}",
                            "description": f"{here} · {DISTRICTS[d][i]}"[:72]})
    buttons.append({"name": _ZL["back_groups"][i], "value": "ki_1"})
    lines = [f"• **{_vn(b_n, i)}** – " + ", ".join(SPORTS[s][i] for s in VENUES[b_n - 1][3] if s in sports)
             for b_n in group_venues(sports)]
    return {"text": f"🏟️ **{titles[i]}**\n\n" + "\n".join(lines) + f"\n\n{L['pick_venue'][i]}", "buttons": buttons}


def group_disciplines_menu(group, i):
    key, titles, sports = group
    buttons = [{"name": SPORTS[s][i], "value": f"ki_sport_{s}"} for s in sports]
    buttons.append({"name": _ZL["back_groups"][i], "value": "ki_2"})
    return {"text": f"🏅 **{titles[i]}**\n\n{L['pick_disc'][i]}", "buttons": buttons}


# Venues: the 5 host cities listed on kiyg.telangana.gov.in. Hyderabad covers every venue in
# Hyderabad, Rangareddy and Medchal-Malkajgiri (WhatsApp shows it in pages with "More").
# A city with one venue opens that venue directly. (key, names en/te/hi, venue numbers)
CITIES = (
    ("hyd",  DISTRICTS["hyd"],  tuple(n for n, d, venue, sp, km in VENUES if d in MAIN_DISTRICTS and sp)),
    ("kmm",  DISTRICTS["kmm"],  (18,)),
    ("hnk",  DISTRICTS["hnk"],  (16,)),
    ("nzb",  DISTRICTS["nzb"],  (20,)),
    ("mbnr", DISTRICTS["mbnr"], (19,)),
)
HOST_CITIES = ("Hyderabad", "Khammam", "Hanumakonda", "Nizamabad", "Mahabubnagar")
# Demonstration sports shown on the poster (not part of the 27 medal disciplines)
DEMO_SPORTS = {
    5:  ("Sailing (Demo)", "సెయిలింగ్ (డెమో)", "सेलिंग (डेमो)"),
    15: ("Karra Samu (Demo)", "కర్ర సాము (డెమో)", "कर्रा सामु (डेमो)"),
}
_PICK_CITY = ("Select a city:", "ఒక నగరాన్ని ఎంచుకోండి:", "एक शहर चुनें:")
_N_VENUES = ("{n} venues", "{n} వేదికలు", "{n} स्थान")
_KM = ("{km} km from Hyderabad", "హైదరాబాద్ నుండి {km} కి.మీ", "हैदराबाद से {km} किमी")


def city_value(city):
    key, names, nums = city
    return f"ki_v_{nums[0]}" if len(nums) == 1 else f"ki_vc_{key}"


def venue_menu(i):
    """Venues: pick a region first (see CITIES)."""
    buttons = [{"name": f"{c}. {names[i]}", "value": city_value((key, names, nums)),
                "description": _N_VENUES[i].format(n=len(nums)) if len(nums) > 1 else _vn(nums[0], i)}
               for c, (key, names, nums) in enumerate(CITIES, 1)]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    return {"text": f"🏟️ **{L['head'][i]} – {L['venues'][i]}**\n{L['dates'][i]}\n\n{_PICK_CITY[i]}",
            "buttons": buttons}


def city_venue_menu(city, i):
    """One region's venues. Other Host Districts: one row per district (sport, venue, distance)."""
    key, names, nums = city
    buttons, lines = [], []
    for n in nums:
        _n, d, venue, vs, km = VENUES[n - 1]
        sports = " · ".join([SPORTS[sp][i] for sp in vs] + ([DEMO_SPORTS[n][i]] if n in DEMO_SPORTS else []))
        if key == "other":
            dist = _KM[i].format(km=km) if km else ""
            buttons.append({"name": DISTRICTS[d][i], "value": f"ki_v_{n}",
                            "description": f"{sports} · {_vn(n, i)}"[:72]})
            lines.append(f"📍 **{DISTRICTS[d][i]}** – {sports}\n   {_vn(n, i)}" + (f" · {dist}" if dist else ""))
        else:
            buttons.append({"name": _vn(n, i), "value": f"ki_v_{n}", "description": sports[:72]})
            lines.append(f"🏟️ **{_vn(n, i)}**\n   {sports}")
    buttons.append({"name": L["back"][i], "value": "ki_1"})
    head = f"🏟️ **{names[i]}** · {_N_VENUES[i].format(n=len(nums))}"
    # Short text only: the venues are the buttons (their sports are in each row's description)
    return {"text": head + f"\n\n{L['pick_venue'][i]}", "buttons": buttons}


def venue_menu_all(i):
    """Venues as buttons (value ki_v_<number>) plus Back."""
    buttons = [{"name": f"{n}. {_vn(n, i)} ({DISTRICTS[d][i]})", "value": f"ki_v_{n}"}
               for n, d, venue, sports, km in VENUES if sports]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    text = f"🏟️ **{L['head'][i]} – {L['venues'][i]}**\n{L['dates'][i]}\n\n{L['pick_venue'][i]}"
    return {"text": text, "buttons": buttons}


MENU_KI_DISCIPLINES = "MENU_KI_DISCIPLINES"


def disciplines_menu(i):
    """Disciplines: pick a sport category first (see GROUPS)."""
    return _group_picker(i, "d")


def disciplines_menu_all(i):
    """Disciplines as buttons (value ki_sport_<key>) plus Back."""
    buttons = [{"name": SPORTS[k][i], "value": f"ki_sport_{k}"}
               for k in sorted(SPORTS, key=lambda s: SPORTS[s][0])]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    text = f"🏅 **{L['head'][i]} – {L['disc'][i]}**\n{L['dates'][i]}\n\n{L['pick_disc'][i]}"
    return {"text": text, "buttons": buttons}


def venue_detail_text(num, i):
    """Games at venue <num> with their dates + Google Maps directions."""
    for n, d, venue, sports, km in VENUES:
        if n == num:
            lines = [f"🏟️ **{_vn(n, i)}**", f"📍 {DISTRICTS[d][i]}"]
            if km:
                lines.append("🚗 " + L["km"][i].format(km=km))
            lines += ["", f"🏅 **{L['games'][i]}**"]
            for s in sports:
                lines.append(f"• **{SPORTS[s][i]}** – {_dates(s, i)}")
            lines += ["", _maps_line(n, i), "", L["back_hint"][i]]
            return "\n".join(lines)
    return ""


# ---------------------------------------------------------------- typed sport name
ALIASES = {
    "basketball": ["basket ball"],
    "football": ["foot ball", "soccer"],
    "volleyball": ["volley ball"],
    "softball": ["soft ball"],
    "tabletennis": ["table tennis", "ping pong"],
    "weightlifting": ["weight lifting"],
    "khokho": ["kho kho"],
    "thangta": ["thang ta"],
    "kalaripayattu": ["kalari", "kalaripayatu"],
    "yogasana": ["yoga", "yogasan"],
    "mallakhamb": ["mallakhamba", "malkhamb"],
    "athletics": ["athletic", "atheletics", "atheletic", "track and field"],
    "kabaddi": ["kabadi"],
    "cycling": ["cycle"],
    "swimming": ["swim"],
    "wrestling": ["wrestle", "kushti"],
    "gymnastics": ["gym"],
    "shooting": ["shoot"],
    "badminton": ["shuttle"],
}

_SKIP = set(" -._") | {chr(0x200C), chr(0x200D)}  # spaces, dashes, zero-width joiners


def _norm(text):
    return "".join(ch for ch in (text or "").lower() if ch not in _SKIP)


_ALIAS_INDEX = sorted(
    {(_norm(a), k) for k, names in SPORTS.items() for a in list(names) + ALIASES.get(k, [])},
    key=lambda x: -len(x[0]),
)  # longest first, so "table tennis" wins over "tennis"


def find_sport(query):
    q = _norm(query)
    if not q:
        return None
    fz = _fuzzy_sport(query, with_alias=True)
    for alias, key in _ALIAS_INDEX:
        if alias and alias in q:
            # a longer typo'd name wins ("tabel tennis" is Table Tennis, not Tennis)
            if fz and len(fz[1]) > len(alias) and alias in fz[1]:
                return fz[0]
            return key
    return fz[0] if fz else None


def find_all_sports(query):
    """Every sport named in the question, in the order they appear ("boxing and wrestling")."""
    q = _norm(query)
    found = []
    for alias, key in _ALIAS_INDEX:  # longest first
        if alias and alias in q:
            pos = q.index(alias)
            q = q.replace(alias, "\0" * len(alias))  # blank it so "tennis" can't match inside "table tennis"
            if key not in [k for _, k in found]:
                found.append((pos, key))
    return [k for _, k in sorted(found)]


def _fuzzy_sport(query, with_alias=False):
    """Typo-tolerant match ("Basketbl", "wrestlng", "baskt ball"): a word (or two joined words) of
    5+ letters, same first letter as the sport, at least 85% similar. Otherwise None."""
    import difflib
    words = [w for w in "".join(c if c.isalnum() else " " for c in (query or "").lower()).split() if w]
    cands = words + [a + b for a, b in zip(words, words[1:])]
    best, best_key, best_alias = 0.0, None, None
    for w in cands:
        if len(w) < 5:
            continue
        for alias, key in _ALIAS_INDEX:
            if len(alias) < 5 or alias[0] != w[0]:
                continue
            r = difflib.SequenceMatcher(None, w, alias).ratio()
            if r >= 0.85 and (len(alias), r) > (len(best_alias or ""), best):
                best, best_key, best_alias = r, key, alias
    if with_alias:
        return (best_key, best_alias) if best_key else None
    return best_key


def ki_is_khelo_query(query):
    """True if the user mentions Khelo India (English, Telugu or Hindi)."""
    q = _norm(query)
    return any(k in q for k in ("khelo", "kiyg", "ఖేలో", "खेलो"))


# Direct answer line for sport questions ("Is basketball included?", "Where will boxing take place?",
# "When is hockey?"), shown above the sport card.
_LEAD_KW = (
    ("included", ("include", "part of", "is there", "are there", "available", "played", "conducted",
                  "చేర్చ", "ఉందా", "ఉన్నాయా", "ఉంటుందా", "శామిల్", "शामिल", "है क्या", "होगा क्या")),
    ("where", ("where", "venue", "host", "held", "take place", "location", "place", "stadium",
               "ఎక్కడ", "వేదిక", "స్టేడియం", "कहाँ", "कहां", "स्थान", "स्टेडियम")),
    ("when", ("when", "date", "schedule", "start", "begin", "end", "days", "duration", "how long",
              "ఎప్పుడు", "తేదీ", "షెడ్యూల్", "రోజులు", "कब", "तारीख", "कार्यक्रम", "दिन")),
)
_LEAD_TEXT = {
    "included": ("✅ Yes. **{s}** is included and will be held at **{v}, {d}**.",
                 "✅ అవును. **{s}** ఉంది; **{v}, {d}**లో జరుగుతుంది.",
                 "✅ हाँ। **{s}** शामिल है और **{v}, {d}** में आयोजित होगा।"),
    "where": ("📍 **{s}** will be held at **{v}, {d}**.",
              "📍 **{s}** పోటీలు **{v}, {d}**లో జరుగుతాయి.",
              "📍 **{s}** की प्रतियोगिता **{v}, {d}** में होगी।"),
    "when": ("🗓️ **{s}**: {t}, at {v}.",
             "🗓️ **{s}**: {t}, {v}లో.",
             "🗓️ **{s}**: {t}, {v} में।"),
}


def sport_lead(query, key, i):
    """One-sentence answer to the question asked about a sport, or "" if it is just the sport name."""
    q = (query or "").lower()
    n, venue, d, km = _venue_of(key)
    for kind, words in _LEAD_KW:
        if any((_re.search(r"(?<![a-z])" + _re.escape(w), q) if w.isascii() else w in q) for w in words):
            return _LEAD_TEXT[kind][i].format(s=SPORTS[key][i], v=_vn(n, i), d=DISTRICTS[d][i], t=_dates(key, i))
    return ""


def ki_sport_answer(query, lang="en", key=None):
    """Direct answer to the question (if any), then the sport card: venue, district, start date,
    end date, number of days (2026) + Google Maps."""
    key = key or find_sport(query)
    if not key:
        return None
    i = _lang_index(lang)
    n, venue, d, km = _venue_of(key)
    lead = sport_lead(query, key, i)
    lines = ([lead, ""] if lead else []) + [f"🏅 **{SPORTS[key][i]}** – {L['head'][i]}", "",
             f"🏟️ **{L['venue'][i]}:** {_vn(n, i)}",
             f"📍 **{L['district'][i]}:** {DISTRICTS[d][i]}"]
    if km:
        lines.append("🚗 " + L["km"][i].format(km=km))
    for start, end, part in SCHEDULE[key]:
        days = end - start + 1
        tag = f" ({L[part][i]})" if part else ""
        lines += ["",
                  f"🗓️ **{L['starts'][i]}{tag}:** {_full_date(start, i)}",
                  f"🏁 **{L['ends'][i]}{tag}:** {_full_date(end, i)}",
                  f"⏱️ **{L['dur'][i]}{tag}:** {days} {L['days'][i] if days > 1 else L['day'][i]}"]
    lines += ["", _maps_line(n, i)]
    return "\n".join(lines)


def ki_choice_menu(key, lang="en"):
    """Two buttons: Khelo India details or Regular Trainee details for this sport."""
    i = _lang_index(lang)
    sport = SPORTS[key][i]
    return {
        "text": L["choose"][i].format(sport=sport),
        "buttons": [
            {"name": L["btn_ki"][i].format(sport=sport), "value": f"ki_sport_{key}"},
            {"name": L["btn_rt"][i].format(sport=sport), "value": f"rt_sport_{key}"},
        ],
    }


def ki_rt_none(key, lang="en"):
    i = _lang_index(lang)
    return L["rt_none"][i].format(sport=SPORTS[key][i])


# ---------------------------------------------------------------- free-text questions
import re as _re
import difflib as _difflib

_MONTH_WORDS = ("dec", "december", "డిసెంబర్", "డిసెంబరు", "दिसंबर", "दिसम्बर")
_DATE_RX = _re.compile(r"(?<!\d)(\d{1,2})(?:st|nd|rd|th)?(?!\d)")
_GENERIC = {"stadium", "indoor", "complex", "main", "facility", "water", "sports", "the", "of",
            "track", "road", "range", "global", "school", "club", "football", "hockey", "tennis",
            "aquatic", "shooting", "&"}
_PLACE_WORDS = ("stadium", "venue", "ground", "complex", "facility", "range", "school", "club",
                "velodrome", "where", "location", "address", "వేదిక", "స్టేడియం", "स्थान", "स्टेडियम")
_SCHED_WORDS = ("schedule", "when", "date", "dates", "timing", "discipline", "details", "venue", "where",
                "షెడ్యూల్", "ఎప్పుడు", "తేదీ", "कार्यक्रम", "कब", "तारीख")


def _venue_tokens(n, d, venue):
    words = _re.findall(r"[a-z0-9]+", venue.lower())
    distinct = {w for w in words if w not in _GENERIC}
    if d not in MAIN_DISTRICTS:
        distinct.add(DISTRICTS[d][0].lower())
    return distinct, {w for w in words if w in _GENERIC}


def _word_hit(token, words):
    if len(token) <= 4:
        return token in words
    return any(w == token or (len(w) >= 4 and _difflib.SequenceMatcher(None, w, token).ratio() >= 0.8)
               for w in words)


def find_venues(query):
    """Venue numbers that best match the query (typos tolerated), [] if none."""
    words = _re.findall(r"[a-z0-9]+", (query or "").lower())
    best, hits = 0, []
    for n, d, venue, sports, km in VENUES:
        if not sports:
            continue
        distinct, generic = _venue_tokens(n, d, venue)
        dn = sum(1 for t in distinct if _word_hit(t, words))
        if not dn:
            continue
        score = dn * 10 + sum(1 for t in generic if _word_hit(t, words))
        if score > best:
            best, hits = score, [n]
        elif score == best:
            hits.append(n)
    return hits


def find_day(query):
    """Day of December asked about (e.g. '20 December', 'Dec 20th', '20/12'), else None."""
    q = (query or "").lower()
    m = _re.search(r"(?<!\d)(\d{1,2})\s*[/-]\s*12(?!\d)", q)
    if m:
        return int(m.group(1))
    if not any(w in q for w in _MONTH_WORDS):
        return None
    for m in _DATE_RX.finditer(q):
        day = int(m.group(1))
        if 1 <= day <= 31 and day != YEAR % 100:
            return day
    return None


def intro_answer(i):
    text = ("🏅 **{bot}**\n\n{body}\n\n{dates}\n\n{ask}").format(
        bot=BOT_NAME[i], dates=L["dates"][i],
        body=("Your Khelo Telangana Sports Mithra is the Sports Authority of Telangana's helper for the "
              "Khelo India Youth Games 2026 (8th Edition), hosted by Telangana. Ask me about the 27 "
              "disciplines, the 19 venues, or the day-by-day competition schedule.",
              "మీ ఖేలో తెలంగాణ స్పోర్ట్స్ మిత్ర, తెలంగాణ ఆతిథ్యమిస్తున్న ఖేలో ఇండియా యూత్ గేమ్స్ 2026 (8వ ఎడిషన్) "
              "కోసం స్పోర్ట్స్ అథారిటీ ఆఫ్ తెలంగాణ సహాయకుడు. 27 క్రీడలు, 19 వేదికలు లేదా రోజువారీ షెడ్యూల్ గురించి అడగండి.",
              "आपका खेलो तेलंगाना स्पोर्ट्स मित्र, तेलंगाना में आयोजित खेलो इंडिया यूथ गेम्स 2026 (8वां संस्करण) के लिए "
              "स्पोर्ट्स अथॉरिटी ऑफ़ तेलंगाना का सहायक है। 27 खेलों, 19 स्थानों या दिन-वार कार्यक्रम के बारे में पूछें।")[i],
        ask=("Pick an option below or just type your question.",
             "క్రింది ఎంపికను ఎంచుకోండి లేదా మీ ప్రశ్నను టైప్ చేయండి.",
             "नीचे से एक विकल्प चुनें या अपना प्रश्न लिखें।")[i])
    return {"text": text, "buttons": main_menu(i)["buttons"]}


def ki_free_answer(query, lang="en", khelo_context=False):
    """Answer free-text Khelo India questions from this file's data.

    Returns a {text, buttons} dict, or None to let the normal flow / RAG handle it.
    Date and venue questions are only answered in Khelo context (inside the Sports Mithra bot, or
    when the question mentions Khelo), so other bots' stadium questions are left alone.
    """
    i = _lang_index(lang)
    q = (query or "").lower()
    nq = _norm(query)
    if any(w in nq for w in ("mithra", "mitra", "మిత్ర", "मित्र")):
        return intro_answer(i)
    if not (khelo_context or ki_is_khelo_query(query)):
        return None
    day = find_day(query)
    # General KIYG questions (ceremonies, mascot, officials, safety, ...) -> bots/kiyg_faq.py
    if day is None:
        from bots.kiyg_faq import faq_answer
        faq = faq_answer(query, i, has_sport=bool(find_sport(query)),
                         has_menu_intent=find_menu_intent(query) is not None)
        if faq:
            from bots.kiyg_faq import faq_more
            more = faq_more(query, has_sport=bool(find_sport(query)),
                            has_menu_intent=find_menu_intent(query) is not None)
            buttons = [{"name": L["back"][i], "value": "bot_kheloindia"}]
            if more:
                label = {"ki_1": L["venues"][i], "ki_2": L["disc"][i], "ki_3": L["sched"][i]}.get(more, L["back"][i])
                buttons.insert(0, {"name": label, "value": more})
            return {"text": faq, "buttons": buttons}
    elif FIRST_DAY <= day <= LAST_DAY and not find_sport(query):
        # "Which competitions start / end on 12 December?"
        from bots.kiyg_faq import START, _hit, _norm as _fnorm
        nq2 = _fnorm(query)
        ends = any(_hit(k, nq2) for k in ("end", "finish", "conclude", "ముగు", "समाप्त", "खत्म"))
        if ends or any(_hit(k, nq2) for k in START):
            idx = 1 if ends else 0
            names = sorted(SPORTS[s][i] + (f" ({L[part][i]})" if part else "")
                           for s, parts in SCHEDULE.items() for part_ in [parts]
                           for (a, b, part) in part_ if (b if ends else a) == day)
            # demonstration sports (not in the 27-sport schedule)
            for (a, b), nm in (((18, 19), ("Karra Samu (Demo)", "కర్ర సాము (ప్రదర్శన)", "कर्रा सामु (प्रदर्शन)")),
                               ((19, 20), ("Sailing (Demo)", "సెయిలింగ్ (ప్రదర్శన)", "सेलिंग (प्रदर्शन)"))):
                if (b if ends else a) == day:
                    names.append(nm[i])
            head = (("Competitions starting on {d}", "{d}న ప్రారంభమయ్యే పోటీలు", "{d} को शुरू होने वाली प्रतियोगिताएँ"),
                    ("Competitions ending on {d}", "{d}న ముగిసే పోటీలు", "{d} को समाप्त होने वाली प्रतियोगिताएँ"))[idx][i]
            none = ("None.", "ఏవీ లేవు.", "कोई नहीं।")[i]
            text = f"🗓️ **{head.format(d=_full_date(day, i))}**\n\n" + ("\n".join(f"• {n}" for n in names) or none)
            return {"text": text, "buttons": [{"name": L["back_dates"][i], "value": "ki_3"},
                                              {"name": f"🗓️ {_day_label(day, i)}", "value": f"ki_d_{day}"}]}
    if day is not None:
        if FIRST_DAY <= day <= LAST_DAY:
            return day_menu(day, i)
        menu = schedule_menu(i)
        note = (f"ℹ️ No games on {day} Dec. The Games run 11–22 December 2026.",
                f"ℹ️ {day} డిసెంబర్‌న పోటీలు లేవు. పోటీలు 11–22 డిసెంబర్ 2026.",
                f"ℹ️ {day} दिसंबर को कोई खेल नहीं है। खेल 11–22 दिसंबर 2026 तक हैं।")[i]
        return {"text": note + "\n\n" + menu["text"], "buttons": menu["buttons"]}
    venues = find_venues(query)
    if venues and (any(w in q for w in _PLACE_WORDS) or not find_sport(query)):
        if len(venues) == 1:
            return {"text": venue_detail_text(venues[0], i).replace("\n\n" + L["back_hint"][i], ""),
                    "buttons": [{"name": L["back"][i], "value": "ki_1"}]}
        buttons = [{"name": f"{n}. {_vn(n, i)} ({DISTRICTS[d][i]})", "value": f"ki_v_{n}"}
                   for n, d, v, sp, km in VENUES if n in venues]
        return {"text": L["pick_venue"][i], "buttons": buttons}
    key = find_sport(query)
    if key:
        keys = find_all_sports(query) or [key]
        return {"text": "\n\n———\n\n".join(ki_sport_answer(query, lang, k) for k in keys),
                "buttons": [{"name": L["back"][i], "value": "ki_2"}]}
    # General questions about a whole menu -> the same list the button shows
    intent = find_menu_intent(query)
    if intent == "schedule":
        return schedule_menu(i)
    if intent == "venues":
        return venue_menu(i)
    if intent == "disciplines":
        return disciplines_menu(i)
    return None


# Words that ask for a whole list. Checked in this order: schedule, venues, disciplines
# ("when are the games" is the schedule, "where are the games held" the venues).
_INTENT_KW = {
    "schedule": {
        "en": ("schedule", "schedules", "when", "dates", "date", "calendar", "timetable", "time table",
               "fixture", "fixtures", "timing", "timings", "time", "programme", "program", "days", "duration",
               "start", "starts", "begin", "begins", "end", "ends"),
        "xx": ("షెడ్యూల్", "ఎప్పుడు", "తేదీ", "తేదీలు", "సమయం", "कार्यक्रम", "शेड्यूल", "कब", "तारीख", "तिथि", "समय"),
    },
    "venues": {
        "en": ("venue", "venues", "stadium", "stadiums", "stadia", "location", "locations", "place", "places",
               "ground", "grounds", "held", "host", "hosted", "hosting", "conducted", "where", "address", "centres", "centers"),
        "xx": ("వేదిక", "వేదికలు", "స్టేడియం", "ఎక్కడ", "ప్రదేశ", "स्थान", "स्टेडियम", "कहाँ", "कहां", "जगह"),
    },
    "disciplines": {
        "en": ("discipline", "disciplines", "sport", "sports", "game", "games", "event", "events", "category",
               "categories", "types", "kinds", "competitions", "competition"),
        "xx": ("క్రీడ", "విభాగ", "ఆటలు", "పోటీలు", "खेल", "विधा", "प्रतियोगिता"),
    },
}
_KHELO_PHRASES = ("khelo india youth games", "khelo india", "youth games", "khelo", "kiyg",
                  "ఖేలో ఇండియా", "ఖేలో", "खेलो इंडिया", "खेलो")


def find_menu_intent(query):
    """'schedule' | 'venues' | 'disciplines' | None for general list questions (typos tolerated)."""
    import difflib
    q = (query or "").lower()
    for ph in _KHELO_PHRASES:
        q = q.replace(ph, " ")
    words = _re.findall(r"[a-z]+", q)
    joined = " ".join(words)
    for intent in ("schedule", "venues", "disciplines"):
        kw = _INTENT_KW[intent]
        if any(x in q for x in kw["xx"]):
            return intent
        for k in kw["en"]:
            if " " in k:
                if k in joined:
                    return intent
            elif k in words:
                return intent
        for w in words:
            if len(w) < 5:
                continue
            for k in kw["en"]:
                if len(k) >= 5 and k[0] == w[0] and difflib.SequenceMatcher(None, w, k).ratio() >= 0.8:
                    return intent
    return None


# ---------------------------------------------------------------- all texts
KI_TRANSLATIONS = {}
for _i, _lang in enumerate(LANGS):
    KI_TRANSLATIONS[("MENU_KI_MAIN", _lang)] = main_menu(_i)
    KI_TRANSLATIONS[(MENU_KI_HELP, _lang)] = help_menu(_i)
    KI_TRANSLATIONS[("TXT_KI_VENUES", _lang)] = {"text": venues_text(_i), "buttons": []}
    KI_TRANSLATIONS[("TXT_KI_DISCIPLINES", _lang)] = {"text": disciplines_text(_i), "buttons": []}
    KI_TRANSLATIONS[("TXT_KI_SCHEDULE", _lang)] = {"text": schedule_text(_i), "buttons": []}
    KI_TRANSLATIONS[(MENU_KI_VENUES, _lang)] = venue_menu(_i)
    KI_TRANSLATIONS[(MENU_KI_DISCIPLINES, _lang)] = disciplines_menu(_i)
    KI_TRANSLATIONS[(MENU_KI_SCHEDULE, _lang)] = schedule_menu(_i)
    for _c in CITIES:
        if len(_c[1]) > 1:
            KI_TRANSLATIONS[(f"MENU_KI_VC_{_c[0]}", _lang)] = city_venue_menu(_c, _i)
    for _g in GROUPS:
        KI_TRANSLATIONS[(f"MENU_KI_VG_{_g[0]}", _lang)] = group_venue_menu(_g, _i)
        KI_TRANSLATIONS[(f"MENU_KI_DG_{_g[0]}", _lang)] = group_disciplines_menu(_g, _i)
    for _d in range(FIRST_DAY, LAST_DAY + 1):
        KI_TRANSLATIONS[(f"MENU_KI_DAY_{_d}", _lang)] = day_menu(_d, _i)
    for _v in [v for v in VENUES if v[3]]:   # venues with no games (Karimnagar) are not shown
        KI_TRANSLATIONS[(f"TXT_KI_VENUE_{_v[0]}", _lang)] = {"text": venue_detail_text(_v[0], _i), "buttons": []}

# Fixtures menu (bots/ki_fixtures.py, data/fixtures/*.xlsx)
from bots.ki_fixtures import fixtures_nav_and_translations as _fx
KI_FX_NAV, KI_FX_PARENTS, _fx_tr = _fx(LANGS)
KI_TRANSLATIONS.update(_fx_tr)

# Main menu -> Medal Tally (bots/ki_medals.py, data/medals/*.csv; reloaded when the CSVs change)
from bots.ki_medals import medals_nav_and_translations as _mt
KI_MT_NAV, KI_MT_PARENTS, _mt_tr = _mt(LANGS)
KI_TRANSLATIONS.update(_mt_tr)


if __name__ == "__main__":
    # Check + preview: python3 -m bots.ki_data
    in_venues = {s for v in VENUES for s in v[3]}
    assert len(SPORTS) == 27, f"expected 27 sports, found {len(SPORTS)}"
    assert set(SPORTS) == in_venues == set(SCHEDULE), "sports, venues and schedule do not match"
    print(ki_choice_menu("athletics"))
    print(ki_sport_answer("atheletics"))
    print("OK: 27 sports, 19 venues, schedule complete")
