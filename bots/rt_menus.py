"""Regular Trainee bot: button values and nav targets (keys are lowercase)."""

from bots import menu_state as S

RT_NAV: dict[str, dict] = {
    "bot_regular": {"type": "menu", "target": S.MENU_REGULAR_MAIN},
    # Legacy aliases (numeric main menu is preferred)
    "rt_1": {"type": "menu", "target": S.MENU_RT_REG_FAQ},
    "rt_2": {"type": "regular_re_stadium", "re_flow": "disciplines"},
    "rt_3": {"type": "regular_re_stadium", "re_flow": "venues"},
    "rt_4": {"type": "text", "key": "TXT_RT_PAYMENT_ID"},
    "rt_5": {"type": "menu", "target": S.MENU_RT_HELP},
    # Registration shortcuts
    "rt_1.1": {"type": "text", "key": "TXT_RT_REG_HOWTO"},
    "rt_1.2": {"type": "text", "key": "TXT_RT_REG_ELIG"},
    "rt_1.3": {"type": "text", "key": "TXT_RT_REG_DOCS"},
    "rt_1.4": {"type": "text", "key": "TXT_RT_REG_FAQ_BLOCK"},
    "rt_1.5": {"type": "menu", "target": S.MENU_REGULAR_MAIN},
}

RT_PARENT_MAP: dict[str, str] = {
    S.MENU_REGULAR_MAIN: S.MENU_BOT_SELECT,
    S.MENU_RT_REG_FAQ: S.MENU_REGULAR_MAIN,
    S.MENU_RT_HELP: S.MENU_REGULAR_MAIN,
    S.MENU_RT_RE_STADIUM: S.MENU_REGULAR_MAIN,
    S.MENU_RT_RE_DISCIPLINE: S.MENU_RT_RE_STADIUM,
    S.MENU_RT_RE_DISC_OPTS: S.MENU_RT_RE_DISCIPLINE,
}
