"""Merged navigation maps, case-insensitive lookup, and parent resolution for Back."""

from __future__ import annotations

from bots import menu_state as S
from bots.cmcup_menus import CMCUP_NAV, CMCUP_PARENT_MAP
from bots.rt_menus import RT_NAV, RT_PARENT_MAP
from bots.summer_menus import SC_NAV, SC_PARENT_MAP
from bots.ki_menus import KI_NAV, KI_PARENT_MAP  # Khelo India 8th Edition


def _lower_keys(d: dict[str, dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for k, v in d.items():
        out[k.strip().lower()] = v
    return out


GLOBAL_NAV_MAP: dict[str, dict] = _lower_keys({**CMCUP_NAV, **RT_NAV, **SC_NAV, **KI_NAV})

# Single-bot mode (bots/registry.py SINGLE_BOT_ID): only Sports Mithra buttons are recognised,
# so CM Cup / Regular Trainee / Summer Camp shortcuts ("1.1", "3.2", ...) never answer.
from bots.registry import SINGLE_BOT_ID as _SINGLE_BOT_ID
if _SINGLE_BOT_ID == "khelo_india":
    GLOBAL_NAV_MAP = _lower_keys(dict(KI_NAV))

PARENT_MAP: dict[str, str] = {**CMCUP_PARENT_MAP, **RT_PARENT_MAP, **SC_PARENT_MAP, **KI_PARENT_MAP}


def lookup_nav(raw_query: str) -> dict | None:
    """Match navigation by exact string first, then lowercase (button values may be mixed case)."""
    s = raw_query.strip()
    if s in GLOBAL_NAV_MAP:
        return GLOBAL_NAV_MAP[s]
    return GLOBAL_NAV_MAP.get(s.lower())


def resolve_parent_for_back(current_state: str, session_id: str | None, session_data: dict) -> str | None:
    """Language menu parent depends on which bot home the user came from."""
    if current_state == S.MENU_LANGUAGE and session_id:
        return session_data.get(session_id, {}).get("bot_main_menu", S.MENU_MAIN)
    if session_id and current_state in (S.STATE_WAIT_PHONE, S.STATE_WAIT_ACK):
        return session_data.get(session_id, {}).get("player_status_return_menu", S.MENU_PLAYER_STATUS)
    if session_id:
        override = session_data.get(session_id, {}).get("nav_back_override")
        if override:
            return override
    return PARENT_MAP.get(current_state)


def clear_nav_overrides(session_data_for_session: dict) -> None:
    session_data_for_session.pop("nav_back_override", None)
    session_data_for_session.pop("player_status_return_menu", None)
