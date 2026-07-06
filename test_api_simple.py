#!/usr/bin/env python3
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-8b-8192")

print(f"API Key: {GROQ_API_KEY[:20]}...")
print(f"Model: {GROQ_MODEL}")

try:
    from groq import Groq
    print("✅ Groq imported")
    
    # Test minimal initialization
    print("Creating client...")
    client = Groq(api_key=GROQ_API_KEY)
    print("✅ Client created")
    
    # Test chat completion
    print("Sending message...")
    message = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": "What is Ayushman Bharat?"}]
    )
    print(f"✅ Success! Response: {message.choices[0].message.content[:100]}")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
