# ml/chatbot_engine.py
# ============================================================
#  SchemeConnect — Multilingual Chatbot NLP Engine
#
#  Layers:
#    1. Language detection      (Unicode script ranges)
#    2. Intent classification   (Linear SVC + char TF-IDF)
#    3. Named entity extraction (scheme keyword matching)
#    4. Response generation     (template + Anthropic fallback)
# ============================================================

import joblib
from pathlib import Path
from sklearn.svm import LinearSVC
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

MODEL_DIR         = Path(__file__).parent / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)
INTENT_MODEL_PATH = MODEL_DIR / "intent_classifier.pkl"

# ── Intent training data ─────────────────────────────────────
INTENT_DATA = {
    "greet": [
        "hello", "hi", "hey", "good morning", "good afternoon",
        "vanakkam", "namaste", "namaskar", "sat sri akal",
        "வணக்கம்", "नमस्ते", "నమస్కారం",
    ],
    "scheme_info": [
        "what is ayushman bharat", "tell me about pm kisan",
        "explain pmay scheme", "what is mudra yojana",
        "describe national scholarship portal", "PM-JAY details",
        "fasal bima yojana kya hai", "ujjwala yojana information",
        "atal pension scheme details", "skill india mission",
        "sukanya samriddhi yojana kya hai",
        "திட்டம் என்ன", "யோஜனா பற்றி சொல்லுங்கள்",
    ],
    "eligibility_check": [
        "am i eligible", "can i apply", "who can apply",
        "eligibility criteria", "qualification for scheme",
        "income limit for ayushman bharat", "can farmers apply for mudra",
        "pm kisan ke liye eligible hoon", "who is eligible for pmay",
        "தகுதி என்ன", "நான் தகுதியுடையவனா",
    ],
    "how_to_apply": [
        "how to apply", "application process", "where to apply",
        "kaise apply kare", "steps to apply", "how do i register",
        "online application process", "apply for pm kisan",
        "register for scholarship", "விண்ணப்பிக்கும் முறை",
        "எப்படி விண்ணப்பிக்கவும்", "दरखास्त कैसे करें",
    ],
    "documents_needed": [
        "documents required", "what documents do i need",
        "which papers are needed", "document list",
        "required documents for ayushman", "documents for scholarship",
        "aadhaar needed", "income certificate required",
        "kaun se documents chahiye", "ஆவணங்கள் என்ன",
    ],
    "scheme_search": [
        "schemes for farmers", "schemes for women",
        "scholarship for sc students", "housing scheme for poor",
        "health scheme for bpl", "loan for small business",
        "pension scheme for elderly", "schemes for disabled",
        "girl child scheme", "schemes in tamil nadu",
        "விவசாயிகளுக்கான திட்டங்கள்", "பெண்களுக்கான திட்டங்கள்",
    ],
    "status_check": [
        "application status", "check my application",
        "payment status pm kisan", "scholarship disbursement",
        "when will i get money", "track application",
        "meri application ka status kya hai",
    ],
    "helpline": [
        "helpline number", "customer care", "toll free number",
        "contact number", "how to complain", "grievance",
        "help number for pmjay", "pm kisan helpline",
        "உதவி எண்", "தொடர்பு கொள்ள",
    ],
    "goodbye": [
        "bye", "goodbye", "thanks", "thank you", "ok done",
        "dhanyawad", "shukriya", "நன்றி", "விடை", "धन्यवाद",
    ],
}

