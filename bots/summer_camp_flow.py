"""Summer Camp CSV flows: stadium → discipline → age/fee or coach (data/sc_csvs)."""

from __future__ import annotations

import difflib
import re
from typing import Any

from bots import menu_state as S
from bots.regular_trainee_flow import (
    _intent_age,
    _intent_disciplines_at,
    _intent_fee,
    _intent_list_stadiums,
    _known_game_mentioned,
    _match_stadium,
    _norm_q,
)
from rag.data_store import get_datastore
from rag.translations import get_translation


def _ds():
    ds = get_datastore()
    if not ds.initialized:
        ds.init_db()
    return ds


def _lang(sd: dict) -> str:
    return sd.get("language") or "en"


def _t(key: str, lang: str) -> str:
    return get_translation(key, lang).get("text", "")


def err_valid(lang: str) -> str:
    return _t("ERR_SC_VALID_OPTION", lang) or "Please select a valid option"


def err_no_data(lang: str) -> str:
    return _t("ERR_SC_NO_DATA", lang) or "No data available"


def _fmt_rupees(val: Any) -> str:
    if val is None or (isinstance(val, float) and val != val):
        return "—"
    try:
        x = float(val)
        if x == int(x):
            return str(int(x))
        return f"{x:.2f}".rstrip("0").rstrip(".")
    except (TypeError, ValueError):
        return str(val)


