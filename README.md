# FastAPI Microservice Template

**Production-Ready Clean Architecture** — FastAPI microservice boilerplate for Kubernetes, event-driven systems, and high-load APIs.

> A gold-standard FastAPI setup reflecting enterprise patterns: layered architecture, async I/O, JWT auth, Celery workers, Docker, and observability hooks.

---

## Overview

This template is a **reference microservice skeleton** used as the base for order services, notification APIs, user services, and gateway-backed platforms. It follows the same documentation and project layout style used across enterprise Django/FastAPI portfolios.

---

## Screenshots

### Swagger / OpenAPI Docs
![FastAPI Swagger Docs](docs/screenshots/fastapi-swagger-docs.png)

### Microservices Architecture
![Microservices Architecture](docs/screenshots/microservices-architecture.png)

---

## Features

| Feature | Description |
|---------|-------------|
| **Clean Architecture** | Routes → Services → Repositories → Models |
| **OpenAPI / Swagger** | Auto-generated docs at `/docs` and `/redoc` |
| **JWT Auth** | Bearer token middleware + role scopes |
| **Async SQLAlchemy** | PostgreSQL with async sessions |
| **Redis Cache** | Response cache + rate limiting |
| **Celery Tasks** | Background jobs + scheduled tasks |
| **Health Checks** | `/health`, `/ready` for K8s probes |
| **Docker Ready** | Dockerfile + docker-compose stack |
| **Structured Logging** | JSON logs for ELK / CloudWatch |

---

## Project Structure

```
FastAPI-Microservice-Template/
├── app/
│   ├── main.py                 # FastAPI app factory
│   ├── api/
│   │   ├── routes/             # HTTP endpoints (thin)
│   │   └── deps.py             # Dependency injection
│   ├── core/
│   │   ├── config.py           # Settings (pydantic-settings)
│   │   └── security.py         # JWT, password hashing
│   ├── services/               # Business logic layer
│   ├── repositories/           # Database access
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic request/response DTOs
│   └── tasks/                  # Celery background tasks
├── docs/
├── tests/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

Full design: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---

## Technology Stack

| Layer | Stack |
|-------|-------|
| API | FastAPI, Uvicorn, Pydantic v2 |
| Database | PostgreSQL, SQLAlchemy 2 (async) |
| Cache | Redis |
| Queue | Celery + Redis broker |
| Auth | JWT (python-jose), OAuth2 password flow |
| Messaging | Kafka-ready event publisher (optional) |
| Deploy | Docker, Kubernetes, Nginx ingress |
| Observability | Prometheus metrics, structured logs |

Details: [docs/TECH_STACK.md](docs/TECH_STACK.md)

---

## Quick Start

```bash
git clone https://github.com/officialmohit-cloud/FastAPI-Microservice-Template.git
cd FastAPI-Microservice-Template
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: **http://127.0.0.1:8000/docs**

Docker:

```bash
docker-compose up --build
```

Setup guide: [docs/SETUP.md](docs/SETUP.md)

---

## API Endpoints (Sample)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Liveness probe |
| GET | `/ready` | Readiness probe |
| POST | `/api/v1/auth/token` | JWT login |
| GET | `/api/v1/users/me` | Current user |
| GET | `/api/v1/items` | List items |
| POST | `/api/v1/items` | Create item |

---

## Design Principles

- **Thin routes** — validation + call service, no business logic in routes
- **Services layer** — all rules in `app/services/`
- **Repository pattern** — DB queries isolated
- **12-factor config** — `.env` via pydantic-settings
- **Stateless pods** — horizontal scale on Kubernetes

---

## Documentation

| Doc | Purpose |
|-----|---------|
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | Layers, data flow, K8s deployment |
| [TECH_STACK.md](docs/TECH_STACK.md) | Integrations & infrastructure |
| [SETUP.md](docs/SETUP.md) | Local dev & production deploy |

---

## Author

**Mohit** — [officialmohit-cloud](https://github.com/officialmohit-cloud)

Enterprise APIs | Microservices | High-load systems

---

## License

Open-source reference template. Use as a starting point for production services.
