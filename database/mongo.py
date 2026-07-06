# database/mongo.py
# ============================================================
#  SchemeNavigator — MongoDB Connection & Collections
#  Falls back to in-memory FakeCollection when MongoDB is down
# ============================================================

import os
from pymongo import MongoClient, ASCENDING, TEXT
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

load_dotenv()

_client = None
_db     = None
_offline = False   # True when MongoDB is unavailable


# ── In-memory fallback collection ────────────────────────────
class FakeCollection:
    """
    Minimal MongoDB Collection-like object backed by a Python list.
    Supports: find(), find_one(), insert_one(), update_one(),
              delete_one(), count_documents(), create_index().
    """

    def __init__(self, name: str, data: list = None):
        self.name = name
        self._data = list(data or [])
        # Auto-assign fake _id strings
        from bson import ObjectId
        for i, doc in enumerate(self._data):
            if "_id" not in doc:
                doc["_id"] = ObjectId()

    # ── helpers ──────────────────────────────────────────────
    def _match(self, doc: dict, filt: dict) -> bool:
        """Check if doc matches a simple filter dict."""
        for k, v in filt.items():
            if k.startswith("$"):
                continue          # skip $text etc.
            if isinstance(v, dict):
                # Handle {$in: [...]}
                if "$in" in v:
                    if doc.get(k) not in v["$in"]:
                        return False
                continue
            if doc.get(k) != v:
                return False
        return True

    # ── core API ─────────────────────────────────────────────
    def find(self, filt=None, *args, **kwargs):
        filt = filt or {}
        # Apply text search on name/short_desc/tags if $text given
        text_q = (filt.get("$text") or {}).get("$search", "").lower()
        results = []
        for doc in self._data:
            if not self._match(doc, filt):
                continue
            if text_q:
                haystack = " ".join([
                    doc.get("name", ""),
                    doc.get("short_desc", ""),
                    doc.get("tags", ""),
                    doc.get("ministry", ""),
                    doc.get("description", ""),
                ]).lower()
                if text_q not in haystack:
                    continue
            results.append(doc.copy())
        return _FakeCursor(results)

    def find_one(self, filt=None, *args, **kwargs):
        filt = filt or {}
        for doc in self._data:
            if self._match(doc, filt):
                return doc.copy()
        return None

    def insert_one(self, doc: dict):
        from bson import ObjectId
        doc = dict(doc)
        if "_id" not in doc:
            doc["_id"] = ObjectId()
        self._data.append(doc)
        return type("R", (), {"inserted_id": doc["_id"]})()

    def update_one(self, filt, update, upsert=False):
        for doc in self._data:
            if self._match(doc, filt):
                if "$set" in update:
                    doc.update(update["$set"])
                return
        if upsert:
            new_doc = dict(filt)
            if "$set" in update:
                new_doc.update(update["$set"])
            self.insert_one(new_doc)

    def delete_one(self, filt):
        for i, doc in enumerate(self._data):
            if self._match(doc, filt):
                self._data.pop(i)
                return

    def count_documents(self, filt=None):
        filt = filt or {}
        return sum(1 for doc in self._data if self._match(doc, filt))

    def create_index(self, *args, **kwargs):
        pass   # no-op for in-memory

    def sort(self, key_or_list, direction=1):
        return self   # FakeCollection.sort is no-op; use _FakeCursor.sort

    def limit(self, n):
        return self


class _FakeCursor(list):
    """List that also has a .sort() and .limit() method so find().sort().limit() works."""
    def sort(self, key, direction=1):
        reverse = (direction == -1)
        sort_key = key[0] if isinstance(key, list) else key
        try:
            # Call the built-in list sort (not self.sort) to avoid recursion
            list.sort(self, key=lambda d: (d.get(sort_key) or ''), reverse=reverse)
        except Exception:
            pass
        return self

    def limit(self, n):
        del self[n:]
        return self


# ── FakeDB: one FakeCollection per collection name ───────────
class FakeDB:
    """Holds multiple FakeCollections keyed by name."""

    def __init__(self):
        self._cols = {}

    def _get(self, name: str) -> FakeCollection:
        if name not in self._cols:
            self._cols[name] = FakeCollection(name)
        return self._cols[name]

    def __getattr__(self, name: str):
        return self._get(name)

    def __getitem__(self, name: str):
        return self._get(name)


_fake_db: FakeDB = None


def _get_fake_db() -> FakeDB:
    """Return (and initialise) the in-memory FakeDB, pre-loaded with seed data."""
    global _fake_db
    if _fake_db is not None:
        return _fake_db

    _fake_db = FakeDB()

    # Pre-load scheme seed data
    try:
        from database.seed import SCHEMES_DATA
        import copy
        from bson import ObjectId
        for doc in SCHEMES_DATA:
            d = copy.deepcopy(doc)
            d["_id"] = ObjectId()
            _fake_db.schemes._data.append(d)
        print(f"[FakeDB] Loaded {len(SCHEMES_DATA)} schemes into memory.")
    except Exception as e:
        print(f"[FakeDB] Could not load seed data: {e}")

    return _fake_db


# ── Primary DB accessor ───────────────────────────────────────
def get_db():
    """Return the MongoDB database instance (lazy singleton).
    Falls back to FakeDB when MongoDB is unavailable."""
    global _client, _db, _offline

    if _offline:
        return _get_fake_db()

    if _db is not None:
        return _db

    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/schemenavigator")
    db_name   = os.getenv("MONGO_DB_NAME", "schemenavigator")

    try:
        _client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)
        _client.admin.command("ping")
        _db = _client[db_name]
        print(f"[MongoDB] Connected to '{db_name}'")
        _create_indexes(_db)
        return _db
    except Exception as e:
        print(f"[MongoDB] Connection failed: {e}")
        print("[MongoDB] Switching to in-memory FakeDB for offline mode.")
        _client = None
        _db     = None
        _offline = True
        return _get_fake_db()


def _create_indexes(db):
    """Create indexes for fast queries (real MongoDB only)."""
    try:
        db.users.create_index([("email", ASCENDING)], unique=True)
        db.user_profiles.create_index([("user_id", ASCENDING)], unique=True)
        db.schemes.create_index([("slug", ASCENDING)], unique=True)
        db.schemes.create_index([("category", ASCENDING)])
        db.schemes.create_index([("is_active", ASCENDING)])
        db.schemes.create_index([
            ("name",       TEXT),
            ("short_desc", TEXT),
            ("tags",       TEXT),
            ("ministry",   TEXT),
        ], name="scheme_text_index")
        db.saved_schemes.create_index(
            [("user_id", ASCENDING), ("scheme_id", ASCENDING)], unique=True)
        db.applications.create_index([("user_id", ASCENDING)])
        db.applications.create_index([("scheme_id", ASCENDING)])
        db.chat_sessions.create_index([("session_key", ASCENDING)], unique=True)
        db.chat_sessions.create_index([("user_id", ASCENDING)])
    except Exception as e:
        print(f"[MongoDB] Index creation warning: {e}")


# ── Shortcut accessors ────────────────────────────────────────
def users():          return get_db().users
def user_profiles():  return get_db().user_profiles
def schemes():        return get_db().schemes
def saved_schemes():  return get_db().saved_schemes
def applications():   return get_db().applications
def chat_sessions():  return get_db().chat_sessions
def chat_messages():  return get_db().chat_messages
def scheme_reviews():  return get_db().scheme_reviews
def beneficiaries():   return get_db().beneficiaries