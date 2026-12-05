"""Khelo India 8th Edition bot: button values and nav targets (keys are lowercase)."""

from bots import menu_state as S
from bots.ki_data import VENUES, MENU_KI_VENUES, MENU_KI_DISCIPLINES, MENU_KI_SCHEDULE, FIRST_DAY, LAST_DAY

KI_NAV: dict[str, dict] = {
    "bot_kheloindia": {"type": "menu", "target": S.MENU_KI_MAIN},
    "ki_1": {"type": "menu", "target": MENU_KI_VENUES},          # Venues -> one button per venue
    "ki_2": {"type": "menu", "target": MENU_KI_DISCIPLINES},     # Disciplines -> one button per sport
    "ki_3": {"type": "menu", "target": MENU_KI_SCHEDULE},        # Schedule -> one button per date
    "ki_4": {"type": "menu", "target": S.MENU_BOT_SELECT},
}

# Tap a venue -> games held there + their schedule
for _v in VENUES:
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
}
