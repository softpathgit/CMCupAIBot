"""Khelo India 8th Edition bot: button values and nav targets (keys are lowercase)."""

from bots import menu_state as S
from bots.ki_data import (VENUES, MENU_KI_VENUES, MENU_KI_DISCIPLINES, MENU_KI_SCHEDULE, MENU_KI_HELP,
                          LANG_BUTTONS, FIRST_DAY, LAST_DAY)

KI_NAV: dict[str, dict] = {
    "bot_kheloindia": {"type": "menu", "target": S.MENU_KI_MAIN},
    "ki_1": {"type": "menu", "target": MENU_KI_VENUES},          # Venues -> one button per venue
    "ki_2": {"type": "menu", "target": MENU_KI_DISCIPLINES},     # Disciplines -> one button per sport
    "ki_3": {"type": "menu", "target": MENU_KI_SCHEDULE},        # Schedule -> one button per date
    "ki_4": {"type": "menu", "target": S.MENU_BOT_SELECT},
    "ki_help": {"type": "menu", "target": MENU_KI_HELP},           # Help & Language
}

# Help & Language -> pick a language -> Sports Mithra main menu in that language
for _value, _code, _name in LANG_BUTTONS:
    KI_NAV[_value] = {"type": "set_language", "lang": _code, "home": S.MENU_KI_MAIN}

# Venues / Disciplines -> pick a sport category -> its venues / sports
from bots.ki_data import GROUPS
for _g in GROUPS:
    KI_NAV[f"ki_vg_{_g[0]}"] = {"type": "menu", "target": f"MENU_KI_VG_{_g[0]}"}
    KI_NAV[f"ki_dg_{_g[0]}"] = {"type": "menu", "target": f"MENU_KI_DG_{_g[0]}"}

# Venues -> pick a city -> its venues (a one-venue city opens the venue directly)
from bots.ki_data import CITIES
for _c in CITIES:
    if len(_c[1]) > 1:
        KI_NAV[f"ki_vc_{_c[0]}"] = {"type": "menu", "target": f"MENU_KI_VC_{_c[0]}"}

# Tap a venue -> games held there + their schedule
for _v in [v for v in VENUES if v[3]]:
    KI_NAV[f"ki_v_{_v[0]}"] = {"type": "text", "key": f"TXT_KI_VENUE_{_v[0]}"}

# Tap a date -> every game running that day
for _d in range(FIRST_DAY, LAST_DAY + 1):
    KI_NAV[f"ki_d_{_d}"] = {"type": "menu", "target": f"MENU_KI_DAY_{_d}"}

KI_PARENT_MAP: dict[str, str] = {
    MENU_KI_SCHEDULE: S.MENU_KI_MAIN,
    **{f"MENU_KI_DAY_{_d}": MENU_KI_SCHEDULE for _d in range(FIRST_DAY, LAST_DAY + 1)},
    S.MENU_KI_MAIN: S.MENU_BOT_SELECT,
    MENU_KI_VENUES: S.MENU_KI_MAIN,
    MENU_KI_DISCIPLINES: S.MENU_KI_MAIN,
    MENU_KI_HELP: S.MENU_KI_MAIN,
    **{f"MENU_KI_VG_{_g[0]}": MENU_KI_VENUES for _g in GROUPS},
    **{f"MENU_KI_VC_{_c[0]}": MENU_KI_VENUES for _c in CITIES},
    **{f"MENU_KI_DG_{_g[0]}": MENU_KI_DISCIPLINES for _g in GROUPS},
}

# Single-bot mode (bots/registry.py SINGLE_BOT_ID): Sports Mithra is the top menu, so "Back" from it
# says "already at main menu" instead of opening the bot picker.
from bots.registry import SINGLE_BOT_ID as _SINGLE_BOT_ID
if _SINGLE_BOT_ID == "khelo_india":
    KI_PARENT_MAP.pop(S.MENU_KI_MAIN, None)

# Fixtures: Day -> sport -> fixtures (bots/ki_fixtures.py)
from bots.ki_data import KI_FX_NAV, KI_FX_PARENTS
KI_NAV.update(KI_FX_NAV)
KI_PARENT_MAP.update(KI_FX_PARENTS)

# Main menu -> Medal Tally -> states / Telangana (bots/ki_medals.py)
from bots.ki_data import KI_MT_NAV, KI_MT_PARENTS
KI_NAV.update(KI_MT_NAV)
KI_PARENT_MAP.update(KI_MT_PARENTS)
