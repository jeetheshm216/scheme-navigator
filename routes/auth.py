# routes/auth.py
# ============================================================
#  Authentication — Register / Login / Logout + Google OAuth
# ============================================================

import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from flask_login import login_user, logout_user, login_required, current_user
from pymongo.errors import DuplicateKeyError
from database.models import User

auth_bp = Blueprint("auth", __name__)


# ── Helper to get Google OAuth client ───────────────────────
def _get_google_oauth():
    """Get the Google OAuth client if configured."""
    try:
        return current_app.extensions.get("authlib.integrations.flask_client").google
    except:
        return None


# ── Register ──────────────────────────────────────────────────
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    google = _get_google_oauth()
    google_available = google is not None

    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")

        if not all([name, email, password]):
            flash("All fields are required.", "danger")
            return render_template("auth/register.html", google_available=google_available)

        if password != confirm:
            flash("Passwords do not match.", "danger")
            return render_template("auth/register.html", google_available=google_available)

        if len(password) < 6:
            flash("Password must be at least 6 characters.", "danger")
            return render_template("auth/register.html", google_available=google_available)

        try:
            user = User.create(name=name, email=email, password=password)
            login_user(user)
            flash(f"Welcome, {name}! Complete your profile to find matching schemes.", "success")
            return redirect(url_for("main.profile"))
        except DuplicateKeyError:
            flash("Email already registered. Please log in.", "warning")
            return redirect(url_for("auth.login"))
        except Exception as e:
            flash("Registration failed. Please try again.", "danger")
            return render_template("auth/register.html", google_available=google_available)

    return render_template("auth/register.html", google_available=google_available)


# ── Login ─────────────────────────────────────────────────────
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    # Check if Google OAuth is configured
    google = _get_google_oauth()
    google_available = google is not None

    if request.method == "POST":
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        remember = bool(request.form.get("remember"))

        user = User.get_by_email(email)
        if user and User.check_password(password, user._doc.get("password_hash", "")):
            login_user(user, remember=remember)
            flash(f"Welcome back, {user.name}!", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("main.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("auth/login.html", google_available=google_available)


# ── Logout ────────────────────────────────────────────────────
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))


# ── Google OAuth — Initiate ───────────────────────────────────
@auth_bp.route("/login/google")
def login_google():
    google = _get_google_oauth()
    if google is None:
        flash("Google Sign-In is not configured. Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET in .env", "warning")
        return redirect(url_for("auth.login"))

    redirect_uri = url_for("auth.google_callback", _external=True)
    return google.authorize_redirect(redirect_uri)


# ── Google OAuth — Callback ───────────────────────────────────
@auth_bp.route("/login/google/callback")
def google_callback():
    google = _get_google_oauth()
    if google is None:
        flash("Google Sign-In is not configured.", "warning")
        return redirect(url_for("auth.login"))

    try:
        token    = google.authorize_access_token()
        userinfo = token.get("userinfo") or google.userinfo()

        email = userinfo.get("email", "").lower()
        name  = userinfo.get("name", email.split("@")[0])

        if not email:
            flash("Could not retrieve email from Google. Please try another login method.", "danger")
            return redirect(url_for("auth.login"))

        # Find or create user
        user = User.get_by_email(email)
        if not user:
            # Create a Google account (no password needed)
            try:
                user = User.create(
                    name=name,
                    email=email,
                    password=None,          # models.py must handle None gracefully
                    google_id=userinfo.get("sub"),
                    avatar=userinfo.get("picture"),
                )
            except DuplicateKeyError:
                user = User.get_by_email(email)

        if user is None:
            flash("Login failed. Please try again.", "danger")
            return redirect(url_for("auth.login"))

        login_user(user, remember=True)
        flash(f"Welcome, {user.name}! Signed in with Google.", "success")
        next_page = request.args.get("next") or session.pop("next_url", None)
        return redirect(next_page or url_for("main.dashboard"))

    except Exception as e:
        flash(f"Google Sign-In failed: {str(e)}", "danger")
        return redirect(url_for("auth.login"))


# ── Set language ──────────────────────────────────────────────
@auth_bp.route("/set-lang/<lang>")
def set_lang(lang):
    """Server-side language cookie setter."""
    allowed = {"en", "ta", "hi", "te"}
    if lang in allowed:
        session["lang"] = lang
    return redirect(request.referrer or url_for("main.index"))