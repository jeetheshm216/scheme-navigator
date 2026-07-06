# ml/eligibility_model.py
# ============================================================
#  SchemeNavigator — ML Eligibility & Recommendation Engine
#
#  Pipeline:
#    1. Rule-based hard eligibility check  (fast binary filter)
#    2. Random Forest / Gradient Boosting  (match-score 0–100)
#    3. TF-IDF cosine similarity           (keyword search boost)
#
#  Training data is synthetic but mirrors real-world eligibility
#  distributions so the model generalises correctly once real
#  usage data is collected.
# ============================================================

import numpy as np
import pandas as pd
import joblib
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, mean_absolute_error
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MODEL_DIR = Path(__file__).parent / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

CLASSIFIER_PATH  = MODEL_DIR / "eligibility_classifier.pkl"
REGRESSOR_PATH   = MODEL_DIR / "match_score_regressor.pkl"
VECTORIZER_PATH  = MODEL_DIR / "tfidf_vectorizer.pkl"
SCHEME_DOCS_PATH = MODEL_DIR / "scheme_documents.pkl"

# ─────────────────────────────────────────────────────────────
#  FEATURE ENGINEERING
# ─────────────────────────────────────────────────────────────

FEATURE_COLUMNS = [
    "age", "annual_income",
    "gender_male", "gender_female",
    "occ_student", "occ_farmer", "occ_daily", "occ_self",
    "occ_unemployed", "occ_govt", "occ_private", "occ_homemaker",
    "cat_sc", "cat_st", "cat_obc", "cat_ews", "cat_minority",
    "is_student", "is_bpl", "is_disabled", "is_widow", "is_urban",
    "aadhaar_bank",
]


def profile_to_features(profile: dict) -> np.ndarray:
    """Convert a user profile dict to a numeric feature vector."""
    occ = profile.get("occupation", "") or ""
    cat = profile.get("category", "")   or ""
    gender = profile.get("gender", "")  or ""

    vec = {
        "age":            float(profile.get("age") or 0),
        "annual_income":  float(profile.get("annual_income") or 0),
        "gender_male":    int(gender == "male"),
        "gender_female":  int(gender == "female"),
        "occ_student":    int(occ == "student"),
        "occ_farmer":     int(occ == "farmer"),
        "occ_daily":      int(occ == "daily-wage"),
        "occ_self":       int(occ == "self-employed"),
        "occ_unemployed": int(occ == "unemployed"),
        "occ_govt":       int(occ == "govt-employee"),
        "occ_private":    int(occ == "private"),
        "occ_homemaker":  int(occ == "homemaker"),
        "cat_sc":         int(cat == "sc"),
        "cat_st":         int(cat == "st"),
        "cat_obc":        int(cat == "obc"),
        "cat_ews":        int(cat == "ews"),
        "cat_minority":   int(cat == "minority"),
        "is_student":     int(bool(profile.get("is_student"))),
        "is_bpl":         int(bool(profile.get("is_bpl"))),
        "is_disabled":    int(bool(profile.get("is_disabled"))),
        "is_widow":       int(bool(profile.get("is_widow"))),
        "is_urban":       int(bool(profile.get("is_urban"))),
        "aadhaar_bank":   int(bool(profile.get("aadhaar_bank", True))),
    }
    return np.array([vec[c] for c in FEATURE_COLUMNS], dtype=np.float32)


# ─────────────────────────────────────────────────────────────
#  RULE-BASED HARD FILTER  (fast, interpretable)
# ─────────────────────────────────────────────────────────────

def rule_based_eligible(profile: dict, scheme_rules: dict) -> bool:
    """
    Returns True if the profile passes all hard eligibility rules.
    scheme_rules mirrors the SchemeEligibilityRule model fields.
    """
    age    = float(profile.get("age") or 0)
    income = float(profile.get("annual_income") or 0)
    gender = profile.get("gender", "")
    cat    = profile.get("category", "")
    occ    = profile.get("occupation", "")

    if scheme_rules.get("min_age") and age < scheme_rules["min_age"]:
        return False
    if scheme_rules.get("max_age") and age > scheme_rules["max_age"]:
        return False
    if scheme_rules.get("max_income") and income > scheme_rules["max_income"]:
        return False
    if scheme_rules.get("min_income") and income < scheme_rules["min_income"]:
        return False

    allowed_g = scheme_rules.get("allowed_genders")
    if allowed_g:
        if gender not in [g.strip() for g in allowed_g.split(",")]:
            return False

    allowed_c = scheme_rules.get("allowed_categories")
    if allowed_c:
        if cat not in [c.strip() for c in allowed_c.split(",")]:
            return False

    allowed_o = scheme_rules.get("allowed_occupations")
    if allowed_o:
        if occ not in [o.strip() for o in allowed_o.split(",")]:
            return False

    if scheme_rules.get("requires_bpl") and not profile.get("is_bpl"):
        return False
    if scheme_rules.get("requires_student") and not (
        profile.get("is_student") or profile.get("occupation") == "student"
    ):
        return False
    if scheme_rules.get("requires_disabled") and not profile.get("is_disabled"):
        return False
    if scheme_rules.get("requires_urban") is True and not profile.get("is_urban"):
        return False

    return True


