# routes/main.py
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from database.mongo import schemes, saved_schemes, applications, user_profiles
from ml.eligibility_model import predict_eligibility
from datetime import datetime

main_bp = Blueprint("main", __name__)


def _scheme_dict(doc, match_score=0):
    return {
        "id":          str(doc["_id"]),
        "name":        doc.get("name", ""),
        "slug":        doc.get("slug", ""),
        "category":    doc.get("category", ""),
        "ministry":    doc.get("ministry", ""),
        "short_desc":  doc.get("short_desc", ""),
        "benefits":    doc.get("benefits", ""),
        "website":     doc.get("website", ""),
        "tags":        [t.strip() for t in doc.get("tags", "").split(",") if t.strip()],
        "eligibility": doc.get("eligibility", []),
        "documents":   doc.get("documents", []),
        "steps":       doc.get("steps", []),
        "match_score": match_score,
    }


@main_bp.route("/")
def index():
    featured_slugs = ["ayushman-bharat-pmjay", "pm-kisan-samman-nidhi",
                      "pmay-urban", "national-scholarship-portal", "pm-mudra-yojana"]
    featured = []
    for slug in featured_slugs:
        doc = schemes().find_one({"slug": slug, "is_active": True})
        if doc:
            featured.append(_scheme_dict(doc))
    if not featured:
        featured = [_scheme_dict(d) for d in list(schemes().find({"is_active": True}).limit(6))]
    return render_template("index.html", featured_schemes=featured)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    profile    = current_user.get_profile() or {}
    all_docs   = list(schemes().find({"is_active": True}))
    all_s      = [_scheme_dict(d) for d in all_docs]
    if profile.get("age"):
        pf = current_user.to_feature_dict()
        all_s = predict_eligibility(pf, all_s)
    matched = sorted([s for s in all_s if s.get("match_score", 0) >= 30],
                     key=lambda x: x["match_score"], reverse=True)[:12]
    uid = current_user.id
    saved_docs  = list(saved_schemes().find({"user_id": uid}))
    saved_ids   = set(str(d["scheme_id"]) for d in saved_docs)
    app_docs    = list(applications().find({"user_id": uid}))
    app_statuses = [{"scheme_slug": d.get("scheme_slug"), "status": d.get("status")} for d in app_docs]
    return render_template("dashboard.html",
                           profile=profile,
                           matched_schemes=matched,
                           saved_ids=saved_ids,
                           app_statuses=app_statuses)


@main_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        data = {
            "user_id":       current_user.id,
            "age":           int(request.form.get("age") or 0),
            "gender":        request.form.get("gender", ""),
            "state":         request.form.get("state", ""),
            "district":      request.form.get("district", ""),
            "annual_income": float(request.form.get("annual_income") or 0),
            "occupation":    request.form.get("occupation", ""),
            "category":      request.form.get("category", ""),
            "is_student":    bool(request.form.get("is_student")),
            "is_bpl":        bool(request.form.get("is_bpl")),
            "is_disabled":   bool(request.form.get("is_disabled")),
            "is_widow":      bool(request.form.get("is_widow")),
            "is_urban":      bool(request.form.get("is_urban")),
            "updated_at":    datetime.utcnow(),
        }
        user_profiles().update_one({"user_id": current_user.id}, {"$set": data}, upsert=True)
        flash("Profile updated successfully!", "success")
        return redirect(url_for("main.dashboard"))
    prof = current_user.get_profile() or {}
    return render_template("profile.html", profile=prof)


@main_bp.route("/saved")
@login_required
def saved():
    saved_docs = list(saved_schemes().find({"user_id": current_user.id}))
    scheme_list = []
    for sd in saved_docs:
        doc = schemes().find_one({"_id": sd["scheme_id"]})
        if doc:
            scheme_list.append(_scheme_dict(doc))
    return render_template("saved.html", schemes=scheme_list)


@main_bp.route("/applications")
@login_required
def applications_view():
    app_docs = list(applications().find({"user_id": current_user.id}))
    return render_template("applications.html", applications=app_docs)


@main_bp.route("/chatbot")
def chatbot_page():
    return render_template("chatbot_page.html")


@main_bp.route("/students")
def students():
    filter_type  = request.args.get("type", "")
    search_query = request.args.get("q", "").strip()
    mongo_filter = {"is_active": True, "category": "education"}
    if filter_type == "central":
        mongo_filter["tags"] = {"$regex": "central", "$options": "i"}
    elif filter_type == "merit":
        mongo_filter["tags"] = {"$regex": "merit", "$options": "i"}
    elif filter_type == "minority":
        mongo_filter["tags"] = {"$regex": "minority", "$options": "i"}
    if search_query:
        mongo_filter["$text"] = {"$search": search_query}
    docs = list(schemes().find(mongo_filter))
    scheme_list = [_scheme_dict(d) for d in docs]
    return render_template("students.html",
                           schemes=scheme_list,
                           filter_type=filter_type,
                           search_query=search_query)


# ── Save/unsave toggle (AJAX) ─────────────────────────────────
@main_bp.route("/save-scheme/<scheme_id>", methods=["POST"])
@login_required
def save_scheme(scheme_id):
    from bson import ObjectId
    uid = current_user.id
    try:
        oid = ObjectId(scheme_id)
    except Exception:
        return jsonify({"error": "Invalid ID"}), 400
    existing = saved_schemes().find_one({"user_id": uid, "scheme_id": oid})
    if existing:
        saved_schemes().delete_one({"user_id": uid, "scheme_id": oid})
        return jsonify({"saved": False})
    else:
        saved_schemes().insert_one({"user_id": uid, "scheme_id": oid, "saved_at": datetime.utcnow()})
        return jsonify({"saved": True})