# routes/schemes.py
# ============================================================
#  Scheme listing & detail pages — MongoDB
# ============================================================

from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import current_user
from database.mongo import schemes, applications
from ml.eligibility_model import predict_eligibility

schemes_bp = Blueprint("schemes_bp", __name__)


# ── Category metadata ─────────────────────────────────────
CATEGORY_META = {
    "health": {
        "title": "Health",
        "icon": "🏥",
        "desc": "Healthcare, medical insurance, and wellness schemes for families across India. Access free treatment, medicines, and cashless hospitalisation benefits.",
        "helplines": [
            {"name": "PM-JAY (Ayushman)", "number": "14555"},
            {"name": "National Health",   "number": "1800-180-1104"},
            {"name": "Jan Aushadhi",       "number": "1800-180-8080"},
        ],
        "official_links": [
            {"name": "pmjay.gov.in",      "url": "https://pmjay.gov.in"},
            {"name": "mohfw.gov.in",      "url": "https://mohfw.gov.in"},
            {"name": "nhm.gov.in",        "url": "https://nhm.gov.in"},
        ],
    },
    "housing": {
        "title": "Housing",
        "icon": "🏠",
        "desc": "Affordable housing, credit subsidies, and home loan benefits for urban and rural families. Own your dream home with government support.",
        "helplines": [
            {"name": "PMAY-U",            "number": "1800-11-6163"},
            {"name": "PMAY-G (Rural)",    "number": "1800-11-8111"},
            {"name": "NHB Housing",        "number": "1800-11-3388"},
        ],
        "official_links": [
            {"name": "pmaymis.gov.in",    "url": "https://pmaymis.gov.in"},
            {"name": "pmayg.nic.in",      "url": "https://pmayg.nic.in"},
            {"name": "nhb.org.in",        "url": "https://nhb.org.in"},
        ],
    },
    "agriculture": {
        "title": "Agriculture",
        "icon": "🌾",
        "desc": "Farmer income support, crop insurance, and agricultural subsidies for landholding and tenant farmers across India.",
        "helplines": [
            {"name": "PM Kisan",           "number": "155261"},
            {"name": "Kisan Call Centre",  "number": "1800-180-1551"},
            {"name": "PMFBY Insurance",    "number": "1800-200-7710"},
        ],
        "official_links": [
            {"name": "pmkisan.gov.in",     "url": "https://pmkisan.gov.in"},
            {"name": "pmfby.gov.in",       "url": "https://pmfby.gov.in"},
            {"name": "agriculture.gov.in", "url": "https://agriculture.gov.in"},
        ],
    },
    "finance": {
        "title": "Finance",
        "icon": "💰",
        "desc": "Business loans, pension schemes, and financial inclusion programmes for micro-entrepreneurs and unorganised sector workers.",
        "helplines": [
            {"name": "MUDRA Bank",         "number": "1800-180-1111"},
            {"name": "Jan Dhan PMJDY",     "number": "1800-110-001"},
            {"name": "NPS / APY PFRDA",    "number": "1800-110-708"},
        ],
        "official_links": [
            {"name": "mudra.org.in",       "url": "https://mudra.org.in"},
            {"name": "npscra.nsdl.co.in", "url": "https://npscra.nsdl.co.in"},
            {"name": "pmjdy.gov.in",       "url": "https://pmjdy.gov.in"},
        ],
    },
    "social": {
        "title": "Social Welfare",
        "icon": "🤝",
        "desc": "Pension, skill training, LPG connections, and social security schemes for women, elderly, disabled, and marginalised communities.",
        "helplines": [
            {"name": "PMUY LPG",           "number": "1906"},
            {"name": "Skill India PMKVY",  "number": "1800-123-9626"},
            {"name": "NSAP Pension",       "number": "1800-111-555"},
        ],
        "official_links": [
            {"name": "pmuy.gov.in",        "url": "https://pmuy.gov.in"},
            {"name": "pmkvyofficial.org",  "url": "https://pmkvyofficial.org"},
            {"name": "nsap.nic.in",        "url": "https://nsap.nic.in"},
        ],
    },
    "education": {
        "title": "Education",
        "icon": "🎓",
        "desc": "Scholarships, fellowships, and financial aid for students from pre-matric to post-doctoral level.",
        "helplines": [
            {"name": "NSP Scholarships",   "number": "0120-6619540"},
            {"name": "Skill India",        "number": "1800-123-9626"},
        ],
        "official_links": [
            {"name": "scholarships.gov.in","url": "https://scholarships.gov.in"},
            {"name": "aicte-india.org",   "url": "https://aicte-india.org"},
        ],
    },
}


