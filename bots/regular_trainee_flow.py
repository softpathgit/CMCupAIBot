"""Regular Trainee CSV flows: stadium → discipline → age/fee or incharge (data/re_csvs)."""

from __future__ import annotations

import difflib
import re
from typing import Any

from bots import menu_state as S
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
    return _t("ERR_RT_VALID_OPTION", lang) or "Please select a valid option"


def err_no_data(lang: str) -> str:
    return _t("ERR_RT_NO_DATA", lang) or "No data available"


def _fmt_rupees(val: Any) -> str:
    if val is None:
        return "—"
    try:
        x = float(val)
        if x == int(x):
            return str(int(x))
        return f"{x:.2f}".rstrip("0").rstrip(".")
    except (TypeError, ValueError):
        return str(val)


def build_stadium_menu(session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    """Step 1: list stadiums (SELECT * FROM tb_stadiums)."""
    lang = _lang(session_data)
    ds = _ds()
    try:
        df = ds.query("SELECT * FROM tb_stadiums;")
    except Exception:
        df = ds.query("SELECT * FROM re_tb_stadiums;")

    if df.empty:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_REGULAR_MAIN, {}

    rows = df.to_dict("records")
    stadium_list: list[dict[str, str]] = []
    for r in rows:
        stadium_list.append(
            {
                "id": str(r.get("id", "")).strip(),
                "stadium_name": str(r.get("stadium_name", "")).strip(),
            }
        )

    hdr = _t("TXT_RT_PICK_STADIUM", lang)
    buttons = [{"name": s["stadium_name"], "value": str(i)} for i, s in enumerate(stadium_list, 1)]
    patch: dict[str, Any] = {"re_stadium_list": stadium_list}
    return {"text": hdr, "buttons": buttons}, S.MENU_RT_RE_STADIUM, patch


def build_discipline_menu(session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    """Step 2: disciplines for stadium (spec query on re_tb_regular_disciplines)."""
    lang = _lang(session_data)
    stadium_id = session_data.get("stadium_id")
    if not stadium_id:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_REGULAR_MAIN, {}

    ds = _ds()
    sql = """
SELECT *
FROM re_tb_regular_disciplines
WHERE stadium_id = ? AND status = 1
"""
    df = ds.query(sql, (stadium_id,))
    if df.empty:
        return {"text": err_no_data(lang), "buttons": []}, S.MENU_RT_RE_STADIUM, {}

    rows = df.to_dict("records")
    disc_list: list[dict[str, str]] = []
    for r in rows:
        disc_list.append(
            {
                "game_id": str(r.get("discipline_id", "")).strip(),
                "game_name": str(r.get("game_name", "")).strip(),
            }
        )

    hdr = _t("TXT_RT_PICK_DISCIPLINE", lang)
    buttons = [{"name": d["game_name"], "value": str(i)} for i, d in enumerate(disc_list, 1)]
    return (
        {"text": hdr, "buttons": buttons},
        S.MENU_RT_RE_DISCIPLINE,
        {"re_discipline_list": disc_list},
    )


def build_discipline_options_menu(session_data: dict) -> dict:
    lang = _lang(session_data)
    tpl = get_translation("MENU_RT_RE_DISC_OPTS", lang)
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


def format_age_answer(session_data: dict, lang: str) -> str:
    """Public: age criteria for current session stadium + game."""
    return _age_block(session_data, lang)


def format_fee_answer(session_data: dict, lang: str) -> str:
    """Public: fee breakdown for current session stadium + game."""
    return _fee_block(session_data, lang)


def format_incharge_answer(session_data: dict, lang: str) -> str:
    """Public: incharge contacts for current session stadium + discipline."""
    return _incharge_block(session_data, lang)


def _age_block(session_data: dict, lang: str) -> str:
    ds = _ds()
    sql = """
SELECT min_age, max_age
FROM re_tb_regular_fee_master
WHERE game_id = ? AND stadium_id = ?
ORDER BY id ASC
LIMIT 1
"""
    df = ds.query(sql, (session_data.get("game_id"), session_data.get("stadium_id")))
    if df.empty:
        return err_no_data(lang)
    r = df.iloc[0].to_dict()
    hdr = _t("TXT_RT_AGE_HEADER", lang)
    return (
        f"{hdr}\n"
        f"- Minimum Age: {r.get('min_age', '—')}\n"
        f"- Maximum Age: {r.get('max_age', '—')}"
    )


def _fee_block(session_data: dict, lang: str) -> str:
    ds = _ds()
    stadium_id = session_data.get("stadium_id")
    game_id = session_data.get("game_id")
    q_new_under = """
SELECT (under_admin_fee + under_monthly_fee) AS total
FROM re_tb_regular_fee_master
WHERE stadium_id = ? AND game_id = ?
ORDER BY id ASC
LIMIT 1
"""
    q_new_above = """
SELECT (above_admin_fee + above_monthly_fee) AS total
FROM re_tb_regular_fee_master
WHERE stadium_id = ? AND game_id = ?
ORDER BY id ASC
LIMIT 1
"""
    q_ex_under = """
SELECT under_monthly_fee AS total
FROM re_tb_regular_fee_master
WHERE stadium_id = ? AND game_id = ?
ORDER BY id ASC
LIMIT 1
"""
    q_ex_above = """
SELECT above_monthly_fee AS total
FROM re_tb_regular_fee_master
WHERE stadium_id = ? AND game_id = ?
ORDER BY id ASC
LIMIT 1
"""
    nu = ds.query(q_new_under, (stadium_id, game_id))
    na = ds.query(q_new_above, (stadium_id, game_id))
    eu = ds.query(q_ex_under, (stadium_id, game_id))
    ea = ds.query(q_ex_above, (stadium_id, game_id))

    def cell(dframe):
        if dframe.empty:
            return None
        return dframe.iloc[0].get("total")

    hdr = _t("TXT_RT_FEE_HEADER", lang)
    lines = [
        hdr,
        "",
        "New:",
        f"- Below 14 Years: ₹{_fmt_rupees(cell(nu))}",
        f"- Above 14 Years: ₹{_fmt_rupees(cell(na))}",
        "",
        "Existing:",
        f"- Below 14 Years: ₹{_fmt_rupees(cell(eu))}",
        f"- Above 14 Years: ₹{_fmt_rupees(cell(ea))}",
    ]
    return "\n".join(lines)


def _incharge_block(session_data: dict, lang: str) -> str:
    ds = _ds()
    sql = """
SELECT name, user_name
FROM re_tb_incharge_details
WHERE stadium_id = ? AND discipline_id = ?
"""
    df = ds.query(sql, (session_data.get("stadium_id"), session_data.get("game_id")))
    if df.empty:
        return err_no_data(lang)
    hdr = _t("TXT_RT_INCHARGE_HEADER", lang)
    parts = [hdr]
    for _, r in df.iterrows():
        parts.append(f"- Name: {r.get('name', '—')}")
        parts.append(f"- Username / Contact: {r.get('user_name', '—')}")
        parts.append("")
    return "\n".join(parts).strip()


def on_stadium_choice(choice: int, session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    lang = _lang(session_data)
    lst = session_data.get("re_stadium_list") or []
    if not (1 <= choice <= len(lst)):
        return {"text": err_valid(lang), "buttons": []}, S.MENU_RT_RE_STADIUM, {}
    row = lst[choice - 1]
    patch = {
        "stadium_id": row["id"],
        "stadium_name": row["stadium_name"],
    }
    merged = {**session_data, **patch}
    content, state, more = build_discipline_menu(merged)
    return content, state, {**patch, **more}


def on_discipline_choice(choice: int, session_data: dict) -> tuple[dict, str, dict[str, Any]]:
    lang = _lang(session_data)
    lst = session_data.get("re_discipline_list") or []
    if not (1 <= choice <= len(lst)):
        return {"text": err_valid(lang), "buttons": []}, S.MENU_RT_RE_DISCIPLINE, {}
    row = lst[choice - 1]
    patch = {"game_id": row["game_id"], "game_name": row["game_name"]}
    merged = {**session_data, **patch}
    flow = session_data.get("re_flow")

    if flow == "venues":
        txt = _incharge_block(merged, lang)
        return {"text": txt, "buttons": []}, S.MENU_REGULAR_MAIN, patch

    menu = build_discipline_options_menu(merged)
    return menu, S.MENU_RT_RE_DISC_OPTS, patch


def _disc_opts_context_line(session_data: dict) -> str:
    game = session_data.get("game_name", "")
    stadium = session_data.get("stadium_name", "")
    return f"📌 **{game}** — {stadium}"


def _disc_opts_back_only_buttons(lang: str) -> list[dict[str, str]]:
    """Single Back control after Age/Fee (value 3 matches existing back handler)."""
    return [{"name": _t("TXT_BTN_BACK_SHORT", lang), "value": "3"}]


def on_discipline_option_choice(choice: int, session_data: dict) -> tuple[dict, str | None, dict[str, Any]]:
    lang = _lang(session_data)
    if choice == 1:
        ctx = _disc_opts_context_line(session_data)
        detail = _age_block(session_data, lang)
        text = f"{ctx}\n\n{detail}"
        return {"text": text, "buttons": _disc_opts_back_only_buttons(lang)}, S.MENU_RT_RE_DISC_OPTS, {}
    if choice == 2:
        ctx = _disc_opts_context_line(session_data)
        detail = _fee_block(session_data, lang)
        text = f"{ctx}\n\n{detail}"
        return {"text": text, "buttons": _disc_opts_back_only_buttons(lang)}, S.MENU_RT_RE_DISC_OPTS, {}
    if choice == 3:
        content, state, patch = build_discipline_menu(session_data)
        return content, state, patch
    return {"text": err_valid(lang), "buttons": []}, S.MENU_RT_RE_DISC_OPTS, {}


def try_handle_re_digit_menu(
    current_state: str, choice: int, session_data: dict
) -> tuple[dict, str | None, dict[str, Any]] | None:
    """Handle numeric choice for RE CSV menus; returns None if state is not handled here."""
    if current_state == S.MENU_RT_RE_STADIUM:
        body, st, patch = on_stadium_choice(choice, session_data)
        return body, st, patch
    if current_state == S.MENU_RT_RE_DISCIPLINE:
        body, st, patch = on_discipline_choice(choice, session_data)
        return body, st, patch
    if current_state == S.MENU_RT_RE_DISC_OPTS:
        body, st, patch = on_discipline_option_choice(choice, session_data)
        return body, st, patch
    return None


# --- Natural language (fee / age / incharge / lists) ---------------------------------


def _norm_q(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").lower().strip())


def _load_stadiums(ds) -> list[dict[str, str]]:
    try:
        df = ds.query("SELECT id, stadium_name FROM tb_stadiums ORDER BY LENGTH(stadium_name) DESC;")
    except Exception:
        df = ds.query("SELECT id, stadium_name FROM re_tb_stadiums ORDER BY LENGTH(stadium_name) DESC;")
    if df.empty:
        return []
    out = []
    for r in df.to_dict("records"):
        sid = str(r.get("id", "")).strip()
        name = str(r.get("stadium_name", "")).strip()
        if sid and name:
            out.append({"id": sid, "stadium_name": name})
    return out


def _load_game_names(ds, stadium_id: str | None) -> list[tuple[str, str]]:
    """(game_name, discipline_id) for status=1, optional stadium filter."""
    if stadium_id:
        df = ds.query(
            "SELECT DISTINCT game_name, discipline_id FROM re_tb_regular_disciplines "
            "WHERE status = 1 AND stadium_id = ? ORDER BY LENGTH(game_name) DESC;",
            (stadium_id,),
        )
    else:
        df = ds.query(
            "SELECT DISTINCT game_name, discipline_id FROM re_tb_regular_disciplines "
            "WHERE status = 1 ORDER BY LENGTH(game_name) DESC;"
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


def _match_stadium(qn: str, stadiums: list[dict[str, str]]) -> dict[str, str] | None:
    for s in stadiums:
        name_l = s["stadium_name"].lower()
        if name_l and name_l in qn:
            return s
    names = [s["stadium_name"] for s in stadiums]
    tokens = re.findall(r"[a-z0-9]+", qn)
    for t in tokens:
        if len(t) < 4:
            continue
        hit = difflib.get_close_matches(t, [n.lower() for n in names], n=1, cutoff=0.82)
        if hit:
            for s in stadiums:
                if s["stadium_name"].lower() == hit[0]:
                    return s
    return None


def _match_game(
    qn: str, pairs: list[tuple[str, str]], stadium_id: str | None, ds
) -> tuple[str, str] | None:
    for game_name, disc_id in pairs:
        gl = game_name.lower()
        if gl and gl in qn:
            if stadium_id:
                chk = ds.query(
                    "SELECT 1 FROM re_tb_regular_disciplines WHERE stadium_id = ? AND discipline_id = ? AND status = 1 LIMIT 1;",
                    (stadium_id, disc_id),
                )
                if not chk.empty:
                    return game_name, disc_id
            else:
                return game_name, disc_id
    # fuzzy token -> game_name
    pool_lower = [g[0].lower() for g in pairs]
    for t in re.findall(r"[a-z]{4,}", qn):
        hit = difflib.get_close_matches(t, pool_lower, n=1, cutoff=0.75)
        if hit:
            for game_name, disc_id in pairs:
                if game_name.lower() == hit[0]:
                    return game_name, disc_id
    return None


def _intent_fee(qn: str) -> bool:
    # Exclude bare "payment" — avoids "payment status" / portal questions being treated as fee lookup
    return bool(
        re.search(
            r"\b(fee|fees|cost|price|charges?|how much|rupees?|rs\.?|₹)\b",
            qn,
            re.I,
        )
    )


def _intent_age(qn: str) -> bool:
    return bool(
        re.search(
            r"\b(age|ages|criteria|eligible|eligibility|min(imum)?\s*age|max(imum)?\s*age|age\s*limit|years?\s*old)\b",
            qn,
            re.I,
        )
    )


def _intent_incharge(qn: str) -> bool:
    return bool(
        re.search(
            r"\b(incharge|in-charge|coordinator|official|contact|whom\s+to\s+call|phone)\b",
            qn,
            re.I,
        )
    )


def _intent_list_stadiums(qn: str) -> bool:
    return bool(re.search(r"\b(stadium|stadiums|venue|venues)\b", qn, re.I)) and bool(
        re.search(r"\b(list|all|which|show|names?|available)\b", qn, re.I)
    )


def _intent_disciplines_at(qn: str) -> bool:
    return bool(re.search(r"\b(sports?|disciplines?|games?)\b", qn, re.I)) and bool(
        re.search(r"\b(at|in)\b", qn, re.I)
    )


def _known_game_mentioned(qn: str, pairs: list[tuple[str, str]]) -> bool:
    for game_name, _ in pairs:
        if game_name.lower() in qn:
            return True
    return False


def _fee_summary_row(ds, stadium_id: str, game_id: str) -> dict[str, Any]:
    q = """
SELECT (under_admin_fee + under_monthly_fee) AS nu,
       (above_admin_fee + above_monthly_fee) AS na,
       under_monthly_fee AS eu,
       above_monthly_fee AS ea
FROM re_tb_regular_fee_master
WHERE stadium_id = ? AND game_id = ?
ORDER BY id ASC
LIMIT 1
"""
    df = ds.query(q, (stadium_id, game_id))
    if df.empty:
        return {}
    r = df.iloc[0].to_dict()
    return {
        "new_u": r.get("nu"),
        "new_a": r.get("na"),
        "ex_u": r.get("eu"),
        "ex_a": r.get("ea"),
    }


def _markdown_table_all_stadiums_for_game(ds, game_id: str, lang: str) -> str:
    """Readable fee + age breakdown per stadium (not a wide markdown table)."""
    sql = """
SELECT f.stadium_id, s.stadium_name AS stadium,
       MIN(f.min_age) AS min_age,
       MAX(f.max_age) AS max_age
FROM re_tb_regular_fee_master f
JOIN re_tb_stadiums s ON s.id = f.stadium_id
WHERE f.game_id = ?
GROUP BY f.stadium_id, s.stadium_name
ORDER BY s.stadium_name
"""
    try:
        df = ds.query(sql, (game_id,))
    except Exception:
        return err_no_data(lang)
    if df.empty:
        return err_no_data(lang)
    parts: list[str] = [
        _t("TXT_RT_FEE_MULTI_INTRO", lang),
        "",
    ]
    for _, row in df.iterrows():
        st_name = row.get("stadium", "—")
        sid = str(row.get("stadium_id", "")).strip()
        if not sid:
            continue
        fees = _fee_summary_row(ds, sid, game_id)
        mn, mx = row.get("min_age", "—"), row.get("max_age", "—")
        parts.append(f"### {st_name}")
        parts.append(f"- **{_t('TXT_RT_LBL_AGE_RANGE', lang)}** {mn} – {mx}")
        parts.append(
            f"- **{_t('TXT_RT_LBL_NEW_PARTICIPANT', lang)}** "
            f"{_t('TXT_RT_LBL_BELOW_14', lang)} ₹{_fmt_rupees(fees.get('new_u'))}; "
            f"{_t('TXT_RT_LBL_14_PLUS', lang)} ₹{_fmt_rupees(fees.get('new_a'))}"
        )
        parts.append(
            f"- **{_t('TXT_RT_LBL_EXISTING_MONTHLY', lang)}** "
            f"{_t('TXT_RT_LBL_BELOW_14', lang)} ₹{_fmt_rupees(fees.get('ex_u'))}; "
            f"{_t('TXT_RT_LBL_14_PLUS', lang)} ₹{_fmt_rupees(fees.get('ex_a'))}"
        )
        parts.append("")
    parts.append(_t("TXT_RT_MULTI_STADIUM_HINT", lang))
    return "\n".join(parts).strip()


def _markdown_age_only_all_stadiums(ds, game_id: str, lang: str) -> str:
    sql = """
SELECT s.stadium_name AS stadium,
       MIN(f.min_age) AS min_age,
       MAX(f.max_age) AS max_age
FROM re_tb_regular_fee_master f
JOIN re_tb_stadiums s ON s.id = f.stadium_id
WHERE f.game_id = ?
GROUP BY f.stadium_id, s.stadium_name
ORDER BY s.stadium_name
"""
    try:
        df = ds.query(sql, (game_id,))
    except Exception:
        return err_no_data(lang)
    if df.empty:
        return err_no_data(lang)
    parts = [_t("TXT_RT_AGE_MULTI_INTRO", lang), ""]
    for _, row in df.iterrows():
        st = row.get("stadium", "—")
        mn, mx = row.get("min_age", "—"), row.get("max_age", "—")
        parts.append(f"- **{st}:** {_t('TXT_RT_LBL_MIN', lang)} {mn}, {_t('TXT_RT_LBL_MAX', lang)} {mx}")
    parts.append("")
    parts.append(_t("TXT_RT_MULTI_STADIUM_HINT", lang))
    return "\n".join(parts).strip()


def try_answer_regular_trainee_nl(raw_query: str, session_data: dict) -> str | None:
    """
    If the query is about Regular Trainee fee/age/incharge or stadium/discipline lists,
    return a formatted answer; otherwise None (caller falls through to RAG / other handlers).
    """
    q_strip = (raw_query or "").strip()
    if not q_strip or q_strip.isdigit():
        return None

    lang = _lang(session_data)
    qn = _norm_q(q_strip)

    ds = _ds()
    stadiums = _load_stadiums(ds)
    if not stadiums:
        return None

    want_fee = _intent_fee(qn)
    want_age = _intent_age(qn)
    want_incharge = _intent_incharge(qn)
    want_list_st = _intent_list_stadiums(qn)
    want_disc_at = _intent_disciplines_at(qn)

    pairs_all = _load_game_names(ds, None)
    if not any([want_fee, want_age, want_incharge, want_list_st, want_disc_at]) and not _known_game_mentioned(
        qn, pairs_all
    ):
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

    game_hit = _match_game(qn, pairs_all, stadium_id_res, ds)
    gid_sess = session_data.get("game_id")
    gname_sess = session_data.get("game_name")
    if game_hit:
        game_name_res, game_id_res = game_hit
    elif gid_sess and gname_sess:
        game_name_res, game_id_res = str(gname_sess), str(gid_sess)
    else:
        game_name_res, game_id_res = None, None

    # --- list stadiums ---
    if want_list_st and not (want_fee or want_age or want_incharge):
        hdr = "🏟️ **Regular Trainee — stadiums**\n\n"
        body = "\n".join(f"- **{s['stadium_name']}**" for s in stadiums)
        return hdr + body

    # --- disciplines at stadium ---
    if want_disc_at:
        if not stadium_pick:
            return (
                "Please name which **stadium** (or pick one from the menu: Disciplines / Venues).\n\n"
                + "Example: *What sports are at L.B Stadium?*"
            )
        plist = _load_game_names(ds, stadium_pick["id"])
        if not plist:
            return err_no_data(lang)
        hdr = f"📌 **Sports at {stadium_pick['stadium_name']}**\n\n"
        body = "\n".join(f"- **{g[0]}**" for g in plist)
        return hdr + body

    if not (want_fee or want_age or want_incharge):
        return None

    if not game_id_res:
        return (
            "Please name the **sport / discipline** (e.g. Handball), or choose it from the menu.\n\n"
            + "Example: *What is the fee for Handball at L.B Stadium?*"
        )

    merged = {
        **session_data,
        "stadium_id": stadium_id_res,
        "stadium_name": stadium_pick["stadium_name"] if stadium_pick else session_data.get("stadium_name", ""),
        "game_id": game_id_res,
        "game_name": game_name_res or session_data.get("game_name", ""),
    }

    if not stadium_id_res:
        if want_incharge:
            return (
                "Incharge details depend on the **stadium** and **sport**. "
                "Please include the stadium, e.g. *Who is the incharge for Handball at L.B Stadium?*\n\n"
                "Or use the menu: **Venues & Officials** → select stadium → select sport."
            )
        title = f"## {game_name_res or 'Discipline'}\n\n"
        if want_age and not want_fee:
            return title + _markdown_age_only_all_stadiums(ds, game_id_res, lang)
        return title + _markdown_table_all_stadiums_for_game(ds, game_id_res, lang)

    blocks: list[str] = []
    if want_age:
        blocks.append(format_age_answer(merged, lang))
    if want_fee:
        blocks.append(format_fee_answer(merged, lang))
    if want_incharge:
        blocks.append(format_incharge_answer(merged, lang))

    if not blocks:
        return None

    ctx = ""
    if stadium_pick and game_name_res:
        ctx = f"**{game_name_res}** — **{stadium_pick['stadium_name']}**\n\n"
    return ctx + "\n\n".join(blocks)
