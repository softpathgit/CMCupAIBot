import sys
import os
import asyncio
import json

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.main import process_user_query, SESSION_STATE

async def test_whatsapp_flow():
    print("📱 Testing WhatsApp Bot Logic (Venues Flow)")
    
    # Simulate WhatsApp Session ID (Phone Number)
    session_id = "919876543210"
    
    # 1. Start / Menu
    print(f"\n--- Step 1: 'menu' [Session: {session_id}] ---")
    resp1 = await process_user_query("menu", session_id)
    print(f"State: {SESSION_STATE.get(session_id)}")
    print(f"Response: {resp1.get('text')[:50]}...")
    
    # 2. Select Venues (Option 3)
    print(f"\n--- Step 2: '3' (Venues) ---")
    resp2 = await process_user_query("3", session_id)
    print(f"State: {SESSION_STATE.get(session_id)}")
    print(f"Response: {resp2.get('text')[:50]}...")
    
    if SESSION_STATE.get(session_id) != "MENU_GROUP_VENUES":
        print(f"❌ FAIL: Expected MENU_GROUP_VENUES, got {SESSION_STATE.get(session_id)}")
    else:
        print("✅ PASS: State Transition Correct")

    # 3. Select Mandal In-Charge (Option 4)
    print(f"\n--- Step 3: '4' (Mandal In-Charge) ---")
    resp3 = await process_user_query("4", session_id)
    print(f"State: {SESSION_STATE.get(session_id)}")
    print(f"Response: {resp3.get('text')[:50]}...")
    
    # The state should be STATE_WAIT_MANDAL_INCHARGE or similar from api/main.py line ~1100
    if SESSION_STATE.get(session_id) == "STATE_WAIT_MANDAL_INCHARGE":
         print("✅ PASS: Waiting for Mandal Name")
    else:
         print(f"❌ FAIL: Expected STATE_WAIT_MANDAL_INCHARGE, got {SESSION_STATE.get(session_id)}")

    # 4. Input Mandal Name "Jainad"
    print(f"\n--- Step 4: 'Jainad' ---")
    resp4 = await process_user_query("Jainad", session_id)
    print(f"State: {SESSION_STATE.get(session_id)}")
    # Should stay in wait state or return result
    
    txt = resp4.get('text', '')
    if "Jainad" in txt and "In-Charge" in txt:
        print("✅ PASS: Correctly retrieved Jainad details")
    else:
        print(f"⚠️ WARNING: Response might be missing details: {txt[:100]}")

if __name__ == "__main__":
    asyncio.run(test_whatsapp_flow())
