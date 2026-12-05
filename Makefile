.PHONY: ingest-cmcup ingest-regular ingest-test

# Per-bot Qdrant ingestion (collection + optional paths from bots/registry.py / env).
ingest-cmcup:
	INGEST_BOT_ID=cmcup python ingest_full_gemini.py

ingest-regular:
	INGEST_BOT_ID=regular_trainee python ingest_full_gemini.py

ingest-test:
	INGEST_BOT_ID=cmcup python ingest_full_gemini.py --test
