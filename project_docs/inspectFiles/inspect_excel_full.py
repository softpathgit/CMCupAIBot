
import pandas as pd
import os

FILES = [
    r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot\data\new data\MEO_Details.xlsx",
    r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot\data\new data\MANDAL LEVEL CLUSTER INCHARGE NAME & PH.NO.xlsx",
    r"c:\Users\Rishabh\Desktop\RISHABH AI LEARNING\rag-chatbot\data\new data\DistrictWiseClusters.xlsx"
]

def inspect_columns():
    for f in FILES:
        if os.path.exists(f):
            print(f"\n--- FILE: {os.path.basename(f)} ---")
            try:
                df = pd.read_excel(f)
                print("Columns:", list(df.columns))
                print(df.head(3))
            except Exception as e:
                print(f"Error reading {f}: {e}")
        else:
            print(f"File not found: {f}")

if __name__ == "__main__":
    inspect_columns()
