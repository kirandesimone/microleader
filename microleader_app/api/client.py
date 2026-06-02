"""Leaderboard routes: save a score and fetch the top N scores for an app."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pymongo.database import Database

from microleader_app.core.mongo import get_db
from microleader_app.models.score import ScoreCreate, ScoreOut, serialize_score
from microleader_app.services import leaderboard

router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.post(
    "/scores",
    response_model=ScoreOut,
    status_code=status.HTTP_201_CREATED,
    summary="Save a score",
)
def save_score(
    payload: ScoreCreate,
    db: Database = Depends(get_db),
):
    """Insert a new score into the leaderboard."""
    doc = leaderboard.save_score(payload, db)
    return serialize_score(doc)


@router.get(
    "/{client_app_id}/top",
    response_model=List[ScoreOut],
    summary="Get the top scores for an app",
)
def get_top_scores(
    client_app_id: str,
    limit: int = Query(10, ge=1, le=100, description="How many scores to return"),
    db: Database = Depends(get_db),
):
    """Return the highest scores for one app, sorted descending (default top 10)."""
    docs = leaderboard.get_top_scores(client_app_id, limit, db)
    return [serialize_score(d) for d in docs]
