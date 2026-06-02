"""Pydantic models (request/response schemas) for the leaderboard."""

from datetime import datetime, timezone

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    """Timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class ScoreCreate(BaseModel):
    """Incoming payload when a client wants to save a score."""

    client_app_id: str = Field(
        ..., min_length=1, max_length=64, description="Identifier of the game/app"
    )
    player: str = Field(..., min_length=1, max_length=50, description="Player name")
    score: int = Field(..., ge=0, description="Score value (non-negative)")

    model_config = {
        "json_schema_extra": {
            "example": {"client_app_id": "snake-game", "player": "Alice", "score": 1500}
        }
    }


class ScoreOut(BaseModel):
    """Score as returned to clients."""

    id: str = Field(..., description="MongoDB document id")
    client_app_id: str
    player: str
    score: int
    created_at: datetime

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "65f0c2a1e4b0a1b2c3d4e5f6",
                "client_app_id": "snake-game",
                "player": "Alice",
                "score": 1500,
                "created_at": "2026-05-31T18:00:00Z",
            }
        }
    }


def serialize_score(doc: dict) -> dict:
    """Convert a Mongo document into a ScoreOut-compatible dict."""
    return {
        "id": str(doc["_id"]),
        "client_app_id": doc["client_app_id"],
        "player": doc["player"],
        "score": doc["score"],
        "created_at": doc["created_at"],
    }
