# database/models.py
# ============================================================
#  SchemeNavigator — User Model for Flask-Login
#  Uses MongoDB via PyMongo (no SQLAlchemy)
# ============================================================

import bcrypt
from bson import ObjectId
from flask_login import UserMixin
from database.mongo import users, user_profiles


class User(UserMixin):
    """
    Wraps a MongoDB user document for Flask-Login.
    """

    def __init__(self, doc: dict):
        self._doc = doc

    # ── Flask-Login required ──────────────────────────────────
    def get_id(self) -> str:
        return str(self._doc["_id"])

    @property
    def is_active(self):     return True
    @property
    def is_authenticated(self): return True
    @property
    def is_anonymous(self):  return False

    # ── Convenience properties ────────────────────────────────
    @property
    def id(self):    return str(self._doc["_id"])
    @property
    def name(self):  return self._doc.get("name", "")
    @property
    def email(self): return self._doc.get("email", "")
    @property
    def preferred_lang(self): return self._doc.get("preferred_lang", "en")

    # ── Password helpers ──────────────────────────────────────
    @staticmethod
    def hash_password(plain: str) -> str:
        return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()

    @staticmethod
    def check_password(plain: str, hashed: str) -> bool:
        if not plain or not hashed:
            return False
        try:
            return bcrypt.checkpw(plain.encode(), hashed.encode())
        except Exception:
            return False

    # ── DB helpers ────────────────────────────────────────────
    @classmethod
    def get_by_id(cls, user_id: str):
        try:
            doc = users().find_one({"_id": ObjectId(user_id)})
            return cls(doc) if doc else None
        except Exception:
            return None

    @classmethod
    def get_by_email(cls, email: str):
        doc = users().find_one({"email": email.lower().strip()})
        return cls(doc) if doc else None

    @classmethod
    def create(cls, name: str, email: str, password: str = None,
               google_id: str = None, avatar: str = None):
        """Insert new user. Returns User object or raises on duplicate email."""
        doc = {
            "name":           name.strip(),
            "email":          email.lower().strip(),
            "password_hash":  cls.hash_password(password) if password else "",
            "preferred_lang": "en",
            "google_id":      google_id or "",
            "avatar":         avatar or "",
        }
        result = users().insert_one(doc)
        doc["_id"] = result.inserted_id

        # Create empty profile
        user_profiles().insert_one({
            "user_id":       str(result.inserted_id),
            "age":           None,
            "gender":        None,
            "state":         None,
            "district":      None,
            "annual_income": None,
            "occupation":    None,
            "category":      None,
            "is_student":    False,
            "is_bpl":        False,
            "is_disabled":   False,
            "is_widow":      False,
            "is_urban":      False,
            "aadhaar_bank":  True,
        })

        return cls(doc)

    def get_profile(self) -> dict:
        return user_profiles().find_one({"user_id": self.id}) or {}

    def to_feature_dict(self) -> dict:
        """Return dict used by the ML eligibility model."""
        p = self.get_profile()
        return {
            "age":           p.get("age") or 0,
            "annual_income": p.get("annual_income") or 0,
            "gender":        p.get("gender") or "",
            "occupation":    p.get("occupation") or "",
            "category":      p.get("category") or "",
            "is_student":    bool(p.get("is_student")),
            "is_bpl":        bool(p.get("is_bpl")),
            "is_disabled":   bool(p.get("is_disabled")),
            "is_widow":      bool(p.get("is_widow")),
            "is_urban":      bool(p.get("is_urban")),
            "aadhaar_bank":  bool(p.get("aadhaar_bank", True)),
        }

    def __repr__(self):
        return f"<User {self.email}>"