from __future__ import annotations

import os
from datetime import datetime
from typing import Any, Dict, List

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = "support_ai"
COLLECTION_NAME = "messages"

_client = None


def get_client() -> MongoClient:
    global _client
    if _client is None:
        _client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
    return _client


def save_message(session_id: str, message: str, response: str, agents_used: List[str]) -> Dict[str, Any]:
    payload = {
        "session_id": session_id,
        "message": message,
        "response": response,
        "agents_used": agents_used,
        "timestamp": datetime.utcnow(),
    }
    result = get_client()[DB_NAME][COLLECTION_NAME].insert_one(payload)
    payload["_id"] = str(result.inserted_id)
    return payload


def get_history(session_id: str) -> List[Dict[str, Any]]:
    docs = list(
        get_client()[DB_NAME][COLLECTION_NAME]
        .find({"session_id": session_id})
        .sort("timestamp", 1)
    )
    for doc in docs:
        doc["_id"] = str(doc["_id"])
        if isinstance(doc.get("timestamp"), datetime):
            doc["timestamp"] = doc["timestamp"].isoformat()
    return docs