def build_sc_stadium_menu(session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    """Step 1: SELECT * FROM sc_tb_stadiums."""
    lang = _lang(session_data)
    ds = _ds()
    df = ds.query("SELECT * FROM sc_tb_stadiums;")
    if df.empty:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_SUMMER_MAIN, {}

    rows = df.to_dict("records")
    stadium_list: list[dict[str, str]] = []
    for r in rows:
        stadium_list.append(
            {
                "id": str(r.get("id", "")).strip(),
                "stadium_name": str(r.get("stadium_name", "")).strip(),
            }
        )

    hdr = _t("TXT_SC_PICK_STADIUM", lang)
    buttons = [{"name": s["stadium_name"], "value": str(i)} for i, s in enumerate(stadium_list, 1)]
    patch: dict[str, Any] = {"sc_stadium_list": stadium_list}
    return {"text": hdr, "buttons": buttons}, S.MENU_SC_RE_STADIUM, patch


def build_sc_discipline_menu(session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    """Step 2: game names for stadium (sc_tb_stadiumdisciplines)."""
    lang = _lang(session_data)
    stadium_id = session_data.get("stadium_id")
    if not stadium_id:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_SUMMER_MAIN, {}

    ds = _ds()
    sql = """
SELECT game_name, discipline_id
FROM sc_tb_stadiumdisciplines
WHERE stadium_id = ?
"""
    df = ds.query(sql, (stadium_id,))
    if df.empty:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_SC_RE_STADIUM, {}

    rows = df.to_dict("records")
    disc_list: list[dict[str, str]] = []
    for r in rows:
        disc_list.append(
            {
                "game_id": str(r.get("discipline_id", "")).strip(),
                "game_name": str(r.get("game_name", "")).strip(),
            }
        )

    hdr = _t("TXT_SC_PICK_DISCIPLINE", lang)
    buttons = [{"name": d["game_name"], "value": str(i)} for i, d in enumerate(disc_list, 1)]
    return (
        {"text": hdr, "buttons": buttons},
        S.MENU_SC_RE_DISCIPLINE,
        {"sc_discipline_list": disc_list},
    )


def build_sc_discipline_options_menu(session_data: dict) -> dict:
    lang = _lang(session_data)
    tpl = get_translation("MENU_SC_RE_DISC_OPTS", lang)
    text = tpl.get("text", "")
    try:
        text = text.format(
            game=session_data.get("game_name", ""),
            stadium=session_data.get("stadium_name", ""),
        )
    except Exception:
        pass
    buttons = list(tpl.get("buttons") or [])
    return {"text": text, "buttons": buttons}


def _age_block(session_data: dict, lang: str) -> str:
    """Age from sc_tb_stadiumdisciplines (spec: SUMMER_CAMP.tb_stadiumdisciplines)."""
    ds = _ds()
    sql = """
SELECT min_age, max_age
FROM sc_tb_stadiumdisciplines
WHERE discipline_id = ? AND stadium_id = ?
"""
    df = ds.query(sql, (session_data.get("game_id"), session_data.get("stadium_id")))
    if df.empty:
        return _t("ERR_SC_NO_AGE", lang) or "No age criteria available"
    r = df.iloc[0].to_dict()
    return (
        "📊 Age Criteria:\n"
        f"- Minimum Age: {r.get('min_age', '—')}\n"
        f"- Maximum Age: {r.get('max_age', '—')}"
    )


def _fee_block(session_data: dict, lang: str) -> str:
    ds = _ds()
    sql = """
SELECT fee_amt AS Fee
FROM sc_tb_stadiumdisciplines
WHERE discipline_id = ? AND stadium_id = ? AND status = 1
"""
    df = ds.query(sql, (session_data.get("game_id"), session_data.get("stadium_id")))
    if df.empty:
        return _t("ERR_SC_NO_FEE", lang) or "No fee details available"
    fee = df.iloc[0].get("Fee")
    return f"💰 Fee Details:\n- Fee Amount: ₹{_fmt_rupees(fee)}"


def _coach_block(session_data: dict, lang: str) -> str:
    ds = _ds()
    sql = """
SELECT name, user_name
FROM sc_tb_incharge_details
WHERE stadium_id = ? AND discipline_id = ?
"""
    df = ds.query(sql, (session_data.get("stadium_id"), session_data.get("game_id")))
    if df.empty:
        return err_no_data(lang)
    parts: list[str] = ["👤 Coach Details:"]
    for _, r in df.iterrows():
        parts.append(f"- Name: {r.get('name', '—')}")
        parts.append(f"- Username / Contact: {r.get('user_name', '—')}")
        parts.append("")
    return "\n".join(parts).strip()


def on_sc_stadium_choice(choice: int, session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    lang = _lang(session_data)
    lst = session_data.get("sc_stadium_list") or []
    if not (1 <= choice <= len(lst)):
        return {"text": err_valid(lang), "buttons": []}, S.MENU_SC_RE_STADIUM, {}
    row = lst[choice - 1]
    patch = {
        "stadium_id": row["id"],
        "stadium_name": row["stadium_name"],
    }
    merged = {**session_data, **patch}
    content, state, more = build_sc_discipline_menu(merged)
    return content, state, {**patch, **more}


def on_sc_discipline_choice(choice: int, session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    lang = _lang(session_data)
    lst = session_data.get("sc_discipline_list") or []
    if not (1 <= choice <= len(lst)):
        return {"text": err_valid(lang), "buttons": []}, S.MENU_SC_RE_DISCIPLINE, {}
    row = lst[choice - 1]
    patch = {"game_id": row["game_id"], "game_name": row["game_name"]}
    merged = {**session_data, **patch}

    if session_data.get("sc_flow") == "venues":
        txt = _coach_block(merged, lang)
        return {"text": txt, "buttons": []}, S.MENU_SUMMER_MAIN, patch

    menu = build_sc_discipline_options_menu(merged)
    return menu, S.MENU_SC_RE_DISC_OPTS, patch


def _sc_disc_opts_context_line(session_data: dict) -> str:
    game = session_data.get("game_name", "")
    stadium = session_data.get("stadium_name", "")
    return f"📌 **{game}** — {stadium}"


def _sc_disc_opts_back_only_buttons(lang: str) -> list[dict[str, str]]:
    return [{"name": _t("TXT_BTN_BACK_SHORT", lang), "value": "3"}]


def on_sc_discipline_option_choice(
    choice: int, session_data: dict
) -> tuple[dict, str | None, dict[str, Any]]:
    lang = _lang(session_data)
    if choice == 1:
        ctx = _sc_disc_opts_context_line(session_data)
        detail = _age_block(session_data, lang)
        text = f"{ctx}\n\n{detail}"
        return {"text": text, "buttons": _sc_disc_opts_back_only_buttons(lang)}, S.MENU_SC_RE_DISC_OPTS, {}
    if choice == 2:
        ctx = _sc_disc_opts_context_line(session_data)
        detail = _fee_block(session_data, lang)
        text = f"{ctx}\n\n{detail}"
        return {"text": text, "buttons": _sc_disc_opts_back_only_buttons(lang)}, S.MENU_SC_RE_DISC_OPTS, {}
    if choice == 3:
        content, state, patch = build_sc_discipline_menu(session_data)
        return content, state, patch
    return {"text": err_valid(lang), "buttons": []}, S.MENU_SC_RE_DISC_OPTS, {}


def try_handle_sc_digit_menu(
    current_state: str, choice: int, session_data: dict
) -> tuple[dict, str | None, dict[str, Any]] | None:
    if current_state == S.MENU_SC_RE_STADIUM:
        body, st, patch = on_sc_stadium_choice(choice, session_data)
        return body, st, patch
    if current_state == S.MENU_SC_RE_DISCIPLINE:
        body, st, patch = on_sc_discipline_choice(choice, session_data)
        return body, st, patch
    if current_state == S.MENU_SC_RE_DISC_OPTS:
        body, st, patch = on_sc_discipline_option_choice(choice, session_data)
        return body, st, patch
    return None


# --- Natural language (fee / age / coach — same idea as Regular Trainee CSV flow) -----------------


def _sc_want_staff(qn: str) -> bool:
    return bool(
        re.search(
            r"\b(coach|trainer|incharge|in-charge|coordinator|official|contact|whom\s+to\s+call|phone)\b",
            qn,
            re.I,
        )
    )


def _sc_load_stadiums(ds) -> list[dict[str, str]]:
    df = ds.query("SELECT id, stadium_name FROM sc_tb_stadiums ORDER BY LENGTH(stadium_name) DESC;")
    if df.empty:
        return []
    out: list[dict[str, str]] = []
    for r in df.to_dict("records"):
        sid = str(r.get("id", "")).strip()
        name = str(r.get("stadium_name", "")).strip()
        if sid and name:
            out.append({"id": sid, "stadium_name": name})
    return out


def _sc_load_game_names(ds, stadium_id: str | None) -> list[tuple[str, str]]:
    active = "CAST(status AS INTEGER) = 1"
    if stadium_id:
        df = ds.query(
            "SELECT DISTINCT game_name, discipline_id FROM sc_tb_stadiumdisciplines "
            f"WHERE stadium_id = ? AND {active} ORDER BY LENGTH(game_name) DESC;",
            (stadium_id,),
        )
    else:
        df = ds.query(
            "SELECT DISTINCT game_name, discipline_id FROM sc_tb_stadiumdisciplines "
            f"WHERE {active} ORDER BY LENGTH(game_name) DESC;",
        )
    if df.empty:
        return []
    pairs: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for r in df.to_dict("records"):
        gn = str(r.get("game_name", "")).strip()
        gid = str(r.get("discipline_id", "")).strip()
        if gn and gid:
            key = (gn.lower(), gid)
            if key not in seen:
                seen.add(key)
                pairs.append((gn, gid))
    pairs.sort(key=lambda x: len(x[0]), reverse=True)
    return pairs


def _sc_match_game(
    qn: str, pairs: list[tuple[str, str]], stadium_id: str | None, ds
) -> tuple[str, str] | None:
    active = "CAST(status AS INTEGER) = 1"
    for game_name, disc_id in pairs:
        gl = game_name.lower()
        if gl and gl in qn:
            if stadium_id:
                chk = ds.query(
                    "SELECT 1 FROM sc_tb_stadiumdisciplines WHERE stadium_id = ? AND discipline_id = ? "
                    f"AND {active} LIMIT 1;",
                    (stadium_id, disc_id),
                )
                if not chk.empty:
                    return game_name, disc_id
            else:
                return game_name, disc_id
    pool_lower = [g[0].lower() for g in pairs]
    for t in re.findall(r"[a-z]{4,}", qn):
        hit = difflib.get_close_matches(t, pool_lower, n=1, cutoff=0.72)
        if hit:
            for game_name, disc_id in pairs:
                if game_name.lower() == hit[0]:
                    return game_name, disc_id
    return None


def _sc_rows_all_stadiums(ds, discipline_id: str):
    return ds.query(
        """
SELECT d.stadium_id, s.stadium_name, d.min_age, d.max_age, d.fee_amt
FROM sc_tb_stadiumdisciplines d
JOIN sc_tb_stadiums s ON s.id = d.stadium_id
WHERE d.discipline_id = ? AND CAST(d.status AS INTEGER) = 1
ORDER BY s.stadium_name
""",
        (discipline_id,),
    )


def _sc_format_multi_stadiums(
    ds, game_id: str, lang: str, want_age: bool, want_fee: bool
) -> str:
    try:
        df = _sc_rows_all_stadiums(ds, game_id)
    except Exception:
        return err_no_data(lang)
    if df.empty:
        return err_no_data(lang)
    if want_age and not want_fee:
        parts = [_t("TXT_SC_AGE_MULTI_INTRO", lang), ""]
        for _, row in df.iterrows():
            st = row.get("stadium_name", "—")
            mn, mx = row.get("min_age", "—"), row.get("max_age", "—")
            parts.append(
                f"- **{st}:** {_t('TXT_SC_LBL_MIN', lang)} {mn}, {_t('TXT_SC_LBL_MAX', lang)} {mx}"
            )
        parts.append("")
        parts.append(_t("TXT_SC_MULTI_VENUE_HINT", lang))
        return "\n".join(parts).strip()

    parts = [_t("TXT_SC_FEE_MULTI_INTRO", lang), ""]
    for _, row in df.iterrows():
        st_name = row.get("stadium_name", "—")
        parts.append(f"### {st_name}")
        if want_age:
            parts.append(
                f"- **{_t('TXT_SC_LBL_MIN', lang)}** / **{_t('TXT_SC_LBL_MAX', lang)}**: "
                f"{row.get('min_age', '—')} – {row.get('max_age', '—')}"
            )
        if want_fee:
            fee = row.get("fee_amt")
            parts.append(f"- **{_t('TXT_SC_LBL_FEE', lang)}**: ₹{_fmt_rupees(fee)}")
        parts.append("")
    parts.append(_t("TXT_SC_MULTI_VENUE_HINT", lang))
    return "\n".join(parts).strip()


def format_sc_age_answer(session_data: dict, lang: str) -> str:
    return _age_block(session_data, lang)


def format_sc_fee_answer(session_data: dict, lang: str) -> str:
    return _fee_block(session_data, lang)


def format_sc_coach_answer(session_data: dict, lang: str) -> str:
    return _coach_block(session_data, lang)


def try_answer_summer_camp_nl(raw_query: str, session_data: dict) -> str | None:
    """
    Answer fee / age / coach questions from Summer Camp CSVs (like Regular Trainee NL).
    Returns None to fall through to RAG or other handlers.
    """
    q_strip = (raw_query or "").strip()
    if not q_strip or q_strip.isdigit():
        return None

    lang = _lang(session_data)
    qn = _norm_q(q_strip)

    ds = _ds()
    stadiums = _sc_load_stadiums(ds)
    if not stadiums:
        return None

    want_fee = _intent_fee(qn)
    want_age = _intent_age(qn)
    want_staff = _sc_want_staff(qn)
    want_list_st = _intent_list_stadiums(qn)
    want_disc_at = _intent_disciplines_at(qn)

    pairs_all = _sc_load_game_names(ds, None)
    if not any(
        [want_fee, want_age, want_staff, want_list_st, want_disc_at]
    ) and not _known_game_mentioned(qn, pairs_all):
        return None

    st_from_q = _match_stadium(qn, stadiums)
    st_from_sess = None
    sid_s = session_data.get("stadium_id")
    if sid_s:
        for s in stadiums:
            if s["id"] == str(sid_s).strip():
                st_from_sess = s
                break

    stadium_pick = st_from_q or st_from_sess
    stadium_id_res = stadium_pick["id"] if stadium_pick else None

    game_hit = _sc_match_game(qn, pairs_all, stadium_id_res, ds)
    gid_sess = session_data.get("game_id")
    gname_sess = session_data.get("game_name")
    if game_hit:
        game_name_res, game_id_res = game_hit
    elif gid_sess and gname_sess:
        game_name_res, game_id_res = str(gname_sess), str(gid_sess)
    else:
        game_name_res, game_id_res = None, None

    if want_list_st and not (want_fee or want_age or want_staff):
        hdr = "🏟️ **Summer Camp — stadiums**\n\n"
        body = "\n".join(f"- **{s['stadium_name']}**" for s in stadiums)
        return hdr + body

    if want_disc_at:
        if not stadium_pick:
            return (
                "Please name which **stadium** (or pick one from the menu: **Disciplines** or **Venues & Officials**).\n\n"
                "Example: *What sports are at [stadium name]?*"
            )
        plist = _sc_load_game_names(ds, stadium_pick["id"])
        if not plist:
            return err_no_data(lang)
        hdr = f"📌 **Sports at {stadium_pick['stadium_name']}**\n\n"
        body = "\n".join(f"- **{g[0]}**" for g in plist)
        return hdr + body

    if not (want_fee or want_age or want_staff):
        return None

    if not game_id_res:
        return (
            "Please name the **sport / discipline** (e.g. Cricket), or choose it from the menu.\n\n"
            "Example: *What is the fee for Cricket at [stadium name]?*"
        )

    merged = {
        **session_data,
        "stadium_id": stadium_id_res,
        "stadium_name": stadium_pick["stadium_name"] if stadium_pick else session_data.get("stadium_name", ""),
        "game_id": game_id_res,
        "game_name": game_name_res or session_data.get("game_name", ""),
    }

    if not stadium_id_res:
        if want_staff:
            return (
                "Coach and contact details depend on the **stadium** and **sport**. "
                "Please include both, e.g. *Who is the coach for Cricket at [stadium name]?*\n\n"
                "Or use the menu: **Disciplines** or **Venues & Officials** → stadium → sport."
            )
        title = f"## {game_name_res or 'Discipline'} (Summer Camp)\n\n"
        if want_age and not want_fee:
            return title + _sc_format_multi_stadiums(ds, game_id_res, lang, True, False)
        return title + _sc_format_multi_stadiums(ds, game_id_res, lang, want_age, want_fee)

    blocks: list[str] = []
    if want_age:
        blocks.append(format_sc_age_answer(merged, lang))
    if want_fee:
        blocks.append(format_sc_fee_answer(merged, lang))
    if want_staff:
        blocks.append(format_sc_coach_answer(merged, lang))

    if not blocks:
        return None

    ctx = ""
    if stadium_pick and game_name_res:
        ctx = f"**{game_name_res}** — **{stadium_pick['stadium_name']}** (Summer Camp)\n\n"
    return ctx + "\n\n".join(blocks)
