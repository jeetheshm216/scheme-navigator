# ✅ Groq API Setup Guide for SchemeConnect AI Chatbot

## Current Status
✅ **Groq Library**: Installed (v1.1.2) - **COMPATIBLE**
✅ **API Endpoint**: Connected at `/api/chat`
✅ **Chatbot Page**: Ready to use
⚠️ **API Key**: **NEEDS REPLACEMENT** (current key is invalid)

---

## Step 1: Get Your Free Groq API Key

1. **Visit** → https://console.groq.com
2. **Click** "Sign Up" (FREE - no credit card needed)
3. **Create Account** with your email
4. **In Console**, go to **Settings → API Keys**
5. **Click** "Create New Key"
6. **Copy** the key (starts with `gsk_`)
7. **Keep it safe** - don't share it!

---

## Step 2: Add Your API Key to `.env`

**File**: `c:\Users\Jeethesh M\Downloads\schemenavigator\schemenavigator\.env`

**Find this line:**
```
GROQ_API_KEY=your-groq-api-key-here
```

**Replace with your actual key:**
```
GROQ_API_KEY=gsk_yYourActualKeyHere...
```

---

## Step 3: Verify It's Working

**In PowerShell, run:**
```powershell
.\.venv\Scripts\Activate.ps1
python verify_groq.py
```

**Expected output:**
```
============================================================
  SchemeConnect AI — Groq API Verification
============================================================

1. API Key Status:
   ✅ API Key configured: gsk_yYourAct...
2. Model Configuration:
   ✅ Model: llama3-8b-8192
3. Testing Groq API Connection...
   ✅ Groq client initialized successfully
4. Sending test message to Groq...
   ✅ Groq API responded successfully!
   Response: [Your response here]

============================================================
  ✅ All checks passed! Groq API is ready to use.
============================================================
```

---

## Step 4: Start the App

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

Then open in your browser:
```
http://127.0.0.1:5000/chatbot
```

---

## How the Chatbot Works Now

1. **You type** a message in the chatbot
2. **API sends** to `/api/chat` endpoint with your message
3. **Groq AI** processes the message (with system prompt about Indian government schemes)
4. **Response** is sent back and displayed in the chatbot
5. **If Groq fails**, it automatically falls back to local NLP engine

---

## Chatbot Features

✅ **Multilingual Support**: English, Hindi, Tamil, Telugu
✅ **Language Auto-Detection**: Detects language from input
✅ **Context Awareness**: Remembers last 10 messages
✅ **Conversation History**: Saves chats in browser (localStorage)
✅ **Voice Input**: Click 🎙️ to speak (Chrome/Edge only)
✅ **Smart Suggestions**: Shows relevant follow-up questions

---

## Test Messages to Try

1. **English**: "How do I apply for Ayushman Bharat PM-JAY?"
2. **Hindi**: "PM किसान के लिए कौन-कौन से दस्तावेज चाहिए?"
3. **Tamil**: "PMAY வீட்டு வசதி திட்டம் பற்றி சொல்லுங்கள்"
4. **Telugu**: "నీళ్భారతం ఎలా దరఖాస్తు చేసుకోవాలి?"

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Invalid API Key" error | Check your key in `.env` - make sure it's correct |
| Chatbot doesn't respond | Run `python verify_groq.py` to check API connection |
| Getting old responses | Clear browser cache or use incognito mode |
| Voice input not working | Use Chrome or Edge browser |

---

## Files Modified

- ✅ `requirements.txt` - Updated groq version to 1.0.0+
- ✅ `.env` - Added Groq API key placeholder
- ✅ `routes/api.py` - Fixed Groq integration with proper error handling
- ✅ `templates/chatbot_page.html` - Removed auth requirement
- ✅ `verify_groq.py` - Created verification script

---

## API Endpoints Available

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/chat` | POST | Send messages to chatbot |
| `/api/search` | GET | Search schemes |
| `/api/eligibility` | POST | Check scheme eligibility |
| `/api/groq-status` | GET | Check Groq API status |
| `/api/detect-lang` | POST | Detect message language |

---

**🎉 You're all set! Enjoy SchemeConnect AI Chatbot!**
