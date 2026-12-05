"""Request-scoped bot id for SQL / file paths (set from API session)."""

from __future__ import annotations

import contextvars
from contextlib import contextmanager
from typing import Generator

from bots.registry import DEFAULT_BOT_ID

_current_bot_id: contextvars.ContextVar[str] = contextvars.ContextVar(
    "current_bot_id", default=DEFAULT_BOT_ID
)


def get_current_bot_id() -> str:
    return _current_bot_id.get()


@contextmanager
def bot_context(bot_id: str) -> Generator[None, None, None]:
    token = _current_bot_id.set(bot_id or DEFAULT_BOT_ID)
    try:
        yield
    finally:
        _current_bot_id.reset(token)
