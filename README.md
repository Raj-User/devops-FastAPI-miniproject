# FastAPI DevOps Starter App

## How to Run

### Using Docker Compose
```bash
docker-compose up --build
```
- App: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

### Stop the app
```bash
docker-compose down
```

### Run locally without Docker
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app:app --reload --port 8000
```

### Run tests
```bash
pytest tests/ -v
```

---

## Production Improvements Made

| # | What | Why |
|---|------|-----|
| 1 | Multi-stage Docker build | Smaller image, no build tools in production |
| 2 | Non-root user in Docker | Security — app does not run as root |
| 3 | Docker HEALTHCHECK | Auto-restarts if app becomes unhealthy |
| 4 | .dockerignore | Keeps secrets and dev files out of the image |
| 5 | Environment variables via .env | No hardcoded secrets |
| 6 | Structured logging | Readable logs for monitoring tools |
| 7 | Postgres healthcheck + depends_on | App only starts after DB is ready |

---

## What I Would Do Next for Scaling

1. Add Alembic for database migrations
2. Add Nginx as reverse proxy
3. Add Redis for caching
4. Deploy to Kubernetes with autoscaling (HPA)
5. Push Docker image to ECR/Docker Hub in CI
6. Add Prometheus + Grafana for monitoring
7. Add Sentry for error tracking
