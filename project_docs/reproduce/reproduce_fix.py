import sys
import os

# Ensure we can import from the project root
sys.path.append(os.getcwd())

from api.main import extract_plain_text

def test_extraction():
    # The problematic response structure identified in the issue
    # It's a string representation of a dict, or a dict itself
    bad_response_dict = {
        'response': 'I am the SATG Sports Assistant. I assist with sports-related queries.', 
        'model_used': 'gemini-2.5-flash'
    }
    
    bad_response_str = "{'response': 'I am the SATG Sports Assistant. I assist with sports-related queries.', 'model_used': 'gemini-2.5-flash'}"

    expected_text = "I am the SATG Sports Assistant. I assist with sports-related queries."

    print("--- Testing Dictionary Input ---")
    extracted_from_dict = extract_plain_text(bad_response_dict)
    print(f"Input: {bad_response_dict}")
    print(f"Extracted: {extracted_from_dict}")
    
    if expected_text in extracted_from_dict:
        print("✅ SUCCESS (Dict)")
    else:
        print(f"❌ FAILURE (Dict): Expected to contain '{expected_text}'")

    print("\n--- Testing String Input ---")
    extracted_from_str = extract_plain_text(bad_response_str)
    print(f"Input: {bad_response_str}")
    print(f"Extracted: {extracted_from_str}")

    if expected_text in extracted_from_str:
        print("✅ SUCCESS (String)")
    else:
        print(f"❌ FAILURE (String): Expected to contain '{expected_text}'")

if __name__ == "__main__":
    test_extraction()
