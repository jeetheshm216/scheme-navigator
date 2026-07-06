# routes/api.py
# ============================================================
#  JSON API — Chatbot (Groq), Search, Eligibility
# ============================================================

import os
import uuid
from datetime import datetime
from flask import Blueprint, request, jsonify, session
from flask_login import current_user
from database.mongo import schemes
from ml.chatbot_engine import generate_response, detect_language
from ml.eligibility_model import predict_eligibility

api_bp = Blueprint("api", __name__)


# ── Groq API call ─────────────────────────────────────────────
def call_groq(messages: list, lang: str):
    groq_key   = os.getenv("GROQ_API_KEY", "")
    groq_model = os.getenv("GROQ_MODEL", "llama3-8b-8192")

    if not groq_key or groq_key in ("", "your-groq-api-key-here"):
        print(f"[Groq] API key not configured")
        return None

    try:
        from groq import Groq
        import groq
    except ImportError:
        print("[Groq error] Failed to import groq SDK")
        return None

    try:
        # Initialize Groq client
        print(f"[Groq] Initializing client with model: {groq_model}")
        client = Groq(api_key=groq_key)

        lang_name = {"en": "English", "ta": "Tamil", "hi": "Hindi", "te": "Telugu"}.get(lang, "English")

        system_prompt = f"""You are SchemeConnect AI, the official assistant for Indian government schemes.
Help citizens find, understand, and apply for Central and State government welfare schemes.

RULES:
- Always respond in {lang_name}. Language code: {lang}
- Be concise and practical (max 200 words)
- Always mention the official website when relevant
- Format clearly with bullet points and emoji when appropriate
- For application steps, number them clearly

KEY SCHEMES TO KNOW:
• Ayushman Bharat PM-JAY → pmjay.gov.in, helpline 14555 (₹5L health cover)
• PM Kisan → pmkisan.gov.in, helpline 155261 (₹6000/yr to farmers)
• PMAY Housing → pmaymis.gov.in, helpline 1800-11-6163 (home loan subsidy)
• NSP Scholarships → scholarships.gov.in, helpline 0120-6619540
• PM MUDRA → mudra.org.in (loans up to ₹10L for small biz)
• Ujjwala LPG → pmuy.gov.in, helpline 1906 (free LPG for women)
• Skill India PMKVY → pmkvyofficial.org, helpline 1800-123-9626
• PM Fasal Bima → pmfby.gov.in (crop insurance at 2%)
• Atal Pension → npscra.nsdl.co.in (₹1K–5K/month after 60)
• Jan Dhan → pmjdy.gov.in (zero balance bank account)
• Stand Up India → standupmitra.in (loans for SC/ST/women)
• PM SVANidhi → pmsvanidhi.mohua.gov.in (street vendor loans)

If asked about APPLICATION STEPS, give numbered steps.
If asked about DOCUMENTS, give a bullet list.
If asked about ELIGIBILITY, give clear criteria."""

        print(f"[Groq] Sending {len(messages)} messages to Groq API")
        completion = client.chat.completions.create(
            model=groq_model,
            messages=[{"role": "system", "content": system_prompt}] + messages,
            temperature=0.6,
            max_tokens=400,
            stream=False,
        )
        
        reply = completion.choices[0].message.content
        print(f"[Groq] Success! Response length: {len(reply)}")
        return reply

    except getattr(groq, 'AuthenticationError', Exception) as e:
        print(f"[Groq] Authentication failed - Invalid API key")
        return None
    except Exception as e:
        print(f"[Groq error] {type(e).__name__}: {e}")
        return None


# ── Simple in-memory conversation store (no DB needed) ────────
_conversations = {}   # session_key -> list of {role, content}


