import os
from dotenv import load_dotenv
import sys

print(f"Python executable: {sys.executable}")

try:
    import google.generativeai as genai
    print("✅ google.generativeai is installed")
except ImportError as e:
    print(f"❌ google.generativeai is NOT installed: {e}")

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
print(f"API Key present: {bool(api_key)}")
if api_key:
    print(f"API Key length: {len(api_key)}")
    print(f"API Key starts with: {api_key[:4]}...")
    print(f"API Key is placeholder: {api_key == 'AIzaSyBleUNeSH8O523UV4r_0xeG9ZhX6NFEnH0'}")
else:
    print("API Key is None")
