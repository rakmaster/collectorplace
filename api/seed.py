"""
Seed script for test accounts.

Usage (from project root):
  python -m api.seed

Or directly:
  python api/seed.py

Requires: MONGODB_URL env var or defaults to localhost:27018 (host-mapped port).
"""

import asyncio
import os
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27018")
DB_NAME = os.getenv("DB_NAME", "collectorplace")

TEST_USERS = [
    {
        "email": "admin@collectorplace.com",
        "name": "Admin User",
        "password": "admin123",
        "role": "admin",
    },
    {
        "email": "seller@collectorplace.com",
        "name": "Test Seller",
        "password": "seller123",
        "role": "seller",
    },
    {
        "email": "buyer@collectorplace.com",
        "name": "Test Buyer",
        "password": "buyer123",
        "role": "buyer",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGODB_URL)
    db = client[DB_NAME]
    users_collection = db["users"]

    for user in TEST_USERS:
        existing = await users_collection.find_one({"email": user["email"]})
        if existing:
            print(f"  ⟳ Already exists: {user['email']}")
            continue

        doc = {
            "email": user["email"],
            "name": user["name"],
            "hashed_password": hash_password(user["password"]),
            "role": user["role"],
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "is_active": True,
            "rating": 0.0,
            "total_sales": 0,
            "total_purchases": 0,
        }
        await users_collection.insert_one(doc)
        print(f"  ✓ Created: {user['email']} (role: {user['role']}, pass: {user['password']})")

    client.close()


if __name__ == "__main__":
    print("Seeding test users...")
    asyncio.run(seed())
    print("Done.")
