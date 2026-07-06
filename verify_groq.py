#!/usr/bin/env python3
# ============================================================
#  Verify Groq API integration
#  Usage:  python verify_groq.py
# ============================================================

import os
import sys
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL   = os.getenv("GROQ_MODEL", "llama3-8b-8192")


def verify_groq():
    print("=" * 60)
    print("  SchemeConnect AI — Groq API Verification")
    print("=" * 60)
    
    # Check if API key is set
    print(f"\n1. API Key Status:")
    if not GROQ_API_KEY:
        print("   ❌ GROQ_API_KEY is not set")
        return False
    elif GROQ_API_KEY == "your-groq-api-key-here":
        print("   ❌ GROQ_API_KEY still has default value")
        return False
    else:
        masked_key = GROQ_API_KEY[:10] + "..." + GROQ_API_KEY[-10:]
        print(f"   ✅ API Key configured: {masked_key}")
    
    print(f"\n2. Model Configuration:")
    print(f"   ✅ Model: {GROQ_MODEL}")
    
    # Test Groq connection
    print(f"\n3. Testing Groq API Connection...")
    try:
        from groq import Groq
        
        client = Groq(api_key=GROQ_API_KEY)
        print("   ✅ Groq client initialized successfully")
        
        print(f"\n4. Sending test message to Groq...")
        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant for Indian government schemes.",
                },
                {
                    "role": "user",
                    "content": "In one sentence, what is Ayushman Bharat?",
                },
            ],
            temperature=0.5,
            max_tokens=100,
        )
        
        reply = completion.choices[0].message.content
        print(f"   ✅ Groq API responded successfully!")
        print(f"\n   Response: {reply}")
        
        print("\n" + "=" * 60)
        print("  ✅ All checks passed! Groq API is ready to use.")
        print("=" * 60)
        return True
        
    except ImportError:
        print("   ❌ groq package not installed")
        print("      Run: pip install groq")
        return False
        
    except Exception as e:
        print(f"   ❌ Groq API error: {type(e).__name__}")
        print(f"      Message: {str(e)}")
        print("\n" + "=" * 60)
        print("  ❌ Groq API verification failed!")
        print("=" * 60)
        return False


if __name__ == "__main__":
    success = verify_groq()
    sys.exit(0 if success else 1)
