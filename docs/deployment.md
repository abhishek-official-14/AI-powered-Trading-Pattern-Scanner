# Deployment Guide

## Local production stack

```bash
docker compose up --build
```

- Web: http://localhost:3000
- API: http://localhost:8000
- OpenAPI: http://localhost:8000/docs

## Environment variables

| Variable | Service | Purpose |
| --- | --- | --- |
| `DATABASE_URL` | backend | Async PostgreSQL SQLAlchemy URL |
| `REDIS_URL` | backend | Redis cache and job coordination URL |
| `SCREENSHOT_DIR` | backend | Persistent screenshot storage path |
| `NEXT_PUBLIC_API_URL` | web | Browser-accessible API base URL |

## Production notes

1. Put PostgreSQL, Redis, screenshots, and logs on persistent storage.
2. Run the FastAPI service with multiple Uvicorn workers behind a TLS reverse proxy.
3. Configure a background scheduler or queue workers for high-frequency scans.
4. Place `/screenshots` behind object storage/CDN for heavy usage.
5. Add API authentication before exposing watchlist and alert management publicly.