def _scheme_dict(doc: dict, match_score: float = 0) -> dict:
    rule = doc.get("eligibility_rule", {}) or {}
    return {
        "id":               str(doc["_id"]),
        "name":             doc.get("name", ""),
        "slug":             doc.get("slug", ""),
        "category":         doc.get("category", ""),
        "ministry":         doc.get("ministry", ""),
        "short_desc":       doc.get("short_desc", ""),
        "description":      doc.get("description", ""),
        "benefits":         doc.get("benefits", ""),
        "website":          doc.get("website", ""),
        "tags":             [t.strip() for t in doc.get("tags", "").split(",") if t.strip()],
        "eligibility":      doc.get("eligibility", []),
        "documents":        doc.get("documents", []),
        "steps":            doc.get("steps", []),
        "eligibility_rule": rule,
        "match_score":      match_score,
    }


@schemes_bp.route("/")
def all_schemes():
    category = request.args.get("category", "")
    query_q  = request.args.get("q", "").strip()

    mongo_filter = {"is_active": True}

    if category:
        mongo_filter["category"] = category

    if query_q:
        # Use MongoDB text index for search
        mongo_filter["$text"] = {"$search": query_q}

    docs = list(schemes().find(mongo_filter))
    scheme_dicts = [_scheme_dict(d) for d in docs]

    # ML scoring if user has a profile
    if current_user.is_authenticated:
        profile = current_user.get_profile()
        if profile and profile.get("age"):
            pf = current_user.to_feature_dict()
            if query_q:
                pf["_query"] = query_q
            scheme_dicts = predict_eligibility(pf, scheme_dicts)

    categories = ["health", "housing", "education", "agriculture", "finance", "social"]
    return render_template(
        "schemes/all.html",
        schemes=scheme_dicts,
        categories=categories,
        active_category=category,
        search_query=query_q,
    )


@schemes_bp.route("/category/<category>")
def category_page(category):
    """Dedicated page for each scheme category."""
    if category not in CATEGORY_META:
        from flask import abort
        abort(404)

    query_q      = request.args.get("q", "").strip()
    mongo_filter = {"is_active": True, "category": category}

    if query_q:
        mongo_filter["$text"] = {"$search": query_q}

    docs         = list(schemes().find(mongo_filter))
    scheme_dicts = [_scheme_dict(d) for d in docs]

    # ML scoring
    if current_user.is_authenticated:
        profile = current_user.get_profile()
        if profile and profile.get("age"):
            pf = current_user.to_feature_dict()
            scheme_dicts = predict_eligibility(pf, scheme_dicts)

    meta = CATEGORY_META[category]
    return render_template(
        "schemes/category.html",
        schemes=scheme_dicts,
        category=category,
        cat_title=meta["title"],
        cat_icon=meta["icon"],
        cat_desc=meta["desc"],
        helplines=meta["helplines"],
        official_links=meta["official_links"],
        search_query=query_q,
    )


@schemes_bp.route("/<slug>")
def scheme_detail(slug):
    doc = schemes().find_one({"slug": slug, "is_active": True})
    if not doc:
        from flask import abort
        abort(404)

    d        = _scheme_dict(doc)
    user_app = None
    if current_user.is_authenticated:
        user_app = applications().find_one({
            "user_id":    current_user.id,
            "scheme_slug": slug,
        })
        if user_app:
            user_app["id"] = str(user_app["_id"])

    return render_template(
        "schemes/detail.html",
        scheme=d,
        user_app=user_app,
    )


@schemes_bp.route("/<slug>/start-application", methods=["POST"])
def start_application(slug):
    if not current_user.is_authenticated:
        return redirect(url_for("auth.login"))

    doc = schemes().find_one({"slug": slug})
    if not doc:
        from flask import abort
        abort(404)

    existing = applications().find_one({
        "user_id":     current_user.id,
        "scheme_slug": slug,
    })

    if not existing:
        applications().insert_one({
            "user_id":     current_user.id,
            "scheme_slug": slug,
            "scheme_name": doc.get("name", ""),
            "status":      "in_progress",
            "notes":       "",
            "created_at":  datetime.utcnow(),
            "updated_at":  datetime.utcnow(),
        })

    return redirect(url_for("main.applications_view"))