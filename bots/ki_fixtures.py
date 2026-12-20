"""Khelo India Youth Games 2026: Fixtures menu (Day -> sport -> fixtures).

Fixtures come from the Excel files in data/fixtures/ (one sheet per day, columns
Date | Sports | Time | Category | Events | Venue). To add more days, drop the new
spreadsheet into that folder and restart the bot. A day with no fixtures yet shows
"Fixtures will be updated soon".
The sheets are cumulative, so older ones can be deleted once the new one is in place.
"""

import datetime as _dt
import glob as _glob
import os as _os
import re as _re

from bots.ki_data import SPORTS, FIRST_DAY, LAST_DAY, L, YEAR, MONTH

FIXTURES_DIR = _os.getenv("KI_FIXTURES_DIR", "data/fixtures")
MENU_KI_FIXTURES = "MENU_KI_FIXTURES"

T = {
    "title": ("Fixtures", "ఫిక్స్చర్స్", "फिक्स्चर"),
    "menu": ("4. Fixtures", "4. ఫిక్స్చర్స్", "4. फिक्स्चर"),
    "pick_day": ("Select a day to see its fixtures:", "ఫిక్స్చర్స్ చూడటానికి ఒక రోజును ఎంచుకోండి:",
                 "फिक्स्चर देखने के लिए एक दिन चुनें:"),
    "pick_sport": ("Select a sport to see its fixtures:", "ఫిక్స్చర్స్ చూడటానికి ఒక క్రీడను ఎంచుకోండి:",
                   "फिक्स्चर देखने के लिए एक खेल चुनें:"),
    "soon": ("⏳ Fixtures will be updated soon.", "⏳ ఫిక్స్చర్స్ త్వరలో అప్‌డేట్ చేయబడతాయి.",
             "⏳ फिक्स्चर जल्द ही अपडेट किए जाएंगे।"),
    "day": ("Day {n}", "{n}వ రోజు", "दिन {n}"),
    "back_days": ("⬅️ Back to days", "⬅️ రోజులకు వెనక్కి", "⬅️ दिनों पर वापस"),
    "back_sports": ("⬅️ Back to sports", "⬅️ క్రీడలకు వెనక్కి", "⬅️ खेलों पर वापस"),
    "sports_n": ("{n} sports", "{n} క్రీడలు", "{n} खेल"),
}
_MON = ("Dec", "డిసెం", "दिसं")


def _slug(text):
    return _re.sub(r"[^a-z0-9]+", "", str(text).lower())


def _sport_key(name):
    """Sheet sport name ('Cycling (Track)', 'Thang Ta') -> SPORTS key, else None."""
    s = _slug(name)
    for k, names in SPORTS.items():
        if s == k or s == _slug(names[0]) or s.startswith(k) or s.startswith(_slug(names[0])):
            return k
    return None


def _fmt_time(v):
    if v is None or v == "":
        return ""
    if isinstance(v, _dt.datetime):
        v = v.time()
    if isinstance(v, _dt.time):
        return v.strftime("%I:%M %p").lstrip("0")
    return str(v).strip()


def _load():
    """{day: {sport_label: {"key", "venue", "rows": [(time, category, event)]}}} (insertion-ordered)."""
    out = {}
    try:
        import openpyxl
    except Exception as e:  # pragma: no cover
        print(f"Fixtures: openpyxl not available ({e}); all days show 'updated soon'")
        return out
    # Oldest file first; a day found in a newer file replaces that day from older files,
    # so "Day1-4.xlsx" can sit next to "Day1-3.xlsx" without duplicates.
    for path in sorted(_glob.glob(_os.path.join(FIXTURES_DIR, "*.xlsx")), key=lambda f: (_os.path.getmtime(f), f)):
        if _os.path.basename(path).startswith("~$"):
            continue   # Excel lock file
        file_out = {}
        try:
            wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        except Exception as e:
            print(f"Fixtures: cannot read {path}: {e}")
            continue
        for ws in wb.worksheets:
            rows = list(ws.iter_rows(values_only=True))
            head = next((i for i, r in enumerate(rows) if r and len(r) > 1 and str(r[1] or "").strip().lower() == "sports"), None)
            if head is None:
                continue
            day = sport = venue = time = None
            for r in rows[head + 1:]:
                r = list(r) + [None] * 6
                if isinstance(r[0], _dt.datetime) and r[0].month == MONTH:
                    day = r[0].day
                if r[1]:
                    sport, venue, time = str(r[1]).strip(), None, None
                if r[5]:
                    venue = str(r[5]).strip()
                if r[2] not in (None, ""):
                    time = _fmt_time(r[2])
                event = str(r[4] or "").strip()
                if not (day and sport and event) or not (FIRST_DAY <= day <= LAST_DAY):
                    continue
                cat = str(r[3] or "").strip()
                entry = file_out.setdefault(day, {}).setdefault(sport, {"key": _sport_key(sport), "venue": venue, "rows": []})
                entry["venue"] = entry["venue"] or venue
                entry["rows"].append((time or "", "" if cat in ("-", "") else cat, event))
        out.update(file_out)
    return out


