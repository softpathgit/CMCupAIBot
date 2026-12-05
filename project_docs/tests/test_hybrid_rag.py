import asyncio
import sys
import os

# Ensure project root is in path
sys.path.append(os.getcwd())

from api.main import process_user_query, SESSION_STATE, MENU_SCHEDULE_GAME_SEARCH, MENU_OFFICERS

async def test_hybrid_flow():
    session_id = "test_hybrid_session"
    
    print("--- Test 1: Schedule Search Menu ---")
    # 1. Force state to Schedule Search
    SESSION_STATE[session_id] = MENU_SCHEDULE_GAME_SEARCH
    
    # 2. Ask a random RAG question
    query = "Who is the Chief Minister?"
    print(f"State: {SESSION_STATE[session_id]}")
    print(f"Query: {query}")
    
    resp = await process_user_query(query, session_id)
    text = resp.get("text", "")
    print(f"Response: {text[:100]}...")
    
    if "Could not find specific matches" in text:
        print("❌ FAIL: Blocked by Menu Interceptor")
    else:
        print("✅ PASS: Fell through (potentially to RAG)")

    print("\n--- Test 2: Officers Menu ---")
    # 1. Force state to Officers
    SESSION_STATE[session_id] = MENU_OFFICERS
    
    # 2. Ask a random RAG question
    query = "Where is the Kabaddi venue?"
    print(f"State: {SESSION_STATE[session_id]}")
    print(f"Query: {query}")
    
    resp = await process_user_query(query, session_id)
    text = resp.get("text", "")
    print(f"Response: {text[:100]}...")
    
    if "couldn't find a cluster" in text:
        print("❌ FAIL: Blocked by Menu Interceptor")
    else:
        print("✅ PASS: Fell through (potentially to RAG)")

if __name__ == "__main__":
    asyncio.run(test_hybrid_flow())
