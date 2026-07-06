# app.py
# ============================================================
#  SchemeNavigator — Flask Application
#  Database : MongoDB (PyMongo)
#  Chatbot  : Groq API with local NLP fallback
# ============================================================

import os
import secrets
from datetime import datetime
from flask import Flask, render_template
from flask_login import LoginManager
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv

load_dotenv()

# ── Initialize OAuth at module level (will be configured per-app) ──
oauth = OAuth()


def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", secrets.token_hex(32))
    app.config["MAX_CONTENT_LENGTH"] = int(os.getenv("MAX_CONTENT_LENGTH", 16_777_216))

    # ── Initialize Authlib OAuth ─────────────────────────────
    oauth.init_app(app)
    
    # ── Register Google OAuth if credentials available ────────
    client_id     = os.getenv("GOOGLE_CLIENT_ID", "")
    client_secret = os.getenv("GOOGLE_CLIENT_SECRET", "")
    if client_id and client_id != "your-google-client-id" and client_secret:
        oauth.register(
            name="google",
            client_id=client_id,
            client_secret=client_secret,
            server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
            client_kwargs={"scope": "openid email profile"},
        )
        print("[SchemeConnect] Google OAuth configured")
    else:
        print("[SchemeConnect] Google OAuth not configured — add credentials to .env")

    # ── MongoDB connection (optional) ────────────────────────
    from database.mongo import get_db
    with app.app_context():
        try:
            get_db()   # connect & create indexes on startup
            print("[SchemeConnect] MongoDB connected successfully")
        except Exception as e:
            print(f"[SchemeConnect] MongoDB connection skipped — {e}")
            print("[SchemeConnect] App running in offline mode.")

    # ── Seed schemes ──────────────────────────────────────────
    from database.seed import seed_schemes
    seed_schemes()

    # ── Flask-Login ───────────────────────────────────────────
    login_manager = LoginManager(app)
    login_manager.login_view              = "auth.login"
    login_manager.login_message_category  = "info"

    from database.models import User

    @login_manager.user_loader
    def load_user(user_id: str):
        return User.get_by_id(user_id)

    # ── Pre-train ML models ───────────────────────────────────
    try:
        from ml.eligibility_model import load_models
        load_models()
    except Exception as e:
        app.logger.warning(f"ML model load warning: {e}")

    # ── Groq status log ───────────────────────────────────────
    groq_key   = os.getenv("GROQ_API_KEY", "")
    groq_model = os.getenv("GROQ_MODEL", "llama3-8b-8192")
    if groq_key and groq_key != "your-groq-api-key-here":
        print(f"[SchemeConnect] Groq API ready — model: {groq_model}")
    else:
        print("[SchemeConnect] Groq not configured — using local NLP fallback")

    # ── Blueprints ────────────────────────────────────────────
    from routes.auth    import auth_bp
    from routes.main    import main_bp
    from routes.schemes import schemes_bp
    from routes.api     import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(schemes_bp, url_prefix="/schemes")
    app.register_blueprint(api_bp,     url_prefix="/api")

    # ── Global template context ───────────────────────────────
    @app.context_processor
    def inject_globals():
        return {
            "current_year": datetime.utcnow().year,
            "app_name":     "SchemeConnect",
            "groq_model":   groq_model,
        }

    # ── Error handlers ────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        debug=False,
        host="127.0.0.1",
        port=5001,
    )
    