# test_groq.py
# ============================================================
#  Run this script first to verify your Groq API key works
#  Usage:  python test_groq.py
# ============================================================

import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL   = os.getenv("GROQ_MODEL", "llama3-8b-8192")


def test_groq():
    if not GROQ_API_KEY or GROQ_API_KEY == "your-groq-api-key-here":
        print("❌  GROQ_API_KEY is not set in your .env file.")
        print("    1. Go to https://console.groq.com")
        print("    2. Sign up for free and create an API key")
        print("    3. Paste it in .env as:  GROQ_API_KEY=gsk_xxxxxxxxxxxx")
        return

    print(f"Testing Groq API with model: {GROQ_MODEL}")
    print("Sending test message...")

    try:
        from groq import Groq

        client = Groq(api_key=GROQ_API_KEY)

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
        print(f"\n✅  Groq API is working!\n")
        print(f"Model   : {GROQ_MODEL}")
        print(f"Response: {reply}")
        print(f"\nYou can now run:  python app.py")

    except ImportError:
        print("❌  groq package not installed.")
        print("    Run:  pip install groq")

    except Exception as e:
        print(f"❌  Groq API error: {e}")
        print("    Check your GROQ_API_KEY in .env and try again.")


if __name__ == "__main__":
    test_groq()