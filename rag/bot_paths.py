"""Resolve per-bot filesystem paths (knowledge files, officer lists, etc.)."""

from __future__ import annotations

import os

from bots.registry import get_bot_profile
from rag.bot_context import get_current_bot_id


def location_data_path(*relative_parts: str) -> str:
    prof = get_bot_profile(get_current_bot_id())
    base = prof.location_data_dir
    return os.path.join(base, *relative_parts)
