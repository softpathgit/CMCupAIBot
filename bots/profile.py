from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BotProfile:
    """Per-tenant/bot runtime: structured data path, vector collection, LLM prompt variant."""

    bot_id: str
    display_name: str
    qdrant_collection: str
    csv_dir: str
    location_data_dir: str
    prompt_key: str = "satg_default"
