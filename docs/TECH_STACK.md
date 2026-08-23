# Technology & Integration Overview

## Core API

| Component | Technology |
|-----------|------------|
| Framework | FastAPI 0.110+ |
| Server | Uvicorn (ASGI) |
| Validation | Pydantic v2 |
| Settings | pydantic-settings |
| ORM | SQLAlchemy 2 (async) |
| Migrations | Alembic |

## Data & Cache

| Component | Technology |
|-----------|------------|
| Primary DB | PostgreSQL 15+ |
| Cache | Redis 7 |
| Task Queue | Celery + Redis |

## Auth & Security

| Feature | Implementation |
|---------|----------------|
| Auth | JWT Bearer (OAuth2 password flow) |
| Hashing | passlib + bcrypt |
| CORS | FastAPI CORSMiddleware |
| Rate limit | Redis sliding window |

## Messaging (Optional)

| Integration | Use Case |
|-------------|----------|
| Apache Kafka | Event streaming between services |
| Azure Service Bus | Enterprise queue |
| Webhooks | Outbound HTTP callbacks |

## DevOps

| Tool | Purpose |
|------|---------|
| Docker | Container image |
| docker-compose | Local full stack |
| Kubernetes | Production orchestration |
| GitHub Actions | CI lint + test |
| Prometheus | Metrics `/metrics` |

## Third-Party Integrations

- SendGrid / SMTP — email
- Twilio — SMS
- Razorpay / Stripe — payments
- S3 / Azure Blob — file storage
