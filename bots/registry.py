from __future__ import annotations

import os

from bots.profile import BotProfile

DEFAULT_BOT_ID = "cmcup"

# Collection names can be overridden per deployment via env (defaults preserve current behavior).
_CMCUP_COLLECTION = os.getenv("RAG_COLLECTION_CMCUP", "rag_knowledge_base_gemini")
_REGULAR_COLLECTION = os.getenv("RAG_COLLECTION_REGULAR", "rag_knowledge_base_regular")

BOT_PROFILES: dict[str, BotProfile] = {
    "cmcup": BotProfile(
        bot_id="cmcup",
        display_name="CM Cup",
        qdrant_collection=_CMCUP_COLLECTION,
        csv_dir=os.getenv("CMCUP_CSV_DIR", "data/csvs"),
        location_data_dir=os.getenv("CMCUP_LOCATION_DATA_DIR", "data/new data"),
        prompt_key="satg_default",
    ),
    "regular_trainee": BotProfile(
        bot_id="regular_trainee",
        display_name="Regular Trainee",
        qdrant_collection=_REGULAR_COLLECTION,
        csv_dir=os.getenv("REGULAR_CSV_DIR", "data/re_csvs"),
        location_data_dir=os.getenv("REGULAR_LOCATION_DATA_DIR", "data/new data"),
        prompt_key="regular_trainee",
    ),
    "summer_camp": BotProfile(
        bot_id="summer_camp",
        display_name="Summer Camp",
        qdrant_collection=_REGULAR_COLLECTION,
        csv_dir=os.getenv("SUMMER_CAMP_CSV_DIR", "data/sc_csvs"),
        location_data_dir=os.getenv("SUMMER_CAMP_LOCATION_DATA_DIR", "data/new data"),
        prompt_key="regular_trainee",
    ),
        "khelo_india": BotProfile(
        bot_id="khelo_india",
        display_name="Your Khelo Telangana Sports Mithra",
        qdrant_collection=os.getenv("RAG_COLLECTION_KHELO_INDIA", _REGULAR_COLLECTION),
        csv_dir=os.getenv("KHELO_INDIA_CSV_DIR", "data/ki_csvs"),
        location_data_dir=os.getenv("KHELO_INDIA_LOCATION_DATA_DIR", "data/new data"),
        prompt_key="regular_trainee",
    ),
}


def get_bot_profile(bot_id: str | None) -> BotProfile:
    if not bot_id or bot_id not in BOT_PROFILES:
        return BOT_PROFILES[DEFAULT_BOT_ID]
    return BOT_PROFILES[bot_id]


def resolve_session_bot_id(session_data: dict | None) -> str:
    if not session_data:
        return DEFAULT_BOT_ID
    return session_data.get("bot_id") or DEFAULT_BOT_ID