# ─────────────────────────────────────────────────────────────
#  SYNTHETIC TRAINING DATA GENERATOR
# ─────────────────────────────────────────────────────────────

def generate_training_data(n_samples: int = 8000) -> pd.DataFrame:
    """
    Generate synthetic profile × scheme eligibility data for training.
    Each row: profile features + scheme_category → (eligible, match_score).
    """
    np.random.seed(42)
    rows = []

    categories     = ["health", "housing", "education", "agriculture", "finance", "social"]
    occupations    = ["student", "farmer", "daily-wage", "self-employed",
                      "unemployed", "govt-employee", "private", "homemaker"]
    genders        = ["male", "female", "other"]
    soc_categories = ["general", "sc", "st", "obc", "ews", "minority"]

    for _ in range(n_samples):
        occ    = np.random.choice(occupations)
        gender = np.random.choice(genders, p=[0.52, 0.46, 0.02])
        cat    = np.random.choice(soc_categories, p=[0.5, 0.12, 0.08, 0.18, 0.07, 0.05])
        age    = int(np.random.triangular(left=5, mode=32, right=80))

        if occ == "student":
            income = float(np.random.randint(0, 50000))
        elif occ in ("farmer", "daily-wage"):
            income = float(np.random.randint(30000, 250000))
        elif occ in ("unemployed", "homemaker"):
            income = float(np.random.randint(0, 120000))
        else:
            income = float(np.random.randint(100000, 1500000))

        profile = {
            "age": age, "annual_income": income,
            "occupation": occ, "gender": gender, "category": cat,
            "is_student": occ == "student" or (age < 25 and np.random.rand() < 0.3),
            "is_bpl":     income < 60000 and np.random.rand() < 0.6,
            "is_disabled": np.random.rand() < 0.05,
            "is_widow":   gender == "female" and age > 35 and np.random.rand() < 0.07,
            "is_urban":   np.random.rand() < 0.45,
            "aadhaar_bank": np.random.rand() < 0.80,
        }

        for sc_cat in categories:
            score = _compute_match_score(profile, sc_cat)
            eligible = int(score >= 40)
            row = dict(zip(FEATURE_COLUMNS, profile_to_features(profile)))
            row["scheme_category"] = sc_cat
            row["eligible"]   = eligible
            row["match_score"] = score
            rows.append(row)

    df = pd.DataFrame(rows)
    # Encode scheme_category
    le = LabelEncoder()
    df["scheme_cat_enc"] = le.fit_transform(df["scheme_category"])
    return df, le


def _compute_match_score(profile: dict, scheme_cat: str) -> float:
    """Heuristic match score (0–100) used to generate synthetic labels."""
    score = 0.0
    income = profile["annual_income"]
    occ    = profile["occupation"]
    cat    = profile["category"]
    age    = profile["age"]

    if scheme_cat == "health":
        if income < 250000: score += 55
        if profile["is_bpl"]:  score += 20
        if cat in ("sc","st"): score += 10
        score += 15  # universal base

    elif scheme_cat == "housing":
        if income < 600000:  score += 40
        if income < 200000:  score += 20
        if not profile["is_urban"]: score += 10
        score += 10

    elif scheme_cat == "education":
        if profile["is_student"]: score += 50
        if cat in ("sc","st","obc","ews"): score += 20
        if income < 200000: score += 15
        if age < 28: score += 10

    elif scheme_cat == "agriculture":
        if occ == "farmer": score += 60
        if income < 200000: score += 20
        if not profile["is_urban"]: score += 10

    elif scheme_cat == "finance":
        if occ in ("self-employed","unemployed","daily-wage"): score += 40
        if income < 300000: score += 25
        if profile["is_bpl"]: score += 10
        score += 15

    elif scheme_cat == "social":
        if profile["is_bpl"]: score += 30
        if profile["gender"] == "female": score += 20
        if profile["is_disabled"]: score += 15
        if profile["is_widow"]: score += 15
        if age >= 60: score += 15
        score += 5

    return min(100.0, score + np.random.normal(0, 5))


# ─────────────────────────────────────────────────────────────
#  TRAIN & SAVE MODELS
# ─────────────────────────────────────────────────────────────