FIXTURES = _load()


def _day_label(day, i, with_n=True):
    wd = L["wd"][i][_dt.date(YEAR, MONTH, day).weekday()]
    n = day - FIRST_DAY + 1
    return f"{T['day'][i].format(n=n)} · {day} {_MON[i]}" if with_n else f"{wd}, {day} {_MON[i]}"


def _sport_name(label, key, i):
    if key and i:
        extra = label[len(SPORTS[key][0]):].strip() if label.lower().startswith(SPORTS[key][0].lower()) else ""
        return f"{SPORTS[key][i]} {extra}".strip()
    return label


def fixtures_menu(i):
    buttons = [{"name": _day_label(d, i), "value": f"ki_fx_d_{d}",
                "description": (T["sports_n"][i].format(n=len(FIXTURES[d])) if d in FIXTURES else T["soon"][i][2:])[:72]}
               for d in range(FIRST_DAY, LAST_DAY + 1)]
    buttons.append({"name": L["back"][i], "value": "bot_kheloindia"})
    return {"text": f"🗓️ **{T['title'][i]}** – {L['head'][i]}\n\n{T['pick_day'][i]}", "buttons": buttons}


def day_fixtures_menu(day, i):
    head = f"🗓️ **{T['title'][i]} – {_day_label(day, i)}**"
    back = {"name": T["back_days"][i], "value": "ki_fx"}
    if day not in FIXTURES:
        return {"text": f"{head}\n\n{T['soon'][i]}", "buttons": [back]}
    buttons = [{"name": _sport_name(s, e["key"], i), "value": f"ki_fx_{day}_{_slug(s)}",
                "description": (e["venue"] or "")[:72]} for s, e in FIXTURES[day].items()]
    return {"text": f"{head}\n\n{T['pick_sport'][i]}", "buttons": buttons + [back]}


def sport_fixtures_text(day, sport, i):
    e = FIXTURES[day][sport]
    lines = [f"🏅 **{_sport_name(sport, e['key'], i)}** – {_day_label(day, i)}"]
    if e["venue"]:
        lines.append(f"🏟️ {e['venue']}")
    lines.append("")
    last_time = None
    for time, cat, event in e["rows"]:
        if time and time != last_time:
            lines.append(f"⏰ **{time}**")
            last_time = time
        lines.append(f"• {event}" + (f" ({cat})" if cat else ""))
    return {"text": "\n".join(lines), "buttons": [{"name": T["back_sports"][i], "value": f"ki_fx_d_{day}"}]}


def fixtures_nav_and_translations(langs):
    """(nav, parent_map, translations) for bots/ki_menus.py and bots/ki_data.py."""
    nav = {"ki_fx": {"type": "menu", "target": MENU_KI_FIXTURES}}
    parents = {MENU_KI_FIXTURES: "MENU_KI_MAIN"}
    tr = {}
    for i, lang in enumerate(langs):
        tr[(MENU_KI_FIXTURES, lang)] = fixtures_menu(i)
        for d in range(FIRST_DAY, LAST_DAY + 1):
            tr[(f"MENU_KI_FX_{d}", lang)] = day_fixtures_menu(d, i)
            for s in FIXTURES.get(d, {}):
                tr[(f"MENU_KI_FX_{d}_{_slug(s)}", lang)] = sport_fixtures_text(d, s, i)
    for d in range(FIRST_DAY, LAST_DAY + 1):
        nav[f"ki_fx_d_{d}"] = {"type": "menu", "target": f"MENU_KI_FX_{d}"}
        parents[f"MENU_KI_FX_{d}"] = MENU_KI_FIXTURES
        for s in FIXTURES.get(d, {}):
            nav[f"ki_fx_{d}_{_slug(s)}"] = {"type": "menu", "target": f"MENU_KI_FX_{d}_{_slug(s)}"}
            parents[f"MENU_KI_FX_{d}_{_slug(s)}"] = f"MENU_KI_FX_{d}"
    return nav, parents, tr


