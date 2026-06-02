# microleader

A small FastAPI + PyMongo leaderboard microservice for CS361. Saves scores and
returns the top N (default 10) per game/app.

## Layout

```
microleader_app/
├── main.py                 # FastAPI app, lifespan (mongo client + indexes)
├── core/
│   ├── config.py           # env-based settings (pydantic-settings)
│   └── mongo.py            # sync MongoClient + get_db dependency
├── models/
│   └── score.py            # Pydantic schemas (ScoreCreate, ScoreOut)
├── helpers/
│   └── indexes.py          # compound index for fast top-N queries
├── services/
│   └── leaderboard.py      # data-access: save_score, get_top_scores
└── api/
    └── client.py           # routes
```

## Setup (uv)

```bash
cd microleader
uv sync
cp .env.mongodb.example .env.mongodb   # optional; defaults to localhost/cs361
```

Make sure MongoDB is reachable (defaults to `mongodb://localhost:27017`, db `cs361`).

## Run

```bash
uv run microleader
# or: uv run uvicorn microleader_app.main:app --reload --port 8001
```

Docs: http://127.0.0.1:8001/docs

## Endpoints

| Method | Path                                | Description                 |
|--------|-------------------------------------|-----------------------------|
| POST   | `/leaderboard/scores`               | Save a score                |
| GET    | `/leaderboard/{client_app_id}/top`  | Top N for an app (1–100)    |
| GET    | `/health`                           | Liveness check              |

### Save a score

```bash
curl -X POST http://127.0.0.1:8001/leaderboard/scores \
  -H "Content-Type: application/json" \
  -d '{"client_app_id": "snake-game", "player": "Alice", "score": 1500}'
```

### Top 10 for an app

```bash
curl http://127.0.0.1:8001/leaderboard/snake-game/top
# optional: ?limit=5  (1–100)
```

Scores are scoped per `client_app_id`, sorted by score descending, with the
earliest submission winning ties.
