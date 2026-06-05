# Mediscan AI

Monorepo for the Mediscan AI platform.

## Services

- `backend/` — Spring Boot microservice
- `ai-service/` — FastAPI ML microservice
- `frontend/` — React application
- `infrastructure/` — Docker Compose and deploy configs
- `docs/` — Architecture and API documentation

## Getting started

From `infrastructure/`:

```bash
docker compose up --build
```

## Structure

Each service is containerized and wired together in `infrastructure/docker-compose.yml`.