def train_and_save():
    print("Generating synthetic training data ...")
    df, le = generate_training_data(n_samples=8000)

    features = FEATURE_COLUMNS + ["scheme_cat_enc"]
    X = df[features].values
    y_cls = df["eligible"].values
    y_reg = df["match_score"].values

    X_tr, X_te, yc_tr, yc_te, yr_tr, yr_te = train_test_split(
        X, y_cls, y_reg, test_size=0.2, random_state=42
    )

    print("Training Random Forest Classifier ...")
    clf = RandomForestClassifier(n_estimators=150, max_depth=12,
                                  random_state=42, n_jobs=-1)
    clf.fit(X_tr, yc_tr)
    print(classification_report(yc_te, clf.predict(X_te)))

    print("Training Gradient Boosting Regressor ...")
    reg = GradientBoostingRegressor(n_estimators=200, max_depth=5,
                                     learning_rate=0.05, random_state=42)
    reg.fit(X_tr, yr_tr)
    mae = mean_absolute_error(yr_te, reg.predict(X_te))
    print(f"Match Score Regressor MAE: {mae:.2f}")

    print("Building TF-IDF Vectorizer ...")
    scheme_docs = {
        "health":      "ayushman bharat health insurance hospital cashless medical treatment poor bpl",
        "housing":     "pmay awas housing home loan subsidy urban rural construction pucca",
        "education":   "scholarship student nsp national scholarship portal postmatric minority sc st",
        "agriculture": "pm kisan farmer crop insurance fasal bima rural land cultivation",
        "finance":     "mudra loan business self employed entrepreneur pension savings atal",
        "social":      "bpl poor widow disabled women skill training ujjwala lpg pension nsap",
    }
    tfidf = TfidfVectorizer(ngram_range=(1, 2), max_features=500)
    tfidf.fit(list(scheme_docs.values()))

    joblib.dump(clf,    CLASSIFIER_PATH)
    joblib.dump(reg,    REGRESSOR_PATH)
    joblib.dump(tfidf,  VECTORIZER_PATH)
    joblib.dump(scheme_docs, SCHEME_DOCS_PATH)
    joblib.dump(le,     MODEL_DIR / "label_encoder.pkl")

    print(f"Models saved to {MODEL_DIR}")
    return clf, reg, tfidf, le, scheme_docs


# ─────────────────────────────────────────────────────────────
#  LOAD MODELS
# ─────────────────────────────────────────────────────────────

_clf  = None
_reg  = None
_tfidf = None
_le   = None
_scheme_docs = None


def load_models():
    global _clf, _reg, _tfidf, _le, _scheme_docs
    if _clf is not None:
        return  # already loaded

    if not CLASSIFIER_PATH.exists():
        print("Models not found — training now ...")
        train_and_save()

    _clf  = joblib.load(CLASSIFIER_PATH)
    _reg  = joblib.load(REGRESSOR_PATH)
    _tfidf = joblib.load(VECTORIZER_PATH)
    _le   = joblib.load(MODEL_DIR / "label_encoder.pkl")
    _scheme_docs = joblib.load(SCHEME_DOCS_PATH)
    print("ML models loaded.")


# ─────────────────────────────────────────────────────────────
#  PREDICTION  API
# ─────────────────────────────────────────────────────────────

def predict_eligibility(profile: dict, schemes: list) -> list:
    """
    Given a user profile dict and a list of scheme dicts (from DB),
    return the list sorted by match_score descending, with scores attached.

    Each scheme dict should have at minimum:
        - id, name, category, slug
        - eligibility_rule: dict with rule fields
    """
    load_models()

    profile_feat = profile_to_features(profile)
    results = []

    for scheme in schemes:
        sc_cat  = scheme.get("category", "social")
        rule    = scheme.get("eligibility_rule", {})

        # 1. Hard rule filter
        hard_pass = rule_based_eligible(profile, rule)

        # 2. ML classification
        try:
            cat_enc = _le.transform([sc_cat])[0]
        except ValueError:
            cat_enc = 0
        x = np.append(profile_feat, cat_enc).reshape(1, -1)
        ml_eligible = bool(_clf.predict(x)[0])
        ml_score    = float(np.clip(_reg.predict(x)[0], 0, 100))

        # 3. TF-IDF keyword boost from query keywords
        keyword_boost = 0.0
        if profile.get("_query"):
            q_vec = _tfidf.transform([profile["_query"]])
            d_vec = _tfidf.transform([_scheme_docs.get(sc_cat, "")])
            keyword_boost = float(cosine_similarity(q_vec, d_vec)[0][0]) * 20

        # Final score
        if not hard_pass:
            final_score = max(0, ml_score * 0.3)   # soft penalty
        else:
            final_score = ml_score + keyword_boost

        final_score = min(100, round(final_score, 1))

        results.append({
            **scheme,
            "hard_eligible": hard_pass,
            "ml_eligible":   ml_eligible,
            "match_score":   final_score,
        })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results


def get_top_categories(profile: dict, top_n: int = 3) -> list:
    """Return the top-N most relevant scheme categories for a user profile."""
    load_models()
    profile_feat = profile_to_features(profile)
    categories = list(_le.classes_)
    cat_scores = []
    for cat in categories:
        cat_enc = _le.transform([cat])[0]
        x = np.append(profile_feat, cat_enc).reshape(1, -1)
        score = float(_reg.predict(x)[0])
        cat_scores.append((cat, score))
    cat_scores.sort(key=lambda x: x[1], reverse=True)
    return [c for c, _ in cat_scores[:top_n]]


# ─────────────────────────────────────────────────────────────
#  CLI entry-point
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    train_and_save()
