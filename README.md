# SchemeNavigator 🏛️
### AI-Powered Government Scheme Assistant

A full-stack Flask + ML application that helps citizens discover, understand,
and apply for Indian government schemes using personalised ML-based eligibility
matching, multilingual support, and an AI chatbot with voice recognition.

---

## 📁 Project Structure

```
schemenavigator/
├── app.py                        # Flask application factory & entry point
├── requirements.txt              # Python dependencies
├── .env                          # Environment variables (DO NOT commit)
│
├── database/
│   ├── __init__.py
│   ├── models.py                 # SQLAlchemy models (User, Scheme, etc.)
│   └── seed.py                   # Seed script — 12 government schemes
│
├── ml/
│   ├── __init__.py
│   ├── eligibility_model.py      # Random Forest + GBR ML matching engine
│   ├── chatbot_engine.py         # NLP intent classifier + response generator
│   └── models/                   # Trained model .pkl files (auto-created)
│
├── routes/
│   ├── __init__.py
│   ├── auth.py                   # Register / Login / Logout
│   ├── main.py                   # Dashboard, Profile, Student, Saved, Apps
│   ├── schemes.py                # Scheme listing & detail pages
│   └── api.py                    # JSON API — chat, search, eligibility
│
├── templates/
│   ├── base.html                 # Base template — nav, chatbot, search bar
│   ├── index.html                # Landing page
│   ├── dashboard.html            # Personalised scheme dashboard
│   ├── profile.html              # User profile form
│   ├── students.html             # Student scholarships section
│   ├── saved.html                # Saved schemes
│   ├── applications.html         # Application tracker
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── schemes/
│   │   ├── all.html              # All schemes listing
│   │   └── detail.html           # Scheme detail + apply guide
│   └── errors/
│       ├── 404.html
│       └── 500.html
│
├── static/
│   ├── css/
│   │   ├── main.css              # Government-themed white layout
│   │   └── chatbot.css           # Chatbot panel styles
│   └── js/
│       ├── i18n.js               # Full-page multilingual translation
│       ├── chatbot.js            # AI chatbot + voice recognition
│       └── search.js             # Windows-style bottom search bar
│
└── instance/
    └── schemenavigator.db        # SQLite database (auto-created)
```

---

## ⚙️ Setup & Installation

### 1. Clone / extract the project
```bash
cd schemenavigator
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env .env.local
# Edit .env with your values:
#   SECRET_KEY  — generate with: python -c "import secrets; print(secrets.token_hex(32))"
#   ANTHROPIC_API_KEY — optional, for Claude AI chatbot responses
```

### 5. Train ML models & seed database
```bash
# Train ML models (first run only — takes ~30 seconds)
python ml/eligibility_model.py
python ml/chatbot_engine.py

# Database is auto-created and seeded on first app run
```

### 6. Run the application
```bash
python app.py
# OR with Flask CLI:
flask run --debug
```

Open http://localhost:5000 in your browser.

---

## 🤖 ML Architecture

### Eligibility Matching Pipeline
```
User Profile
    │
    ├─► Rule-Based Hard Filter     → Binary pass/fail on age, income, gender, category
    │                                 occupation, BPL, student, disability flags
    │
    ├─► Random Forest Classifier   → Trained on 8,000 synthetic profiles
    │   (150 trees, depth 12)         Binary eligible / not eligible
    │
    ├─► Gradient Boosting Regressor→ Match score 0–100
    │   (200 estimators, lr=0.05)     Continuous score for ranking
    │
    └─► TF-IDF Cosine Similarity   → Keyword search boost
        (500 features, 1-2 grams)     Boosts score when search query matches category
```

### Chatbot NLP Pipeline
```
User Message
    │
    ├─► Language Detection         → Script-based (Tamil/Hindi/Telugu Unicode ranges)
    │
    ├─► Linear SVC Intent Classifier → 9 intents: greet, scheme_info, eligibility_check,
    │   (char-level TF-IDF)           how_to_apply, documents_needed, scheme_search,
    │                                  status_check, helpline, goodbye
    │
    ├─► Named Entity Extraction    → Scheme keyword matching (PM Kisan, Ayushman, etc.)
    │
    └─► Response Generation        → Template responses (multilingual)
                                      OR Anthropic Claude API (if key configured)
```

### Features Used (20 input features)
- **Numeric:** age, annual_income
- **Occupation:** student, farmer, daily-wage, self-employed, unemployed, govt, private, homemaker
- **Category:** sc, st, obc, ews, minority
- **Flags:** is_student, is_bpl, is_disabled, is_widow, is_urban, aadhaar_bank
- **Target (per scheme):** scheme_category (encoded)

---

## 🌐 Languages Supported
| Language | Code | Interface | Chatbot | Voice |
|----------|------|-----------|---------|-------|
| English  | en   | ✅        | ✅      | ✅    |
| Tamil    | ta   | ✅        | ✅      | ✅    |
| Hindi    | hi   | ✅        | ✅      | ✅    |
| Telugu   | te   | ✅        | ✅      | ✅    |

---

## 🏛️ Government Schemes Included
1. Ayushman Bharat – PM-JAY (Health)
2. Pradhan Mantri Awas Yojana Urban (Housing)
3. National Scholarship Portal / NSP (Education)
4. PM Kisan Samman Nidhi (Agriculture)
5. PM MUDRA Yojana (Finance)
6. Beti Bachao Beti Padhao / SSY (Social)
7. Post Matric Scholarship SC/ST (Education)
8. PM Fasal Bima Yojana (Agriculture)
9. Skill India / PMKVY 4.0 (Social)
10. PM Ujjwala Yojana 2.0 (Social)
11. National Social Assistance Programme (Social)
12. Atal Pension Yojana (Finance)

---

## 🔑 Key Features
- **Hover-triggered dropdown navbar** — reveals on hover, clean when idle
- **Windows-style bottom search bar** — live suggestions + category filter + keyboard `/` shortcut
- **ML-powered eligibility matching** — Random Forest + Gradient Boosting
- **Multilingual chatbot** — EN / TA / HI / TE with voice recognition
- **Full page translation** — Amazon-style language switcher
- **Application tracker** — track scheme application status
- **Save/bookmark** schemes for later
- **Student section** — dedicated education & scholarship portal
- **White/Navy/Saffron** government-appropriate color scheme

---

## 🚀 Deploying to Production
```bash
# Use gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "app:app"

# For PostgreSQL, update DATABASE_URL in .env:
# DATABASE_URL=postgresql://user:pass@localhost/schemenavigator
```

---

## 📞 Helplines
| Scheme | Number |
|--------|--------|
| PM-JAY | 14555 |
| PM Kisan | 155261 |
| PMAY | 1800-11-6163 |
| MUDRA | 1800-180-1111 |
| NSP | 0120-6619540 |
| Ujjwala | 1906 |
| MyGov | 1800-180-1551 |