# ── Multilingual response templates ─────────────────────────
RESPONSES = {
    "greet": {
        "en": "Hello! I'm SchemeConnect AI. I can help you find schemes, check eligibility, and guide you through the application process. What would you like to know?",
        "ta": "வணக்கம்! நான் SchemeConnect AI. அரசாங்க திட்டங்கள் பற்றி தெரிந்துகொள்ள, தகுதி சரிபார்க்க மற்றும் விண்ணப்பிக்க உதவுகிறேன். என்ன தெரிந்துகொள்ள விரும்புகிறீர்கள்?",
        "hi": "नमस्ते! मैं SchemeConnect AI हूं। सरकारी योजनाओं की जानकारी, पात्रता जांच और आवेदन में मदद करता हूं। आप क्या जानना चाहते हैं?",
        "te": "నమస్కారం! నేను SchemeConnect AI. ప్రభుత్వ పథకాల గురించి తెలుసుకోవడానికి, అర్హత తనిఖీ చేయడానికి సహాయం చేస్తాను.",
    },
    "goodbye": {
        "en": "Thank you for using SchemeConnect! Good luck with your applications! 🙏",
        "ta": "SchemeConnect பயன்படுத்தியதற்கு நன்றி! விண்ணப்பங்களில் வெற்றி பெறுங்கள்! 🙏",
        "hi": "SchemeConnect उपयोग करने के लिए धन्यवाद! आवेदन में सफलता की शुभकामनाएं! 🙏",
        "te": "SchemeConnect ఉపయోగించినందుకు ధన్యవాదాలు! 🙏",
    },
    "fallback": {
        "en": "I didn't quite understand that. Try asking:\n• How to apply for Ayushman Bharat?\n• PM Kisan eligibility\n• Scholarship documents needed\n• MUDRA loan process\n• Helpline numbers",
        "ta": "புரியவில்லை. இவற்றை கேளுங்கள்:\n• ஆயுஷ்மான் பாரத் விண்ணப்பம்\n• PM கிசான் தகுதி\n• உதவித்தொகை ஆவணங்கள்\n• உதவி எண்கள்",
        "hi": "समझ नहीं आया। आप पूछ सकते हैं:\n• आयुष्मान भारत आवेदन\n• PM किसान पात्रता\n• छात्रवृत्ति दस्तावेज\n• MUDRA लोन प्रक्रिया",
        "te": "అర్థం కాలేదు. మీరు అడగవచ్చు:\n• ఆయుష్మాన్ భారత్ దరఖాస్తు\n• PM కిసాన్ అర్హత\n• స్కాలర్‌షిప్ పత్రాలు",
    },
}

