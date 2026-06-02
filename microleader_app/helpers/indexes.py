"""Index creation, run once on application startup."""

from pymongo import ASCENDING, DESCENDING
from pymongo.database import Database

from microleader_app.core.config import get_settings


def create_indexes(db: Database) -> None:
    """Create indexes that keep per-app 'top N' queries fast.

    Compound index on (client_app_id ASC, score DESC, created_at ASC) so a
    query filtered by app and sorted by score (ties broken by earliest
    submission) is fully served by the index. Creating an existing index
    is a no-op.
    """
    collection = get_settings().leaderboard_collection
    db[collection].create_index(
        [
            ("client_app_id", ASCENDING),
            ("score", DESCENDING),
            ("created_at", ASCENDING),
        ],
        name="app_score_desc",
    )