# ---------------------------------------------------------------- free-text fixtures search
FIXTURE_WORDS = ("fixture", "fixtures", "match", "matches", "fixtured", "draw", "pool",
                 "ఫిక్స్చర్", "ఫిక్స్చర్స్", "మ్యాచ్", "మ్యాచ్‌లు", "फिक्स्चर", "मैच")
T["at_venue"] = ("📅 **Fixtures at {v}**", "📅 **{v}లో ఫిక్స్చర్స్**", "📅 **{v} में फिक्स्चर**")
T["for_sport"] = ("📅 **{s} fixtures**", "📅 **{s} ఫిక్స్చర్స్**", "📅 **{s} फिक्स्चर**")
T["pick"] = ("Select one to see the fixtures:", "ఫిక్స్చర్స్ చూడటానికి ఒకదాన్ని ఎంచుకోండి:", "फिक्स्चर देखने के लिए एक चुनें:")
T["all_days"] = ("🗓️ All days", "🗓️ అన్ని రోజులు", "🗓️ सभी दिन")


def is_fixture_query(query):
    q = (query or "").lower()
    return any(w in q for w in FIXTURE_WORDS)


def _btn_day(d, i):
    return f"{T['day'][i].format(n=d - FIRST_DAY + 1)} · {d} {_MON[i]}"


def fixtures_search(query, lang="en"):
    """'Gachibowli fixtures', 'boxing matches', '13 December fixtures' -> fixtures (not the schedule)."""
    from bots.ki_data import find_venues, find_sport, find_day, _lang_index, _vn, VENUES, _venue_of
    i = _lang_index(lang)
    back = {"name": T["all_days"][i], "value": "ki_fx"}
    soon = {"text": T["soon"][i], "buttons": [back]}
    day = find_day(query)
    key = find_sport(query)
    venues = [] if key else find_venues(query)
    if day and not key and not venues:
        return day_fixtures_menu(day, i) if FIRST_DAY <= day <= LAST_DAY else None
    if key:
        days = [d for d in sorted(FIXTURES) for s, e in FIXTURES[d].items() if e["key"] == key and (not day or d == day)]
        if not days:
            return {"text": T["for_sport"][i].format(s=SPORTS[key][i]) + "\n\n" + T["soon"][i], "buttons": [back]}
        buttons = [{"name": _btn_day(d, i), "value": f"ki_fx_{d}_{_slug(s)}"}
                   for d in days for s, e in FIXTURES[d].items() if e["key"] == key]
        return {"text": T["for_sport"][i].format(s=SPORTS[key][i]) + "\n\n" + T["pick"][i], "buttons": buttons + [back]}
    if venues:
        vset = set(venues)
        name = _vn(venues[0], i) if len(venues) == 1 else query.strip().split()[0].title()
        buttons = []
        for d in sorted(FIXTURES):
            if day and d != day:
                continue
            for s, e in FIXTURES[d].items():
                if e["key"] and _venue_of(e["key"])[0] in vset:
                    buttons.append({"name": f"{_sport_name(s, e['key'], i)} · {d} {_MON[i]}"[:24],
                                    "value": f"ki_fx_{d}_{_slug(s)}"})
        if not buttons:
            return {"text": T["at_venue"][i].format(v=name) + "\n\n" + T["soon"][i], "buttons": [back]}
        return {"text": T["at_venue"][i].format(v=name) + "\n\n" + T["pick"][i], "buttons": buttons + [back]}
    return None


