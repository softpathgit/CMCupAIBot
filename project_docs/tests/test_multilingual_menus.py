import asyncio
import sys
import os

sys.path.append(os.getcwd())

from api.main import process_user_query, SESSION_DATA, SESSION_STATE, MENU_MAIN

async def test_all_languages():
    languages = {
        "1": {"code": "en", "welcome_snippet": "Welcome", "schedule_btn": "Schedules"},
        "2": {"code": "te", "welcome_snippet": "స్వాగతం", "schedule_btn": "షెడ్యూల్స్"},
        "3": {"code": "hi", "welcome_snippet": "स्वागत", "schedule_btn": "अनुसूचियां"}
    }

    # Menus to navigate (Digit -> Expected Snippet or Key)
    # 2: Sports -> 2: Schedules -> Back -> 3: Venues -> Back
    # This is a sample workflow to traversing depth.
    
    # Simple navigation path:
    # 1. Main Menu
    # 2. Option 2 (Sports)
    # 3. Option 2 (Schedules)
    # 4. Back
    # 5. Back (to Main)
    # 6. Option 5 (Help)
    # 7. Option 1 (Helpline)
    
    for opt, lang_meta in languages.items():
        lang_code = lang_meta["code"]
        print(f"\n🔵 --- TESTING LANGUAGE: {lang_code.upper()} ---")
        
        session_id = f"test_{lang_code}_user"
        
        # 0. Set Language via proper flow
        SESSION_STATE[session_id] = MENU_MAIN
        SESSION_DATA[session_id] = {} # Reset
        
        # Manually force language first (simulating selection menu if we were there)
        # But easier: Just set it directly in session or use the Lang Menu flow.
        # Let's use the Lang Menu flow to be 100% realistic.
        
        # Assume start
        await process_user_query("Hi", session_id)
        
        # Navigate to Language Menu: 5 -> 3
        await process_user_query("5", session_id) 
        await process_user_query("3", session_id)
        
        # Select Language
        resp = await process_user_query(opt, session_id) 
        text = resp.get("text", "")
        
        # Check specific welcome message
        expected = lang_meta["welcome_snippet"]
        if expected in text:
            print(f"✅ Main Menu Loaded in {lang_code}")
        else:
            print(f"❌ FAIL: Main Menu text mismatch. Got: {text[:50]}...")
            continue

        # 1. Test Sports Menu (2)
        resp = await process_user_query("2", session_id)
        text = resp.get("text", "")
        # Should contain "Disciplines" or "Schedules"
        if lang_code == "en" and "Disciplines" in text: print(f"✅ Sports Menu OK ({lang_code})")
        elif lang_code == "te" and "క్రీడలు" in text: print(f"✅ Sports Menu OK ({lang_code})")
        elif lang_code == "hi" and "खेल" in text: print(f"✅ Sports Menu OK ({lang_code})")
        else: print(f"⚠️ Warning: Sports Menu text check failed: {text[:30]}...")

        # 2. Test Schedules (2) [Nested]
        resp = await process_user_query("2", session_id)
        text = resp.get("text", "")
        # Should contain "Tournament Schedule"
        if lang_code == "en" and "Tournament" in text: print(f"✅ Schedule Menu OK ({lang_code})")
        elif lang_code == "te" and "టోర్నమెంట్" in text: print(f"✅ Schedule Menu OK ({lang_code})")
        elif lang_code == "hi" and "टूर्नामेंट" in text: print(f"✅ Schedule Menu OK ({lang_code})")
        else: print(f"⚠️ Warning: Schedule Menu text check failed: {text[:30]}...")
        
        # 3. Test Back
        await process_user_query("back", session_id) # Back to Sports
        await process_user_query("back", session_id) # Back to Main
        
        # 4. Test Help -> Helpline (5 -> 1)
        await process_user_query("5", session_id)
        resp = await process_user_query("1", session_id) # Helpline
        text = resp.get("text", "")
        
        if "7286851734" in text:
             print(f"✅ Helpline Logic OK ({lang_code})")
        else:
             print(f"❌ FAIL: Helpline Number missing in {lang_code}")

    print("\n🏁 Multilingual Stress Test Complete.")

if __name__ == "__main__":
    asyncio.run(test_all_languages())
