"""Summer Camp bot: navigation (merged after CM Cup / RT so `bot_summer` overrides coming-soon)."""

from bots import menu_state as S

SC_NAV: dict[str, dict] = {
    "bot_summer": {"type": "menu", "target": S.MENU_SUMMER_MAIN},
}

SC_PARENT_MAP: dict[str, str] = {
    S.MENU_SUMMER_MAIN: S.MENU_BOT_SELECT,
    S.MENU_SC_HELP: S.MENU_SUMMER_MAIN,
    S.MENU_SC_RE_STADIUM: S.MENU_SUMMER_MAIN,
    S.MENU_SC_RE_DISCIPLINE: S.MENU_SC_RE_STADIUM,
    S.MENU_SC_RE_DISC_OPTS: S.MENU_SC_RE_DISCIPLINE,
}
