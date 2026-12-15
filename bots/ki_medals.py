"""Khelo India Youth Games 2026: Fixtures -> Medal Tally.

Daily update (no code change, no restart): drop the two CSV exports from the KIYG portal into
data/medals/ (KI_MEDALS_DIR). File names do not matter; each file is recognised by its header:
  * state table:     id, rank, state_name, gold, silver, bronze, total, created_at, updated_at
  * Telangana medals: sport_name, ..., event_name, gender, event_type, medal_name, medal_type,
                      medal_date, kitd_unique_id, athlete_name, photo
Each export is a full cumulative snapshot, so only the NEWEST file of each kind is read (older
ones are ignored, never added together) and duplicate rows are dropped. The bot checks the files'
timestamps whenever a Medal Tally page is opened and reloads them when they change.

Menus: Medal Tally -> Top 10 States | Ranks 11-25 | Ranks 26+ | Telangana Medals | Telangana by Sport
-> sport -> each medal event with its athletes (team events shown once, with all members).
"""

import csv as _csv
import datetime as _dt
import glob as _glob
import os as _os
import re as _re
import threading as _threading



def _ki():
    """bots.ki_data, imported lazily (ki_data imports this module while it loads)."""
    import bots.ki_data as kd
    return kd

MEDALS_DIR = _os.getenv("KI_MEDALS_DIR", "data/medals")
MENU_KI_MEDALS = "MENU_KI_MT"
TOP_N, PAGE = 10, 15          # Top 10 on one page, then pages of 15 states (each well under 1024 chars)
MAX_PAGES = 4                  # Top 10 + 3 more pages covers 55 states/UTs
HOME_STATE = "Telangana"

T = {
    "title": ("Medal Tally", "పతకాల పట్టిక", "पदक तालिका"),
    "menu_btn": ("🏅 Medal Tally", "🏅 పతకాల పట్టిక", "🏅 पदक तालिका"),
    "menu_desc": ("State-wise medals & Telangana medal winners", "రాష్ట్రాల వారీ పతకాలు & తెలంగాణ విజేతలు",
                  "राज्यवार पदक और तेलंगाना के विजेता"),
    "pick": ("Select an option:", "ఒక ఎంపికను ఎంచుకోండి:", "एक विकल्प चुनें:"),
    "top": ("🏆 Top 10 States", "🏆 టాప్ 10 రాష్ట్రాలు", "🏆 शीर्ष 10 राज्य"),
    "ranks": ("📊 Ranks {a}–{b}", "📊 ర్యాంకులు {a}–{b}", "📊 रैंक {a}–{b}"),
    "tg": ("🐯 Telangana Medals", "🐯 తెలంగాణ పతకాలు", "🐯 तेलंगाना के पदक"),
    "tg_sport": ("🏅 Telangana by Sport", "🏅 క్రీడల వారీగా తెలంగాణ", "🏅 खेलवार तेलंगाना"),
    "tg_desc": ("Medals won in each sport", "ప్రతి క్రీడలో గెలిచిన పతకాలు", "हर खेल में जीते गए पदक"),
    "tg_sport_desc": ("Events, dates and athletes", "ఈవెంట్లు, తేదీలు, క్రీడాకారులు", "इवेंट, तारीख और खिलाड़ी"),
    "pick_sport": ("Select a sport to see Telangana's medal winners:",
                   "తెలంగాణ పతక విజేతలను చూడటానికి ఒక క్రీడను ఎంచుకోండి:",
                   "तेलंगाना के पदक विजेता देखने के लिए एक खेल चुनें:"),
    "updated": ("🕒 Updated: {t}", "🕒 అప్‌డేట్: {t}", "🕒 अपडेट: {t}"),
    "soon": ("⏳ Medal tally will be updated soon.", "⏳ పతకాల పట్టిక త్వరలో అప్‌డేట్ చేయబడుతుంది.",
             "⏳ पदक तालिका जल्द ही अपडेट की जाएगी।"),
    "no_tg": ("Telangana has not won a medal yet.", "తెలంగాణ ఇంకా పతకం గెలవలేదు.", "तेलंगाना ने अभी तक कोई पदक नहीं जीता है।"),
    "rank": ("Rank {r}", "ర్యాంక్ {r}", "रैंक {r}"),
    "total": ("Total", "మొత్తం", "कुल"),
    "rank_of": ("Rank {r} of {n}", "{n} రాష్ట్రాల్లో {r}వ ర్యాంక్", "{n} में से रैंक {r}"),
    "legend": ("🥇 Gold · 🥈 Silver · 🥉 Bronze", "🥇 స్వర్ణం · 🥈 రజతం · 🥉 కాంస్యం", "🥇 स्वर्ण · 🥈 रजत · 🥉 कांस्य"),
    "back_mt": ("⬅️ Back to Medal Tally", "⬅️ పతకాల పట్టికకు", "⬅️ पदक तालिका पर वापस"),
    "back_sports": ("⬅️ Back to sports", "⬅️ క్రీడలకు వెనక్కి", "⬅️ खेलों पर वापस"),
    "back_fx": ("⬅️ Back to Fixtures", "⬅️ ఫిక్స్చర్స్‌కు వెనక్కి", "⬅️ फिक्स्चर पर वापस"),
    "home": ("🏠 Main Menu", "🏠 ప్రధాన మెనూ", "🏠 मुख्य मेनू"),
    "not_found": ("{s} has not won a medal yet.", "{s} ఇంకా పతకం గెలవలేదు.", "{s} ने अभी तक कोई पदक नहीं जीता है।"),
    "medals_n": ("{n} medals", "{n} పతకాలు", "{n} पदक"),
}
MEDAL = {"gold": "🥇", "silver": "🥈", "bronze": "🥉"}
MEDAL_ORDER = {"gold": 0, "silver": 1, "bronze": 2}
GENDER = {"men": ("Men", "పురుషులు", "पुरुष"), "women": ("Women", "మహిళలు", "महिला"),
          "boys": ("Boys", "బాలురు", "लड़के"), "girls": ("Girls", "బాలికలు", "लड़कियां"),
          "mixed": ("Mixed", "మిక్స్‌డ్", "मिश्रित")}