# ---------------------------------------------------------------- "Telangana schedule" -> today's Telangana fixtures
# Typed "Telangana schedule", "Telangana fixtures today", "తెలంగాణ షెడ్యూల్", "तेलंगाना फिक्स्चर" -> only the
# matches of TODAY (IST) whose event names Telangana (e.g. "Pool A: Goa vs Telangana").
# A date in the question ("Telangana fixtures 19 Dec") shows that day instead.
_TS_STATE = _re.compile(r"telangana|తెలంగాణ|तेलंगाना", _re.I)
# The event's own name and venue names also say "Telangana": they are not about the state team.
_TS_NOT_TEAM = _re.compile(r"khelo\s*telangana|ఖేలో\s*తెలంగాణ|खेलो\s*तेलंगाना|telangana\s+sports\s+school"
                           r"|sports\s+authority\s+of\s+telangana", _re.I)
_TS_WORDS = FIXTURE_WORDS + ("schedule", "schedules", "today", "games", "events", "timetable", "time table",
                             "షెడ్యూల్", "ఈరోజు", "ఈ రోజు", "నేటి", "ఆటలు", "కార్యక్రమ",
                             "शेड्यूल", "कार्यक्रम", "आज", "खेल")
T["ts_head"] = ("🏆 **Telangana fixtures – {d}**", "🏆 **తెలంగాణ ఫిక్స్చర్స్ – {d}**", "🏆 **तेलंगाना फिक्स्चर – {d}**")
T["ts_none"] = ("ℹ️ Telangana has no fixtures on {d}.", "ℹ️ {d}న తెలంగాణకు ఫిక్స్చర్స్ లేవు.",
                "ℹ️ {d} को तेलंगाना का कोई फिक्स्चर नहीं है।")
T["ts_note"] = ("_Individual events do not list states, so only matches naming Telangana are shown._",
                "_వ్యక్తిగత ఈవెంట్లలో రాష్ట్రాల పేర్లు ఉండవు, కాబట్టి తెలంగాణ పేరు ఉన్న మ్యాచ్‌లు మాత్రమే చూపబడ్డాయి._",
                "_व्यक्तिगत स्पर्धाओं में राज्यों के नाम नहीं होते, इसलिए केवल तेलंगाना के नाम वाले मैच दिखाए गए हैं।_")
T["ts_all"] = ("🗓️ All fixtures that day", "🗓️ ఆ రోజు అన్ని ఫిక్స్చర్స్", "🗓️ उस दिन के सभी फिक्स्चर")


def _ist_today():
    return (_dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)).date()


def is_telangana_fixture_query(query):
    q = _TS_NOT_TEAM.sub(" ", query or "")
    if not _TS_STATE.search(q):
        return False
    ql = q.lower()
    return any(w in ql for w in _TS_WORDS)


def telangana_fixtures(query="", lang="en", today=None):
    """Today's (IST) fixtures whose event names Telangana, grouped by sport."""
    from bots.ki_data import find_day, _lang_index
    i = _lang_index(lang)
    today = today or _ist_today()
    day = find_day(query)
    if not day:
        day = today.day if (today.year, today.month) == (YEAR, MONTH) else None
    buttons = []
    if day and FIRST_DAY <= day <= LAST_DAY:
        dlabel = _day_label(day, i)
        buttons.append({"name": T["ts_all"][i], "value": f"ki_fx_d_{day}"})
    else:
        dlabel = f"{today.day} {today.strftime('%b')}" if not day else f"{day} {_MON[i]}"
    buttons += [{"name": T["all_days"][i], "value": "ki_fx"}, {"name": L["back"][i], "value": "bot_kheloindia"}]
    lines = []
    for sport, e in (FIXTURES.get(day, {}) if day else {}).items():
        rows = [r for r in e["rows"] if _TS_STATE.search(r[2])]
        if not rows:
            continue
        lines += ["", f"🏅 **{_sport_name(sport, e['key'], i)}**"] + ([f"🏟️ {e['venue']}"] if e["venue"] else [])
        for time, cat, event in rows:
            lines.append(f"• {time + ' – ' if time else ''}{event}" + (f" ({cat})" if cat else ""))
    if not lines:
        return {"text": T["ts_none"][i].format(d=dlabel), "buttons": buttons}
    return {"text": T["ts_head"][i].format(d=dlabel) + "\n" + "\n".join(lines) + "\n\n" + T["ts_note"][i],
            "buttons": buttons}
