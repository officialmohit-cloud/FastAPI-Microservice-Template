# Setup Guide

## Prerequisites

- Python 3.11+
- Docker (optional)
- PostgreSQL + Redis (or use docker-compose)

## Local Development

```bash
git clone https://github.com/officialmohit-cloud/FastAPI-Microservice-Template.git
cd FastAPI-Microservice-Template
python -m venv venv
source venv/bin/activate       # Linux/macOS
venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

## Environment

Create `.env`:

```env
APP_NAME=FastAPI Microservice
DEBUG=True
DATABASE_URL=sqlite+aiosqlite:///./app.db
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=change-me-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

## Run API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health: http://127.0.0.1:8000/health

## Docker Compose

```bash
docker-compose up --build
```

Starts: API + PostgreSQL + Redis

## Celery Worker

```bash
celery -A app.tasks.celery_app worker -l info
```

## Tests

```bash
pytest tests/ -v
```

## Production Checklist

- [ ] `DEBUG=False`
- [ ] PostgreSQL + Redis managed services
- [ ] HTTPS + secure JWT secret
- [ ] K8s probes configured
- [ ] Centralized logging enabled
