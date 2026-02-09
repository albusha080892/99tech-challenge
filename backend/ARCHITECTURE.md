# Problem 6: Architecture (FastAPI + Vue)

## Goal (assumptions)
A CRUD service (items) with a Vue frontend:
- Create/read/update/delete items
- Works locally and can scale to production
- Basic security + observability

## High-level design
Browser (Vue) -> CDN/WAF -> Load Balancer -> API (FastAPI, stateless) -> Database (Postgres)
                                             |-> Cache (Redis, optional)
                                             |-> Queue/Worker (optional)

### Frontend (Vue)
- Static assets built and served from a CDN
- Calls API via HTTPS
- Uses environment variable for API base URL

### API (FastAPI)
- Stateless containers (Docker) behind a load balancer
- Pydantic validation at boundaries
- OpenAPI docs for integration/testing
- Health endpoints (/health) and readiness checks

### Database
- Postgres as source of truth
- Table: items(id UUID PK, name TEXT, created_at, updated_at, version INT)
- Transactions for multi-step writes
- Add optimistic concurrency (version) to avoid lost updates

### Cache (optional)
- Redis cache-aside for hot reads (GET /items/{id})
- Invalidate cache on update/delete

### Async work (optional)
- Queue + workers for tasks that shouldn't block requests:
  - audit logs, email/webhooks, analytics events

## Reliability
- Multiple instances across >=2 availability zones
- Autoscaling on latency/RPS/CPU
- DB backups + point-in-time restore
- Rate limiting at edge + API fallback

## Security
- TLS everywhere
- AuthN: JWT/OAuth (or session cookies depending on app)
- AuthZ: per-resource permission checks
- Input validation + size limits
- Secrets via secret manager

## Observability
- Structured logs with request IDs
- Metrics: latency (p50/p95/p99), error rate, DB latency, cache hit rate
- Distributed tracing (OpenTelemetry) across API + DB
