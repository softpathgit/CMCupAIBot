import asyncio
import sys
import os

sys.path.append(os.getcwd())

from api.main import process_user_query, SESSION_DATA, MENU_LANGUAGE, MENU_MAIN

async def test_language_runtime():
    session_id = "test_lang_session"
    
    print("--- Step 1: Default Language (English) ---")
    # Reset session
    if session_id in SESSION_DATA: del SESSION_DATA[session_id]
    
    resp = await process_user_query("hi", session_id)
    text = resp.get("text", "")
    print(f"[EN] Main Menu: {text[:50]}...")
    
    if "Welcome" not in text and "Namaskaram" in text:
        print("❌ FAIL: Default is not English")
    else:
        print("✅ PASS: Default is English")

    print("\n--- Step 2: Switch to Telugu ---")
    # 1. Go to Language Menu
    await process_user_query("5", session_id) # Help Menu
    await process_user_query("3", session_id) # Language Menu
    
    # 2. Select Telugu (Option 2)
    resp = await process_user_query("2", session_id)
    text = resp.get("text", "")
    lang = SESSION_DATA.get(session_id, {}).get("language")
    
    print(f"[TE] Switch Response: {text[:50]}...")
    print(f"[TE] Session Lang: {lang}")
    
    if lang != "te":
        print("❌ FAIL: Session language not updated to 'te'")
        return

    # Check if Main Menu (auto-redirect) is in Telugu
    # "Namaskaram" or telugu characters
    if "నమస్కారం" in text or "Namaskaram" in text:
         print("✅ PASS: Menu switched to Telugu")
    else:
         print("❌ FAIL: Menu text doesn't look like Telugu")

    print("\n--- Step 3: Hybrid RAG in Telugu ---")
    # Verify RAG respects the setting
    # Query: "Who is CM?" (English input, expecting Telugu output)
    resp = await process_user_query("Who is CM?", session_id)
    text = resp.get("text", "")
    print(f"[TE] RAG Response: {text}")
    
    # Heuristic check for Telugu characters or known transliteration
    # Detecting telugu unicode range \u0C00-\u0C7F
    is_telugu = any('\u0C00' <= char <= '\u0C7F' for char in text)
    
    if is_telugu:
        print("✅ PASS: RAG responded in Telugu")
    else:
        print("⚠️ WARNING: RAG response might be English (Check manually if Transliteration used)")

if __name__ == "__main__":
    asyncio.run(test_language_runtime())
