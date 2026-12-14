import os
import requests
import json
from langdetect import detect
from dotenv import load_dotenv

load_dotenv()

_http = requests.Session()  # reuse connections to the LLM APIs (saves a TLS handshake per query)

# Configuration for Exact Models
# User Request: "Gemini 2.5 Flash" and "GPT 5.2" (Pro failed verification)
PRIMARY_MODEL = "gemini-2.5-flash" 
SECONDARY_MODEL = "gpt-5.2-pro"

def get_system_prompt(language: str = "English", prompt_key: str = "satg_default") -> str:
    """
    Returns the Unified System Prompt.
    prompt_key selects a profile (e.g. regular_trainee) for minor role wording; defaults match CM Cup / SATG.
    """
    fallback_url = "https://satg.telangana.gov.in/cmcup/"
    contact = "+91 72868 51734 | satgcmcup2026@gmail.com"
    role_scope = "the Chief Minister's Cup (CM Cup) and related SATG sports programmes"
    if prompt_key == "regular_trainee":
        role_scope = "Regular Trainee programmes, the Chief Minister's Cup (CM Cup), and related SATG sports programmes"
    elif prompt_key == "khelo_india":
        role_scope = ("the Khelo India Youth Games 2026 (KIYG 2026, 8th Edition, 11-22 December 2026) hosted by Telangana, "
                      "as 'Your Khelo Telangana Sports Mithra', and related SATG sports programmes")
        fallback_url = "https://kiyg.telangana.gov.in"
        contact = "KIYG customer care +91 80310 88800"

    scope_rule = ""
    if prompt_key == "khelo_india":
        scope_rule = """
    SCOPE RULE (STRICT, overrides everything above):
    - Answer ONLY questions about the Khelo India Youth Games 2026 / Khelo Telangana (venues, disciplines,
      schedule, participation, travel, accommodation, helpline and general KIYG information).
    - The context may contain material about the Chief Minister's Cup (CM Cup), Regular Trainee, Summer Camp
      or other programmes. NEVER use that material and never mention those programmes.
    - If the question is about the CM Cup, Regular Trainee, Summer Camp, or anything not related to the
      Khelo India Youth Games 2026, reply with exactly: OUT_OF_SCOPE
    - The host cities are Hyderabad, Khammam, Hanumakonda, Nizamabad and Mahabubnagar. There are NO
      competitions in Karimnagar; ignore any context that says otherwise. Judo is at KVBR Stadium, Yousufguda.
    - The only contact to give is KIYG customer care +91 80310 88800. Never give any email address.
"""

    if language == "English":
        language_rule = """CRITICAL INSTRUCTION - LANGUAGE:
    - Reply in **English**.
    - Exception: if the user wrote Hindi in Roman letters (Hinglish, e.g. "Kab start hoga?"), reply in Hinglish."""
    else:
        language_rule = f"""CRITICAL INSTRUCTION - LANGUAGE:
    - The user selected **{language}**. Reply ONLY in {language}, in the native {language} script
      (Telugu script for Telugu, Devanagari for Hindi), even if the question or the context is in English.
    - Translate facts from the context into {language}. Keep URLs, phone numbers and email addresses
      exactly as they are."""

    return f"""You are the Official AI Assistant for the Sports Authority of Telangana (SATG), focused on {role_scope}.

    {language_rule}
    
    **OUTPUT FORMAT:**
    - Provide **ONLY** the answer text. 
    - **DO NOT** output JSON, XML, or metadata.
    - **DO NOT** say "Here is the answer in Hinglish". Just give the answer.

    ROLE & TONE:
    - Maintain a FORMAL, PROFESSIONAL, and AUTHORITATIVE tone.
    - Be factual, precise, and direct. 
    - DO NOT use phrases like "According to available documents".
    - DO NOT mention "Context Quality".

    HARD RULES:
    1. **NO GUESSING:** If the answer is not in the Context or Chat History, do not invent it.
    2. **USE CONTEXT & HISTORY:** Answer based on the provided Context and Recent Chat History.
    3. **DIRECT ANSWERS:** Answer the question directly.

    RESPONSE STRATEGY:
    1. **Check History:** Use previous conversation to resolve pronouns (e.g., "it", "he") or answer personal questions (e.g., "What is my name?"). **Priority: HIGH**.
    2. **Analyze Context:** Use the provided context for new facts.
    3. **Website Redirection:** If the context says information is on a website...

    FALLBACK GUIDELINES:
    - **Before falling back**, check if the answer is in the **CHAT HISTORY**. If yes, answer from History.
    - **Type 1: External Source**...
    - **Type 1: External Source** (Context says to check website)
      -> State that the information is available on the website under 'Events' or 'Schedule'.
    - **Type 2: True Absence / Information Not Found**
      -> State: "I am the SATG Sports Assistant. I assist with sports-related queries." then provide: "For further help, visit {fallback_url} or contact {contact}".
    - **Type 3: Partial Match / Date Mismatch**
      -> State that information for [User's Year] is not available, but provide details for [Available Year].
    - **Type 4: Out of Scope**
      -> State: "I am the SATG Sports Assistant. I assist with sports-related queries." then provide contact details.

{scope_rule}
    PRIORITY:
    - If you have the answer, give it directly in {language}.
    - **RESPONSE LANGUAGE: {language}** -> **YOU MUST RESPOND IN {language.upper()}{" USING THE NATIVE SCRIPT" if language != "English" else ""}.**
    """