SCHEME_RESPONSES = {
    "ayushman bharat": {
        "en": "Ayushman Bharat – PM-JAY provides ₹5 lakh health insurance per family per year.\n\n✅ Eligibility: Families in SECC 2011, income below ₹2.5L\n📝 How to apply: Visit pmjay.gov.in or call 14555\n📄 Documents: Aadhaar, Ration Card / SECC ID",
        "ta": "ஆயுஷ்மான் பாரத் – குடும்பத்திற்கு ஆண்டுக்கு ₹5 லட்சம் சுகாதார காப்பீடு.\n\n✅ தகுதி: SECC 2011 பட்டியலில் உள்ளவர்கள், வருமானம் ₹2.5L கீழ்\n📞 உதவி எண்: 14555\n🌐 pmjay.gov.in",
        "hi": "आयुष्मान भारत – परिवार को ₹5 लाख स्वास्थ्य बीमा प्रति वर्ष।\n\n✅ पात्रता: SECC 2011 में सूचीबद्ध परिवार, आय ₹2.5L से कम\n📞 हेल्पलाइन: 14555\n🌐 pmjay.gov.in",
    },
    "pm kisan": {
        "en": "PM Kisan Samman Nidhi gives ₹6,000/year to farmer families in 3 instalments.\n\n✅ Eligibility: Landholding farmers, not income tax payers\n📝 Register at: pmkisan.gov.in → Farmer Corner\n📞 Helpline: 155261 / 011-24300606",
        "ta": "PM கிசான் சம்மான் நிதி – விவசாயி குடும்பங்களுக்கு 3 தவணைகளில் ₹6,000/வருடம்.\n\n✅ தகுதி: நில உரிமையாளர் விவசாயிகள்\n📝 பதிவு: pmkisan.gov.in\n📞 உதவி: 155261",
        "hi": "PM किसान सम्मान निधि – किसानों को 3 किस्तों में ₹6,000/वर्ष।\n\n✅ पात्रता: भूमिधारक किसान\n📝 पंजीकरण: pmkisan.gov.in → Farmer Corner\n📞 हेल्पलाइन: 155261",
    },
    "scholarship": {
        "en": "National Scholarship Portal (NSP) is the one-stop portal for all scholarships.\n\n🎓 Visit: scholarships.gov.in\n✅ For: SC/ST/OBC/Minority/Merit students\n📄 Documents: Aadhaar, income cert, marksheet, enrollment cert\n📞 Helpline: 0120-6619540",
        "ta": "தேசிய உதவித்தொகை போர்டல் (NSP) – அனைத்து உதவித்தொகைகளுக்கும் ஒரே தளம்.\n\n🎓 இணையதளம்: scholarships.gov.in\n✅ யாருக்கு: SC/ST/OBC/சிறுபான்மை மாணவர்கள்\n📞 உதவி: 0120-6619540",
        "hi": "नेशनल स्कॉलरशिप पोर्टल (NSP) – सभी छात्रवृत्तियों का एकमात्र प्लेटफॉर्म।\n\n🎓 वेबसाइट: scholarships.gov.in\n✅ किसके लिए: SC/ST/OBC/अल्पसंख्यक छात्र\n📞 हेल्पलाइन: 0120-6619540",
    },
    "pmay": {
        "en": "PM Awas Yojana (Urban) provides credit subsidy up to ₹2.67 lakh on home loans.\n\n✅ Eligibility: No pucca house, income up to ₹18L, urban resident\n🌐 Apply at: pmaymis.gov.in\n📞 Helpline: 1800-11-6163",
        "ta": "PM ஆவாஸ் யோஜனா (நகர்ப்புறம்) – வீட்டுக் கடன்களில் ₹2.67 லட்சம் வரை மானியம்.\n\n✅ தகுதி: பக்கா வீடு இல்லாதவர்கள், வருமானம் ₹18L வரை\n🌐 pmaymis.gov.in",
        "hi": "PM आवास योजना (शहरी) – होम लोन पर ₹2.67 लाख तक की सब्सिडी।\n\n✅ पात्रता: पक्का मकान नहीं, आय ₹18L तक\n🌐 pmaymis.gov.in",
    },
    "mudra": {
        "en": "PM MUDRA Yojana offers collateral-free business loans up to ₹10 lakh.\n\n💰 Shishu: Up to ₹50,000\n💰 Kishore: ₹50K – ₹5 lakh\n💰 Tarun: ₹5L – ₹10 lakh\n\n🏦 Apply at any bank, MFI, or NBFC\n🌐 www.mudra.org.in",
        "ta": "PM MUDRA யோஜனா – ₹10 லட்சம் வரை பிணை இல்லாத வணிக கடன்.\n\n💰 சிசு: ₹50,000 வரை\n💰 கிஷோர்: ₹50K–₹5L\n💰 தரூண்: ₹5L–₹10L\n\n🏦 எந்த வங்கியிலும் விண்ணப்பிக்கலாம்",
        "hi": "PM MUDRA योजना – ₹10 लाख तक बिना जमानत के व्यापार ऋण।\n\n💰 शिशु: ₹50K तक | किशोर: ₹50K–₹5L | तरुण: ₹5L–₹10L\n🏦 किसी भी बैंक या NBFC में आवेदन करें",
    },
}

HELPLINE_NUMBERS = {
    "ayushman bharat": "14555",
    "pm kisan":        "155261 / 011-24300606",
    "pmay":            "1800-11-6163",
    "mudra":           "1800-180-1111",
    "scholarship":     "0120-6619540",
    "ujjwala":         "1906",
    "skill india":     "1800-123-9626",
    "general":         "1800-180-1551 (MyGov Helpline)",
}

SCHEME_KEYWORDS = {
    "ayushman bharat": ["ayushman", "pmjay", "jan arogya", "health insurance", "5 lakh health"],
    "pm kisan":        ["pm kisan", "kisan samman", "farmer scheme", "6000", "किसान"],
    "pmay":            ["awas yojana", "pmay", "housing scheme", "home loan subsidy", "pucca"],
    "scholarship":     ["scholarship", "nsp", "national scholarship", "छात्रवृत्ति", "உதவித்தொகை"],
    "mudra":           ["mudra", "business loan", "shishu", "kishore", "tarun"],
    "ujjwala":         ["ujjwala", "lpg", "gas connection", "cylinder"],
    "skill india":     ["skill india", "pmkvy", "skill training", "kaushal vikas"],
    "fasal bima":      ["fasal bima", "crop insurance", "pmfby"],
    "atal pension":    ["atal pension", "apy", "pension scheme"],
    "sukanya":         ["sukanya", "girl child", "beti bachao", "ssy"],
}


