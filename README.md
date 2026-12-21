# noob-dev-api

Backend API for **noob-dev**, an interactive platform for learning Python through
lessons, practice problems, and an in-browser code sandbox. Built with FastAPI,
SQLModel, and Supabase (Postgres + Auth).

## Features

- **Lessons** — Structured, ordered lesson content organized by topic and
  difficulty. Each lesson is JSON-backed with mixed section types (text, code
  examples, tips, warnings, challenges).
- **Problems** — Multiple Choice, Short Answer, and Code problems with test
  cases, starter code, and automatic grading.
- **Code Sandbox** — Safe code execution via Docker (local dev) or the Piston
  API (production). Network-disabled, memory/CPU-limited, read-only FS.
- **User Progress & Dashboard** — Tracks submissions, success rates, per-topic
  stats, streak days, and strongest/weakest categories.
- **Admin Role** — Email-allowlisted admin users can create, update, and
  delete lessons and problems via JWT-protected endpoints.
- **Supabase Auth** — JWT-based authentication via Supabase.

## Tech Stack

- **FastAPI** (0.119) + **Uvicorn**
- **SQLModel** / **SQLAlchemy 2** on **PostgreSQL** (Supabase) — falls back to
  SQLite (`test.db`) locally
- **Supabase** Python client for auth
- **Docker SDK** for the local sandbox; **Piston** HTTP API for production
- **Pydantic v2** for schemas

## Project Structure

```
app/
  main.py              FastAPI app, CORS, router registration, lifespan
  database.py          SQLModel engine + session
  models.py            Lesson, Problem, UserSubmission, UserProgress
  core/                Config (pydantic-settings) + auth helpers
  dependencies/        Admin-check dependencies
  routes/
    users.py           Register, login, /me, /profile
    lessons.py         CRUD + topic filtering
    problems.py        CRUD + answer validation
    dashboard.py       Per-user stats and submission history
    sandbox.py         Code execution (Docker or Piston)
  schemas/             Pydantic request/response models
docs/
  api_overview.md      Full endpoint reference
  auth_flows.md        Auth flow diagrams
  schemas.md           Schema reference
scripts/
  seed_lessons.py      Seed lesson catalog
  seed_problems.py     Seed problem catalog
generate_openapi.py    Dump OpenAPI spec to JSON
```

## Getting Started

### Prerequisites

- Python 3.11+
- Supabase project (or any Postgres instance) — optional; SQLite works for
  local-only development
- Docker Desktop — only needed if you want the local sandbox

### Setup

```bash
python -m venv venv
source venv/Scripts/activate      # Windows (bash)
# or: venv\Scripts\activate       # Windows (cmd/powershell)
pip install -r requirements.txt
cp .env.example .env              # then edit values
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. Interactive docs are at
`http://127.0.0.1:8000/docs`.

### Environment Variables

See `.env.example`. Key values:

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Postgres connection string (Supabase pooler recommended) |
| `SECRET_KEY` | JWT signing key |
| `ALGORITHM` | JWT algorithm (default `HS256`) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token TTL |
| `ADMIN_EMAILS` | Comma-separated emails granted admin role |
| `USE_DOCKER` | `true` → local Docker sandbox; unset/`false` → Piston API |

### Seeding Data

```bash
python scripts/seed_problems.py
python scripts/seed_lessons.py
```

## API

Full endpoint reference lives in [`docs/api_overview.md`](docs/api_overview.md).
Summary:

| Group | Endpoints |
|---|---|
| Users | `POST /users/register`, `POST /users/login`, `GET /users/me`, `GET /users/profile` |
| Lessons | `GET /lessons`, `GET /lessons/{id}`, `GET /lessons/topic/{topic}`, `POST/PUT/DELETE /lessons` (admin) |
| Problems | `GET /problems`, `GET /problems/{id}`, `POST /problems/{id}/validate`, `POST/PUT/DELETE /problems` (admin) |
| Dashboard | `GET /dashboard/{user_id}`, `GET /dashboard/{user_id}/submissions` |
| Sandbox | `POST /sandbox/execute` (Python code runner) |

Admin endpoints require a Supabase Bearer token whose email is listed in
`ADMIN_EMAILS`.

### Regenerate OpenAPI Spec

```bash
python generate_openapi.py
```

## Data Model

- **Lesson** — `title`, `topic`, `difficulty`, `order`, `description`,
  `content` (JSON sections), `related_problems`
- **Problem** — `title`, `description`, `type`
  (`Multiple Choice` | `Short Answer` | `Code`), `category`, `difficulty`,
  `language`, `code_example`, `correct_answer`, `options`, `test_cases`
- **UserSubmission** — one record per attempt (`user_id`, `problem_id`,
  `submitted_answer`, `is_correct`, `time_spent_seconds`)
- **UserProgress** — aggregated counters per user
  (`problems_attempted`, `problems_solved`, `total_submissions`, `streak_days`)

## Deployment

A `procfile` is included for Heroku-style deployment. Set `USE_DOCKER=false`
(or leave unset) in production to route sandbox execution through Piston
rather than a local Docker daemon. Update the CORS `origins` list in
`app/main.py` to include your production frontend URL.