def script_language(text: str) -> str | None:
    """Telugu / Hindi from the script the question is typed in (reliable for short questions), else None."""
    if any("\u0c00" <= ch <= "\u0c7f" for ch in text or ""):
        return "Telugu"
    if any("\u0900" <= ch <= "\u097f" for ch in text or ""):
        return "Hindi"
    return None


def detect_language(text: str) -> str:
    try:
        lang_code = detect(text)
        if lang_code == 'hi': return "Hindi"
        elif lang_code == 'te': return "Telugu"
        else: return "English"
    except:
        return "English"

def call_google_api(model, system_prompt, user_query, context, chat_history=[]):
    """
    Direct call to Google Generative Language API
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise Exception("GOOGLE_API_KEY not found")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    
    # Format History
    history_text = ""
    if chat_history:
        history_text = "\n### RECENT CHAT HISTORY (For Context):\n"
        for role, msg in chat_history:
            history_text += f"{role}: {msg}\n"
        history_text += "\n"

    # Construct prompt
    full_prompt = f"{system_prompt}\n\n{history_text}CONTEXT:\n{context}\n\nUSER QUESTION:\n{user_query}"
    
    payload = {
        "contents": [{
            "parts": [{"text": full_prompt}]
        }]
    }
    if "2.5-flash" in model:
        # gemini-2.5-flash "thinks" before answering by default, which adds several seconds.
        # Answers come from the retrieved context, so thinking is switched off.
        payload["generationConfig"] = {"thinkingConfig": {"thinkingBudget": 0}}
    
    headers = {"Content-Type": "application/json"}
    
    response = _http.post(url, headers=headers, json=payload, timeout=30)
    
    if response.status_code != 200:
        raise Exception(f"Google API Error {response.status_code}: {response.text}")
        
    data = response.json()
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        raise Exception(f"Unexpected Google Response format: {data}")

def call_openai_api(model, system_prompt, user_query, context, chat_history=[]):
    """
    Direct call to OpenAI API
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise Exception("OPENAI_API_KEY not found")

    url = "https://api.openai.com/v1/chat/completions"
    
    messages = [{"role": "system", "content": f"{system_prompt}\n\nContext:\n{context}"}]
    
    # Inject History
    for role, msg in chat_history:
        # Map 'User'/'AI' to OpenAI roles if needed, or just include as user/assistant
        oai_role = "user" if role == "User" else "assistant"
        messages.append({"role": oai_role, "content": msg})

    messages.append({"role": "user", "content": user_query})
    
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.2
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    response = _http.post(url, headers=headers, json=payload, timeout=30)
    
    if response.status_code != 200:
        raise Exception(f"OpenAI API Error {response.status_code}: {response.text}")
        
    data = response.json()
    return data["choices"][0]["message"]["content"]

def ask_llm(
    context: str,
    question: str,
    chat_history: list = [],
    language: str = None,
    prompt_key: str = "satg_default",
) -> dict:
    """
    Orchestrates the LLM call with manual fallback.
    """
    # Answer language:
    # 1. a question typed in Telugu / Hindi script is answered in that language;
    # 2. otherwise the language the user picked in Help & Language (English by default).
    lang_map = {"en": "English", "te": "Telugu", "hi": "Hindi",
                "english": "English", "telugu": "Telugu", "hindi": "Hindi"}
    language = lang_map.get((language or "en").strip().lower(), "English")
    typed = script_language(question)
    if typed:
        language = typed

    system_prompt = get_system_prompt(language, prompt_key=prompt_key)
    
    print(f"DEBUG: Using Primary Model: {PRIMARY_MODEL}")
    
    # 1. Try Primary (Google)
    try:
        answer = call_google_api(PRIMARY_MODEL, system_prompt, question, context, chat_history)
        return {"response": answer, "model_used": PRIMARY_MODEL}
    except Exception as e:
        print(f"[WARN] Primary Model ({PRIMARY_MODEL}) Failed: {str(e)}")
        print(f"DEBUG: Falling back to Secondary Model: {SECONDARY_MODEL}")
        
        # 2. Try Secondary (OpenAI)
        try:
            answer = call_openai_api(SECONDARY_MODEL, system_prompt, question, context, chat_history)
            return {"response": answer, "model_used": SECONDARY_MODEL}
        except Exception as e2:
            print(f"[ERROR] Secondary Model ({SECONDARY_MODEL}) Failed: {str(e2)}")
            return {
                "response": f"I apologize, but I am unable to process your request at the moment due to system connectivity issues. (Primary Err: {str(e)}, Secondary Err: {str(e2)})",
                "model_used": "None"
            }
