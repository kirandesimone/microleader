"""Leaderboard data-access functions (synchronous PyMongo)."""

from pymongo import ASCENDING, DESCENDING
from pymongo.database import Database

from microleader_app.core.config import get_settings
from microleader_app.models.score import ScoreCreate, utc_now


def _collection(db: Database):
    return db[get_settings().leaderboard_collection]


def save_score(payload: ScoreCreate, db: Database) -> dict:
    """Insert a new score and return the stored document."""
    doc = {
        "client_app_id": payload.client_app_id,
        "player": payload.player,
        "score": payload.score,
        "created_at": utc_now(),
    }
    result = _collection(db).insert_one(doc)
    doc["_id"] = result.inserted_id
    return doc


def get_top_scores(client_app_id: str, limit: int, db: Database) -> list[dict]:
    """Return the highest scores for one app, sorted desc (ties: earliest first)."""
    cursor = (
        _collection(db)
        .find({"client_app_id": client_app_id})
        .sort([("score", DESCENDING), ("created_at", ASCENDING)])
        .limit(limit)
    )
    return list(cursor)
