# URL Shortener API

FastAPI + PostgreSQL + Redis. Rate limited, click-tracked.

## Stack
- FastAPI — REST API
- PostgreSQL — persistent storage
- Redis — click counter cache + rate limiting

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | `/shorten` | Create short URL |
| GET | `/{code}` | Redirect to original |
| GET | `/stats/{code}` | Click analytics |

## Quick Test (curl)

```bash
# shorten a URL
curl -X POST http://localhost:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com"}'

# check stats
curl http://localhost:8000/stats/abc1234

# Swagger UI
open http://localhost:8000/docs
```

## Run

```bash
cp .env.example .env          # fill in your values
docker-compose up -d          # starts postgres + redis
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Deploy to Railway
1. Push to GitHub
2. New project → Deploy from repo
3. Add PostgreSQL + Redis plugins
4. Set env vars from `.env.example`