_MON = ("Dec", "డిసెం", "दिसं")

# State / UT names in Telugu and Hindi (keys are lowercase English names as in the CSV)
STATES = {
    "andaman and nicobar islands": ("అండమాన్ నికోబార్ దీవులు", "अंडमान और निकोबार द्वीप समूह"),
    "andhra pradesh": ("ఆంధ్రప్రదేశ్", "आंध्र प्रदेश"),
    "arunachal pradesh": ("అరుణాచల్ ప్రదేశ్", "अरुणाचल प्रदेश"),
    "assam": ("అస్సాం", "असम"),
    "bihar": ("బీహార్", "बिहार"),
    "chandigarh": ("చండీగఢ్", "चंडीगढ़"),
    "chhattisgarh": ("ఛత్తీస్‌గఢ్", "छत्तीसगढ़"),
    "dadra and nagar haveli and daman and diu": ("దాద్రా నగర్ హవేలీ & డామన్ డయ్యూ", "दादरा और नगर हवेली और दमन और दीव"),
    "delhi": ("ఢిల్లీ", "दिल्ली"),
    "goa": ("గోవా", "गोवा"),
    "gujarat": ("గుజరాత్", "गुजरात"),
    "haryana": ("హర్యానా", "हरियाणा"),
    "himachal pradesh": ("హిమాచల్ ప్రదేశ్", "हिमाचल प्रदेश"),
    "jammu and kashmir": ("జమ్మూ కాశ్మీర్", "जम्मू और कश्मीर"),
    "jharkhand": ("జార్ఖండ్", "झारखंड"),
    "karnataka": ("కర్ణాటక", "कर्नाटक"),
    "kerala": ("కేరళ", "केरल"),
    "ladakh": ("లడఖ్", "लद्दाख"),
    "lakshadweep": ("లక్షద్వీప్", "लक्षद्वीप"),
    "madhya pradesh": ("మధ్యప్రదేశ్", "मध्य प्रदेश"),
    "maharashtra": ("మహారాష్ట్ర", "महाराष्ट्र"),
    "manipur": ("మణిపూర్", "मणिपुर"),
    "meghalaya": ("మేఘాలయ", "मेघालय"),
    "mizoram": ("మిజోరం", "मिज़ोरम"),
    "nagaland": ("నాగాలాండ్", "नागालैंड"),
    "odisha": ("ఒడిశా", "ओडिशा"),
    "puducherry": ("పుదుచ్చేరి", "पुडुचेरी"),
    "punjab": ("పంజాబ్", "पंजाब"),
    "rajasthan": ("రాజస్థాన్", "राजस्थान"),
    "sikkim": ("సిక్కిం", "सिक्किम"),
    "tamil nadu": ("తమిళనాడు", "तमिलनाडु"),
    "telangana": ("తెలంగాణ", "तेलंगाना"),
    "tripura": ("త్రిపుర", "त्रिपुरा"),
    "uttar pradesh": ("ఉత్తరప్రదేశ్", "उत्तर प्रदेश"),
    "uttarakhand": ("ఉత్తరాఖండ్", "उत्तराखंड"),
    "west bengal": ("పశ్చిమ బెంగాల్", "पश्चिम बंगाल"),
}