# ── /api/chat ─────────────────────────────────────────────────
@api_bp.route("/chat", methods=["POST"])
def chat():
    data        = request.get_json(silent=True) or {}
    user_text   = (data.get("message") or "").strip()
    lang        = data.get("lang", "en") or "en"
    session_key = data.get("session_key") or session.get("chat_session_key")

    if not user_text:
        return jsonify({"error": "Empty message"}), 400

    # Auto-detect language if needed
    if lang == "auto":
        lang = detect_language(user_text)

    # Ensure we have a session key
    if not session_key:
        session_key = str(uuid.uuid4())
        session["chat_session_key"] = session_key

    # Get conversation history (in-memory, last 10 exchanges)
    history = _conversations.get(session_key, [])

    # Append user message
    history.append({"role": "user", "content": user_text})

    # Build messages for Groq (last 10 messages for context)
    groq_messages = history[-10:]

    # Try Groq first → fallback to local NLP engine
    print(f"[Chat API] Calling Groq with {len(groq_messages)} messages in {lang}")
    reply_text = call_groq(groq_messages, lang)
    
    if not reply_text:
        print(f"[Chat API] Groq failed, using local NLP fallback")
        result     = generate_response(user_text, lang)
        reply_text = result.get("text", "I couldn't understand that. Please try again.")
    else:
        print(f"[Chat API] Groq responded successfully with {len(reply_text)} chars")

    # Save assistant reply to history
    history.append({"role": "assistant", "content": reply_text})
    _conversations[session_key] = history[-20:]  # keep last 20 messages

    return jsonify({
        "reply":       reply_text,
        "lang":        lang,
        "session_key": session_key,
    })


# ── /api/search ───────────────────────────────────────────────
@api_bp.route("/search")
def search():
    q        = request.args.get("q", "").strip()
    category = request.args.get("category", "")

    if not q and not category:
        return jsonify([])

    mongo_filter = {"is_active": True}
    if category:
        mongo_filter["category"] = category
    if q:
        mongo_filter["$text"] = {"$search": q}

    try:
        docs = list(schemes().find(mongo_filter).limit(20))
    except Exception:
        docs = []

    return jsonify([
        {
            "id":        str(d.get("_id", "")),
            "name":      d.get("name", ""),
            "slug":      d.get("slug", ""),
            "category":  d.get("category", ""),
            "short_desc": d.get("short_desc", ""),
        }
        for d in docs
    ])


# ── /api/eligibility ──────────────────────────────────────────
@api_bp.route("/eligibility", methods=["POST"])
def eligibility_check():
    data = request.get_json(silent=True) or {}

    profile_dict = {
        "age":           int(data.get("age") or 0),
        "annual_income": float(data.get("annual_income") or 0),
        "occupation":    data.get("occupation", ""),
        "gender":        data.get("gender", ""),
        "category":      data.get("category", ""),
        "is_student":    bool(data.get("is_student")),
        "is_bpl":        bool(data.get("is_bpl")),
        "is_disabled":   bool(data.get("is_disabled")),
        "is_widow":      bool(data.get("is_widow")),
        "is_urban":      bool(data.get("is_urban")),
        "aadhaar_bank":  bool(data.get("aadhaar_bank", True)),
    }

    try:
        docs = list(schemes().find({"is_active": True}))
    except Exception:
        docs = []

    scheme_dicts = [
        {
            "id":               str(d.get("_id", "")),
            "name":             d.get("name", ""),
            "slug":             d.get("slug", ""),
            "category":         d.get("category", ""),
            "short_desc":       d.get("short_desc", ""),
            "eligibility_rule": d.get("eligibility_rule", {}),
        }
        for d in docs
    ]

    results = predict_eligibility(profile_dict, scheme_dicts)
    return jsonify([r for r in results if r["match_score"] >= 30][:10])


# ── /api/groq-status ──────────────────────────────────────────
@api_bp.route("/groq-status")
def groq_status():
    key   = os.getenv("GROQ_API_KEY", "")
    model = os.getenv("GROQ_MODEL", "llama3-8b-8192")
    configured = bool(key and key not in ("", "your-groq-api-key-here"))
    return jsonify({
        "groq_configured": configured,
        "model":           model if configured else None,
        "fallback":        "Local NLP engine" if not configured else None,
    })


# ── /api/detect-lang ──────────────────────────────────────────
@api_bp.route("/detect-lang", methods=["POST"])
def detect_lang():
    text = (request.get_json(silent=True) or {}).get("text", "")
    return jsonify({"lang": detect_language(text)})


# ── /api/apply-guide/<slug> ───────────────────────────────────
@api_bp.route("/apply-guide/<slug>")
def apply_guide(slug):
    """Return application steps, documents, and official link for wizard modal."""
    try:
        doc = schemes().find_one({"slug": slug, "is_active": True})
    except Exception:
        doc = None

    if not doc:
        return jsonify({"error": "Scheme not found"}), 404

    return jsonify({
        "name":      doc.get("name", ""),
        "slug":      slug,
        "steps":     doc.get("steps", []),
        "documents": doc.get("documents", []),
        "website":   doc.get("website", ""),
        "benefits":  doc.get("benefits", ""),
        "helpline":  doc.get("helpline", ""),
    })