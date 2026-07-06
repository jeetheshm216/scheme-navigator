# test_mongodb.py
# ============================================================
#  Run this to verify your MongoDB connection works
#  Usage:  python test_mongodb.py
# ============================================================

import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI     = os.getenv("MONGO_URI", "mongodb://localhost:27017/schemenavigator")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "schemenavigator")


def test_mongodb():
    print(f"Testing MongoDB connection...")
    print(f"URI    : {MONGO_URI}")
    print(f"DB Name: {MONGO_DB_NAME}")
    print()

    try:
        from pymongo import MongoClient
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)

        # Ping the server
        client.admin.command("ping")
        print("✅  MongoDB connected successfully!")

        # Test database access
        db = client[MONGO_DB_NAME]
        collections = db.list_collection_names()
        print(f"✅  Database '{MONGO_DB_NAME}' accessible")
        print(f"    Collections: {collections if collections else '(empty — will be created on first run)'}")

        # Test write
        test_col = db["_connection_test"]
        test_col.insert_one({"test": True})
        test_col.drop()
        print("✅  Read/write working\n")
        print("You can now run:  python app.py")

    except Exception as e:
        print(f"❌  MongoDB connection failed: {e}")
        print()
        print("Solutions:")
        print("  Option A (Local MongoDB):")
        print("    1. Download MongoDB Community from https://www.mongodb.com/try/download/community")
        print("    2. Install and start the service")
        print("    3. Run this test again")
        print()
        print("  Option B (MongoDB Atlas — free cloud, easier):")
        print("    1. Go to https://cloud.mongodb.com and sign up free")
        print("    2. Create a free M0 cluster")
        print("    3. Click Connect → Drivers → copy the connection string")
        print("    4. Paste into .env as: MONGO_URI=mongodb+srv://...")
        print("    5. Run this test again")


if __name__ == "__main__":
    test_mongodb()