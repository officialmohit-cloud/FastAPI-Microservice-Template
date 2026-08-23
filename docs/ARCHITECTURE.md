# Architecture — FastAPI Microservice Template

## Clean Architecture Layers

```
Client / API Gateway
        │
        ▼
┌───────────────────┐
│   API Routes      │  ← HTTP, validation, auth deps
└─────────┬─────────┘
          ▼
┌───────────────────┐
│   Services        │  ← Business rules
└─────────┬─────────┘
          ▼
┌───────────────────┐
│   Repositories    │  ← DB queries
└─────────┬─────────┘
          ▼
┌───────────────────┐
│ PostgreSQL / Redis│
└───────────────────┘
```

## Microservice in Cluster

```
                    ┌─────────────┐
                    │ API Gateway │
                    └──────┬──────┘
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    Order Service    User Service   Notification Service
           │               │               │
           └───────────────┼───────────────┘
                           ▼
              PostgreSQL │ Redis │ Kafka
```

## Request Flow

1. Request hits Uvicorn worker
2. JWT middleware validates token (if protected route)
3. Route validates body via Pydantic schema
4. Service executes business logic
5. Repository reads/writes DB
6. Response serialized to JSON

## Background Jobs

| Task | Trigger |
|------|---------|
| Send email | Celery async after POST |
| Report export | Scheduled beat |
| Webhook retry | Queue consumer |

## Kubernetes Deployment

- **Deployment** — 3+ replicas, HPA on CPU
- **Service** — ClusterIP internal
- **Ingress** — Nginx / AWS ALB
- **Probes** — `/health` liveness, `/ready` readiness
- **Secrets** — K8s secrets / Azure Key Vault

## Security

- JWT access + refresh tokens
- CORS configured per environment
- Rate limiting via Redis
- Input validation on all schemas
- No secrets in code — `.env` only