# ── Language detection ───────────────────────────────────────
def detect_language(text: str) -> str:
    tamil_chars  = sum(1 for c in text if '\u0B80' <= c <= '\u0BFF')
    hindi_chars  = sum(1 for c in text if '\u0900' <= c <= '\u097F')
    telugu_chars = sum(1 for c in text if '\u0C00' <= c <= '\u0C7F')
    total = max(len(text), 1)
    if tamil_chars  / total > 0.15: return "ta"
    if hindi_chars  / total > 0.15: return "hi"
    if telugu_chars / total > 0.15: return "te"
    return "en"


# ── Intent classifier ────────────────────────────────────────
def build_training_corpus():
    X, y = [], []
    for intent, phrases in INTENT_DATA.items():
        for phrase in phrases:
            X.append(phrase); y.append(intent)
    return X, y


def train_intent_classifier():
    X, y = build_training_corpus()
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), analyzer="char_wb", min_df=1)),
        ("clf",   LinearSVC(C=1.0, max_iter=2000)),
    ])
    pipeline.fit(X, y)
    joblib.dump(pipeline, INTENT_MODEL_PATH)
    print(f"✅ Intent classifier saved to {INTENT_MODEL_PATH}")
    return pipeline


_intent_clf = None


def get_intent(text: str) -> str:
    global _intent_clf
    if _intent_clf is None:
        if INTENT_MODEL_PATH.exists():
            _intent_clf = joblib.load(INTENT_MODEL_PATH)
        else:
            _intent_clf = train_intent_classifier()
    try:
        return _intent_clf.predict([text.lower()])[0]
    except Exception:
        return "fallback"


# ── Entity extraction ────────────────────────────────────────
def extract_scheme_entity(text: str):
    text_lower = text.lower()
    for scheme_key, keywords in SCHEME_KEYWORDS.items():
        if any(kw in text_lower for kw in keywords):
            return scheme_key
    return None


# ── Main response generator ──────────────────────────────────
def generate_response(user_text: str, lang: str = None) -> dict:
    """
    Returns {"text": str, "intent": str, "lang": str, "scheme": str|None}
    """
    detected_lang  = detect_language(user_text)
    lang           = lang or detected_lang
    intent         = get_intent(user_text)
    scheme_entity  = extract_scheme_entity(user_text)

    # Scheme-specific response
    if scheme_entity and intent in ("scheme_info", "how_to_apply",
                                     "eligibility_check", "documents_needed"):
        resp_map = SCHEME_RESPONSES.get(scheme_entity, {})
        text = resp_map.get(lang) or resp_map.get("en") or RESPONSES["fallback"].get(lang, RESPONSES["fallback"]["en"])
        return {"text": text, "intent": intent, "lang": lang, "scheme": scheme_entity}

    # Helpline
    if intent == "helpline":
        key    = scheme_entity or "general"
        number = HELPLINE_NUMBERS.get(key, HELPLINE_NUMBERS["general"])
        msgs = {
            "en": f"Helpline: {number} (toll-free, 24×7)",
            "ta": f"உதவி எண்: {number} (இலவசம், 24×7)",
            "hi": f"हेल्पलाइन: {number} (टोल-फ्री, 24×7)",
            "te": f"హెల్ప్‌లైన్: {number} (టోల్-ఫ్రీ, 24×7)",
        }
        return {"text": msgs.get(lang, msgs["en"]), "intent": intent, "lang": lang, "scheme": scheme_entity}

    # Standard templates
    resp_map = RESPONSES.get(intent, RESPONSES["fallback"])
    text = resp_map.get(lang) or resp_map.get("en")
    return {"text": text, "intent": intent, "lang": lang, "scheme": scheme_entity}


if __name__ == "__main__":
    train_intent_classifier()
    tests = [
        ("How do I apply for Ayushman Bharat?", "en"),
        ("PM கிசான் திட்டம் என்ன?", "ta"),
        ("मुझे MUDRA लोन चाहिए", "hi"),
        ("what documents do i need for scholarship", "en"),
    ]
    for text, lang in tests:
        r = generate_response(text, lang)
        print(f"\nQ: {text}\nIntent: {r['intent']} | Scheme: {r['scheme']}\nA: {r['text'][:120]}")