def _slug(text):
    return _re.sub(r"[^a-z0-9]+", "", str(text).lower())


def state_name(name, i):
    if i == 0:
        return name
    t = STATES.get(" ".join(str(name).lower().split()))
    return t[i - 1] if t else name


def _sport_key(name):
    s = _slug(name)
    for k, names in _ki().SPORTS.items():
        if s == k or s == _slug(names[0]) or s.startswith(k) or s.startswith(_slug(names[0])):
            return k
    return "other"


def _sport_label(key, raw, i):
    return _ki().SPORTS[key][i] if key in _ki().SPORTS else raw


def _int(v):
    try:
        return int(float(str(v).strip()))
    except Exception:
        return 0


def _date(v):
    v = str(v or "").strip()
    for fmt in ("%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y", "%Y-%m-%d %H:%M:%S"):
        try:
            return _dt.datetime.strptime(v, fmt)
        except ValueError:
            pass
    return None


# ---------------------------------------------------------------- loading
def _read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(_csv.DictReader(f))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in rows]


def _kind(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            head = {h.strip().lower() for h in next(_csv.reader(f), [])}
    except Exception:
        return None
    if {"state_name", "gold", "silver", "bronze"} <= head:
        return "states"
    if {"sport_name", "event_name", "medal_type", "athlete_name"} <= head:
        return "tg"
    return None


def _files():
    """Newest file of each kind: {"states": path, "tg": path}."""
    found = {}
    paths = [p for p in _glob.glob(_os.path.join(MEDALS_DIR, "*.csv")) if not _os.path.basename(p).startswith("~$")]
    for p in sorted(paths, key=lambda f: (_os.path.getmtime(f), f)):   # oldest first; newer replaces
        k = _kind(p)
        if k:
            found[k] = p
    return found


def _load_states(path):
    by_state = {}
    for r in _read_csv(path):
        name = " ".join(r.get("state_name", "").split())
        if not name:
            continue
        row = {"state": name, "rank": _int(r.get("rank")), "g": _int(r.get("gold")), "s": _int(r.get("silver")),
               "b": _int(r.get("bronze")), "updated": r.get("updated_at") or r.get("created_at") or ""}
        row["t"] = _int(r.get("total")) or row["g"] + row["s"] + row["b"]
        old = by_state.get(name.lower())
        if not old or row["updated"] >= old["updated"]:   # duplicate state rows: keep the latest
            by_state[name.lower()] = row
    rows = sorted(by_state.values(), key=lambda x: (x["rank"] or 999, -x["g"], -x["s"], -x["b"], x["state"]))
    updated = max((r["updated"] for r in rows), default="")
    return rows, updated


def _load_tg(path):
    """{sport_key: {"raw": name, "events": [{event, gender, medal, date, athletes[]}]}} with team events grouped."""
    sports, seen = {}, set()
    for r in _read_csv(path):
        medal = r.get("medal_type", "").lower() or r.get("medal_name", "").lower().split(" ")[0]
        if medal not in MEDAL or not r.get("event_name"):
            continue
        key = _sport_key(r.get("sport_name", ""))
        ev_id = (key, r["event_name"].lower(), r.get("gender", "").lower(), medal, r.get("medal_date", ""))
        athlete = " ".join(r.get("athlete_name", "").split())
        dedupe = ev_id + ((r.get("kitd_unique_id") or athlete).lower(),)
        if dedupe in seen:
            continue                                      # same athlete row repeated in the export
        seen.add(dedupe)
        sp = sports.setdefault(key, {"raw": r.get("sport_name", ""), "events": {}})
        ev = sp["events"].setdefault(ev_id, {"event": r["event_name"], "gender": r.get("gender", ""), "medal": medal,
                                             "date": _date(r.get("medal_date")), "athletes": []})
        if athlete and athlete not in ev["athletes"]:
            ev["athletes"].append(athlete)
    for sp in sports.values():
        evs = sorted(sp["events"].values(), key=lambda e: (MEDAL_ORDER[e["medal"]], e["date"] or _dt.datetime.max, e["event"]))
        sp["events"] = evs
        sp["g"], sp["s"], sp["b"] = (sum(e["medal"] == m for e in evs) for m in ("gold", "silver", "bronze"))
        sp["t"] = len(evs)
    return dict(sorted(sports.items(), key=lambda kv: (-kv[1]["g"], -kv[1]["s"], -kv[1]["b"], kv[1]["raw"])))


_LOCK = _threading.Lock()
_STATE = {"sig": None, "states": [], "updated": "", "tg": {}, "tg_updated": ""}


def data():
    """Current medal data; reloads when a file in data/medals is added, removed or changed."""
    files = _files()
    sig = tuple(sorted((k, p, _os.path.getmtime(p)) for k, p in files.items()))
    if sig != _STATE["sig"]:
        with _LOCK:
            if sig != _STATE["sig"]:
                new = {"sig": sig, "states": [], "updated": "", "tg": {}, "tg_updated": ""}
                try:
                    if "states" in files:
                        new["states"], new["updated"] = _load_states(files["states"])
                    if "tg" in files:
                        new["tg"] = _load_tg(files["tg"])
                        new["tg_updated"] = _dt.datetime.fromtimestamp(_os.path.getmtime(files["tg"])).strftime("%Y-%m-%d %H:%M:%S")
                    _STATE.update(new)
                    print(f"Medal tally loaded: {len(new['states'])} states, {len(new['tg'])} Telangana sports ({files})")
                except Exception as e:   # keep the previous data if a half-copied file fails to parse
                    print(f"Medal tally: cannot read {files}: {e}")
    return _STATE


# ---------------------------------------------------------------- pages
def _fmt_updated(stamp, i):
    d = _date(stamp)
    if not d:
        return ""
    t = d.strftime("%I:%M %p").lstrip("0")
    return T["updated"][i].format(t=f"{d.day} {_MON[i]}, {t}")


def _medals(g, s, b, t=None):
    out = f"🥇{g} 🥈{s} 🥉{b}"
    return out + (f" = {t}" if t is not None else "")


def _state_line(r, i):
    name = state_name(r["state"], i)
    if r["state"].lower() == HOME_STATE.lower():
        name = f"**{name}** 🐯"
    return f"{r['rank']}. {name} – {_medals(r['g'], r['s'], r['b'], r['t'])}"


def _pages(states):
    """[(first_rank_index, last_index)] for the state pages after the top 10."""
    out, start = [], TOP_N
    while start < len(states) and len(out) < MAX_PAGES - 1:
        end = len(states) if len(out) == MAX_PAGES - 2 else min(start + PAGE, len(states))
        out.append((start, end))
        start = end
    return out


def medal_menu(i):
    d = data()
    states = d["states"]
    if not states and not d["tg"]:
        return {"text": f"🏅 **{T['title'][i]}**\n\n{T['soon'][i]}",
                "buttons": [{"name": T["back_fx"][i], "value": "ki_fx"}]}
    lines = [f"🏅 **{T['title'][i]}** – {_ki().L['head'][i]}"]
    tg = next((r for r in states if r["state"].lower() == HOME_STATE.lower()), None)
    if tg:
        lines.append(f"\n🐯 {state_name(HOME_STATE, i)}: {T['rank'][i].format(r=tg['rank'])} · {_medals(tg['g'], tg['s'], tg['b'], tg['t'])}")
    if d["updated"]:
        lines.append(_fmt_updated(d["updated"], i))
    lines.append(f"\n{T['pick'][i]}")
    buttons = []
    if states:
        lead = states[0]
        buttons.append({"name": T["top"][i], "value": "ki_mt_top",
                        "description": f"1. {state_name(lead['state'], i)} – {_medals(lead['g'], lead['s'], lead['b'])}"[:72]})
        for n, (a, b) in enumerate(_pages(states), start=2):
            buttons.append({"name": T["ranks"][i].format(a=a + 1, b=b),
                            "value": f"ki_mt_p_{n}",
                            "description": ", ".join(state_name(r["state"], i) for r in states[a:b])[:72]})
    buttons.append({"name": T["tg"][i], "value": "ki_mt_tg", "description": T["tg_desc"][i]})
    if d["tg"]:
        buttons.append({"name": T["tg_sport"][i], "value": "ki_mt_tgs", "description": T["tg_sport_desc"][i]})
    buttons.append({"name": T["back_fx"][i], "value": "ki_fx"})
    return {"text": "\n".join(lines), "buttons": buttons}


def states_page(n, i):
    """n == 1: top 10; n >= 2: the (n-1)th page after the top 10."""
    d = data()
    states = d["states"]
    back = {"name": T["back_mt"][i], "value": "ki_mt"}
    if not states:
        return {"text": T["soon"][i], "buttons": [back]}
    pages = [(0, min(TOP_N, len(states)))] + _pages(states)
    if n - 1 >= len(pages):
        return medal_menu(i)
    a, b = pages[n - 1]
    head = T["top"][i] if n == 1 else T["ranks"][i].format(a=a + 1, b=b)
    lines = [f"**{head}** – {T['title'][i]}", T["legend"][i], ""]
    lines += [_state_line(r, i) for r in states[a:b]]
    tg = next((r for r in states if r["state"].lower() == HOME_STATE.lower()), None)
    if tg and not (a <= states.index(tg) < b):   # always show where Telangana stands
        lines += ["", f"🐯 {state_name(HOME_STATE, i)}: {T['rank'][i].format(r=tg['rank'])} · {_medals(tg['g'], tg['s'], tg['b'], tg['t'])}"]
    if d["updated"]:
        lines += ["", _fmt_updated(d["updated"], i)]
    buttons = []
    if n < len(pages):
        na, nb = pages[n]
        buttons.append({"name": T["ranks"][i].format(a=na + 1, b=nb), "value": f"ki_mt_p_{n + 1}"})
    return {"text": "\n".join(lines), "buttons": buttons + [back]}


def telangana_summary(i):
    d = data()
    tg_name = state_name(HOME_STATE, i)
    back = {"name": T["back_mt"][i], "value": "ki_mt"}
    row = next((r for r in d["states"] if r["state"].lower() == HOME_STATE.lower()), None)
    lines = [f"🐯 **{T['tg'][i][2:]}** – {_ki().L['head'][i]}", ""]
    if row:
        lines.append(f"🏆 {T['rank_of'][i].format(r=row['rank'], n=len(d['states']))} · "
                     f"{_medals(row['g'], row['s'], row['b'], row['t'])}")
        lines.append("")
    if not d["tg"]:
        lines.append(T["no_tg"][i] if row is None or not row["t"] else T["soon"][i])
        return {"text": "\n".join(lines), "buttons": [back]}
    for key, sp in d["tg"].items():
        parts = [f"{n}{MEDAL[m]}" for m, n in (("gold", sp["g"]), ("silver", sp["s"]), ("bronze", sp["b"])) if n]
        lines.append(f"• **{_sport_label(key, sp['raw'], i)}** – {' '.join(parts)}")
    g = sum(sp["g"] for sp in d["tg"].values())
    s = sum(sp["s"] for sp in d["tg"].values())
    b = sum(sp["b"] for sp in d["tg"].values())
    lines += ["", f"**{T['total'][i]}**: {_medals(g, s, b, g + s + b)}"]
    stamp = d["updated"] or d["tg_updated"]
    if stamp:
        lines += ["", _fmt_updated(stamp, i)]
    return {"text": "\n".join(lines), "buttons": [{"name": T["tg_sport"][i], "value": "ki_mt_tgs"}, back]}


def telangana_sports_menu(i):
    d = data()
    back = {"name": T["back_mt"][i], "value": "ki_mt"}
    if not d["tg"]:
        return {"text": f"🐯 {T['no_tg'][i]}", "buttons": [back]}
    buttons = []
    for key, sp in d["tg"].items():
        parts = [f"{n}{MEDAL[m]}" for m, n in (("gold", sp["g"]), ("silver", sp["s"]), ("bronze", sp["b"])) if n]
        buttons.append({"name": f"{_sport_label(key, sp['raw'], i)} ({sp['t']})"[:24], "value": f"ki_mt_s_{key}",
                        "description": " ".join(parts)[:72]})
    return {"text": f"🏅 **{T['tg_sport'][i][2:]}**\n\n{T['pick_sport'][i]}", "buttons": buttons + [back]}


def _gender(g, i):
    t = GENDER.get(str(g).strip().lower())
    return t[i] if t else str(g).strip()


def telangana_sport_text(key, i):
    d = data()
    back = {"name": T["back_sports"][i], "value": "ki_mt_tgs"}
    sp = d["tg"].get(key)
    if not sp:
        name = _ki().SPORTS[key][i] if key in _ki().SPORTS else key
        return {"text": f"🐯 {state_name(HOME_STATE, i)} – {name}\n\n{T['no_tg'][i]}", "buttons": [back]}
    name = _sport_label(key, sp["raw"], i)
    lines = [f"🐯 **{state_name(HOME_STATE, i)} – {name}**",
             f"{_medals(sp['g'], sp['s'], sp['b'], sp['t'])}", ""]
    for e in sp["events"]:
        when = f" · {e['date'].day} {_MON[i]}" if e["date"] else ""
        gender = _gender(e["gender"], i)
        lines.append(f"{MEDAL[e['medal']]} **{e['event']}**" + (f" ({gender})" if gender else "") + when)
        if e["athletes"]:
            lines.append("   " + ", ".join(e["athletes"]))
    return {"text": "\n".join(lines), "buttons": [{"name": T["home"][i], "value": "bot_kheloindia"}, back]}


def state_text(state, i):
    """Typed 'Kerala medals' -> that state's row."""
    d = data()
    if state.lower() == HOME_STATE.lower():
        return telangana_summary(i)
    row = next((r for r in d["states"] if r["state"].lower() == state.lower()), None)
    back = {"name": T["menu_btn"][i], "value": "ki_mt"}
    if not row:
        return {"text": "🏅 " + T["not_found"][i].format(s=state_name(state.title(), i)), "buttons": [back]}
    lines = [f"🏅 **{state_name(row['state'], i)}** – {T['title'][i]}", "",
             f"🏆 {T['rank_of'][i].format(r=row['rank'], n=len(d['states']))}",
             f"🥇 {row['g']} · 🥈 {row['s']} · 🥉 {row['b']}", f"**{T['total'][i]}**: {row['t']}"]
    if d["updated"]:
        lines += ["", _fmt_updated(d["updated"], i)]
    return {"text": "\n".join(lines), "buttons": [back]}


# ---------------------------------------------------------------- wiring
def _page_keys():
    return ["MENU_KI_MT_TOP"] + [f"MENU_KI_MT_P_{n}" for n in range(2, MAX_PAGES + 1)]


def build(i):
    """{menu_key: page} for one language index."""
    out = {MENU_KI_MEDALS: medal_menu(i), "MENU_KI_MT_TOP": states_page(1, i),
           "MENU_KI_MT_TG": telangana_summary(i), "MENU_KI_MT_TGS": telangana_sports_menu(i)}
    for n in range(2, MAX_PAGES + 1):
        out[f"MENU_KI_MT_P_{n}"] = states_page(n, i)
    for key in list(_ki().SPORTS) + ["other"]:
        out[f"MENU_KI_MT_S_{key}"] = telangana_sport_text(key, i)
    return out


_BUILT = {"sig": "unset"}


def refresh(translations, langs=("en", "te", "hi")):
    """Rebuild the Medal Tally pages in `translations` when the CSVs changed. Cheap when nothing changed."""
    d = data()
    if _BUILT["sig"] == d["sig"]:
        return
    for i, lang in enumerate(langs):
        for k, v in build(i).items():
            translations[(k, lang)] = v
    _BUILT["sig"] = d["sig"]


def medals_nav_and_translations(langs):
    """(nav, parent_map, translations) for bots/ki_menus.py and bots/ki_data.py. Nav is fixed;
    page contents are rebuilt by refresh() (called from rag/translations.get_translation)."""
    nav = {"ki_mt": {"type": "menu", "target": MENU_KI_MEDALS},
           "ki_mt_top": {"type": "menu", "target": "MENU_KI_MT_TOP"},
           "ki_mt_tg": {"type": "menu", "target": "MENU_KI_MT_TG"},
           "ki_mt_tgs": {"type": "menu", "target": "MENU_KI_MT_TGS"}}
    parents = {MENU_KI_MEDALS: "MENU_KI_FIXTURES", "MENU_KI_MT_TOP": MENU_KI_MEDALS,
               "MENU_KI_MT_TG": MENU_KI_MEDALS, "MENU_KI_MT_TGS": MENU_KI_MEDALS}
    for n in range(2, MAX_PAGES + 1):
        nav[f"ki_mt_p_{n}"] = {"type": "menu", "target": f"MENU_KI_MT_P_{n}"}
        parents[f"MENU_KI_MT_P_{n}"] = MENU_KI_MEDALS
    for key in list(_ki().SPORTS) + ["other"]:
        nav[f"ki_mt_s_{key}"] = {"type": "menu", "target": f"MENU_KI_MT_S_{key}"}
        parents[f"MENU_KI_MT_S_{key}"] = "MENU_KI_MT_TGS"
    tr = {}
    refresh(tr, langs)
    _BUILT["sig"] = "unset"     # rag/translations copies these; force one rebuild into its own dict
    return nav, parents, tr


# ---------------------------------------------------------------- free-text: "medal tally", "Kerala medals"
MEDAL_WORDS = ("medal", "medals", "tally", "పతక", "పతకాలు", "పతకం", "पदक", "मेडल")
TALLY_HINTS = ("tally", "table", "standing", "rank", "won", "win", "how many", "count", "list", "points", "top",
               "పట్టిక", "ర్యాంక్", "గెలి", "ఎన్ని", "तालिका", "रैंक", "जीत", "कितने", "सूची")
_STATE_ALIASES = {"tg": "telangana", "ts": "telangana", "ap": "andhra pradesh", "up": "uttar pradesh",
                  "mp": "madhya pradesh", "tn": "tamil nadu", "wb": "west bengal", "j&k": "jammu and kashmir",
                  "jk": "jammu and kashmir", "hp": "himachal pradesh", "andaman": "andaman and nicobar islands",
                  "pondicherry": "puducherry", "orissa": "odisha", "new delhi": "delhi"}


def find_state(query):
    raw = (query or "").lower()
    q = " " + " ".join(_re.sub(r"[^a-z0-9&\s]", " ", raw).split()) + " "
    names = {k: k for k in STATES}
    for k, (te, hi) in STATES.items():
        names[te] = k
        names[hi] = k
    names.update(_STATE_ALIASES)
    for alias in sorted(names, key=len, reverse=True):
        if (alias.isascii() and f" {alias} " in q) or (not alias.isascii() and alias in raw):
            return names[alias]
    return None


def is_medal_query(query):
    q = (query or "").lower()
    if not any(w in q for w in MEDAL_WORDS):
        return False
    if any(w in q for w in ("award", "given", "will medals", "prize", "certificate")):
        return False   # "Will medals be awarded?" stays with the FAQ
    return bool(find_state(q)) or any(w in q for w in TALLY_HINTS) or q.strip() in ("medal", "medals", "పతకాలు", "पदक")


def medal_search(query, lang="en"):
    """Typed medal question -> page dict, or None to open the Medal Tally menu."""
    from bots.ki_data import _lang_index, find_sport
    i = _lang_index(lang)
    st = find_state(query)
    key = find_sport(query)
    if st == "telangana" and key:
        return telangana_sport_text(key, i)
    if st:
        return state_text(st, i)
    if key and any(w in (query or "").lower() for w in ("telangana", "తెలంగాణ", "तेलंगाना")):
        return telangana_sport_text(key, i)
    return None
