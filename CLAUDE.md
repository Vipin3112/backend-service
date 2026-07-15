# CLAUDE.md

Context for AI tools working in this repo during the live coding session.

## What this is

FastAPI service serving deployment event data. Built for a Zapier backend
interview: Part 1 (pre-work) is this repo as-is. Part 2 (live session) extends
it with a new feature given at the start of the call.

## Running it

```bash
source .venv/bin/activate
uvicorn app.main:app --reload   # http://localhost:8000, docs at /docs
pytest                          # run tests
```

## Architecture

Layered, one direction of dependency: `api -> service -> repository -> database`.

- `app/api/` — FastAPI routers. Parses query params, calls a service, maps the
  domain object to a response schema, returns an `APIResponse`. No business logic.
- `app/services/` — business logic and orchestration. Takes/returns domain
  models (`app/models/`), not API schemas.
- `app/repositories/` — data access. Filtering, pagination, lookups against
  `app/database/` (in-memory list of `Deployment` models). Swappable for a real
  DB without touching service/api layers.
- `app/mappers/` — `Deployment` (domain) -> `DeploymentResponse` (schema).
- `app/schemas/` — Pydantic request/response models, separate from domain
  models in `app/models/`.
- `app/exceptions/` + `app/handlers/` — domain exceptions (e.g.
  `DeploymentNotFoundException`) caught by a registered FastAPI exception
  handler and turned into the standard error envelope.

When adding a new endpoint, follow this same chain — don't put filtering/query
logic in the router, and don't put HTTP concerns (status codes, request
parsing) in the service or repository.

## Response shape

Every endpoint returns `APIResponse`:

```json
{ "success": true, "message": "...", "data": ..., "metadata": null }
```

`metadata` carries pagination info (`page`, `page_size`, `total_items`,
`total_pages`) on list endpoints, `null` elsewhere. Errors use the same
envelope with `success: false`, `data: null`. Keep new endpoints consistent
with this shape unless there's a specific reason to deviate — say so out loud
if you do.

## Data model

`Deployment`: `id`, `service`, `status` (`DeploymentStatus` enum: `SUCCESS`,
`FAILED`, `RUNNING`, `CANCELLED`), `duration` (seconds), `timestamp`,
`commit_sha`. Seed data lives in `app/data/seed_data.py`, 50 events across 5
services, weighted random status/duration (a few deployments are seeded with
unusually long durations for anomaly-detection-style features).

## Storage

In-memory only (`app/database/database.py`), populated once at startup via
`app/bootstrap.py`. No persistence between restarts — fine for this exercise,
call it out as a known tradeoff if a live-session feature needs it.
