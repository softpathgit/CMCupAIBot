import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.main import WhatsAppChatRequest

def test_model_aliases():
    print("\n--- Testing WhatsAppChatRequest Aliases ---")
    
    # 1. Standard Fields
    d1 = {"user_message": "Hello", "phone_number": "123"}
    m1 = WhatsAppChatRequest(**d1)
    print(f"Standard: msg='{m1.user_message}', phone='{m1.phone_number}'")
    assert m1.user_message == "Hello"
    assert m1.phone_number == "123"
    
    # 2. Aliases: mobile & message
    d2 = {"message": "Hi", "mobile": "456"}
    m2 = WhatsAppChatRequest(**d2)
    print(f"Aliases (mobile/message): msg='{m2.message}', mobile='{m2.mobile}'")
    assert m2.message == "Hi"
    assert m2.mobile == "456"
    
    # 3. Aliases: waId & query
    d3 = {"query": "Status", "waId": "789"}
    m3 = WhatsAppChatRequest(**d3)
    print(f"Aliases (waId/query): query='{m3.query}', waId='{m3.waId}'")
    assert m3.query == "Status"
    assert m3.waId == "789"
    
    print("✅ Pydantic Model accepted all aliases.")
    
    # Simulate Endpoint Logic Extraction
    def extract(req):
        msg = (req.user_message or req.message or req.query or "").strip()
        sid = (req.phone_number or req.mobile or req.phone or req.waId or req.sender)
        return msg, sid
        
    print("\n--- Testing Extraction Logic ---")
    print(f"Extract 1: {extract(m1)}")
    print(f"Extract 2: {extract(m2)}")
    print(f"Extract 3: {extract(m3)}")
    
    assert extract(m1) == ("Hello", "123")
    assert extract(m2) == ("Hi", "456")
    assert extract(m3) == ("Status", "789")
    
    print("✅ Extraction logic works correctly.")

if __name__ == "__main__":
    test_model_aliases()
