# TallyHub API

[![API](https://github.com/heckerle/tallyhub/actions/workflows/api.yml/badge.svg)](https://github.com/heckerle/tallyhub/actions/workflows/api.yml)

A personal finance REST API: accounts, transactions and net-worth snapshots, with
JWT login. Built with FastAPI and Postgres. This is Project 1 of the
[TallyHub roadmap](../../docs/plan.md); ship date Dec 20, 2026.

## Status

Shipped Dec 20, 2026. The MVP endpoints are live: JWT login, and CRUD for accounts, transactions and net-worth
snapshots, each scoped to the logged-in user. The schema is managed by Alembic migrations.
Design notes: [ADR 0002](../../docs/decisions/0002-database-access.md) (database),
[ADR 0003](../../docs/decisions/0003-authentication.md) (authentication) and
[ADR 0004](../../docs/decisions/0004-resource-design.md) (resource design).

## Architecture

```mermaid
flowchart LR
    client["Client<br/>(curl, Swagger UI, apps)"]

    subgraph api["FastAPI app (uvicorn)"]
        direction TB
        routers["Routers<br/>auth · accounts · transactions · snapshots"]
        deps["Dependencies<br/>CurrentUser · DbSession"]
        security["security.py<br/>Argon2 hashing · JWT sign/verify"]
        schemas["Pydantic schemas<br/>request validation · responses"]
        orm["SQLAlchemy models"]
        routers --> deps
        routers --> schemas
        deps --> security
        routers --> orm
    end

    db[("Postgres 17<br/>users · accounts ·<br/>transactions · snapshots")]
    alembic["Alembic migrations"]

    client -- "HTTPS + Bearer JWT" --> routers
    orm --> db
    alembic -- "schema changes" --> db
```

A request arrives at a router. Pydantic validates its body, and the `CurrentUser`
dependency verifies the bearer token and loads the user. Each query is then filtered
to that user before it reaches Postgres through SQLAlchemy. Alembic owns the schema;
the app never creates tables itself.

## Screenshots

Every endpoint, grouped by resource, in the generated OpenAPI docs at `/docs`:

![Swagger UI endpoint list](docs/screenshots/01-endpoints.png)

`GET /auth/me` after logging in with **Authorize**; the bearer token is sent automatically:

![Authenticated request to /auth/me](docs/screenshots/02-auth-me.png)

Transactions for one account, filtered by date and paginated, with exact decimal amounts:

![Transaction list response](docs/screenshots/03-transactions.png)

Net-worth snapshots computed from the transactions above:

![Snapshot list response](docs/screenshots/04-snapshots.png)

## Authentication

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/auth/register` | none | JSON `{"email", "password"}` (8 to 72 chars). 201, or 409 if the email is taken |
| POST | `/auth/login` | none | Form fields `username` (email) and `password`. Returns a bearer token |
| GET | `/auth/me` | bearer | The current user |

```bash
curl -X POST localhost:8000/auth/register -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "correct-horse"}'
TOKEN=$(curl -s -X POST localhost:8000/auth/login \
  -d "username=user@example.com&password=correct-horse" | python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
curl localhost:8000/auth/me -H "Authorization: Bearer $TOKEN"
```

In Swagger UI (`/docs`), use **Authorize** to log in once for every protected endpoint.
Tokens expire after `ACCESS_TOKEN_EXPIRE_MINUTES` (default 30).

## Finance endpoints

Every endpoint below needs a bearer token and only ever sees the caller's own data.
Another user's resource returns 404, the same as one that doesn't exist.

| Method | Path | Description |
|---|---|---|
| POST | `/accounts` | Create an account: `name`, `type` (checking, savings, credit, investment, cash), `currency` (default `USD`) |
| GET | `/accounts` | List accounts |
| GET, PATCH, DELETE | `/accounts/{id}` | Read, partly update or delete an account (deleting removes its transactions) |
| POST | `/accounts/{id}/transactions` | Add a transaction: `amount`, `description`, `occurred_on`, optional `category` |
| GET | `/accounts/{id}/transactions` | List newest first. Query: `start`, `end` (inclusive dates), `limit` (1 to 200, default 50), `offset` |
| GET, PATCH, DELETE | `/accounts/{id}/transactions/{tid}` | Read, partly update or delete a transaction |
| POST | `/snapshots` | Record net worth on `as_of` (default today): the sum of all transactions up to that date. 409 if one exists for that date |
| GET | `/snapshots` | List snapshots, oldest first |
| DELETE | `/snapshots/{id}` | Delete a snapshot |

Amounts are signed decimals with two places, sent and returned as JSON strings
(`"-42.50"`) so they never pass through binary floats. Negative means money out.

```bash
AUTH="Authorization: Bearer $TOKEN"
ACCOUNT=$(curl -s -X POST localhost:8000/accounts -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"name": "Checking", "type": "checking"}' | python -c "import sys, json; print(json.load(sys.stdin)['id'])")
curl -X POST localhost:8000/accounts/$ACCOUNT/transactions -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"amount": "2500.00", "description": "Paycheck", "occurred_on": "2026-12-15"}'
curl -X POST localhost:8000/snapshots -H "$AUTH" -H "Content-Type: application/json" -d '{}'
```

## Layout

```
services/api/
├── app/
│   ├── main.py        creates the FastAPI app and plugs in the routers
│   ├── config.py      settings read from environment variables
│   ├── db.py          SQLAlchemy engine, sessions and the model base class
│   ├── models.py      ORM models (one class per table)
│   ├── schemas.py     Pydantic request and response models
│   ├── security.py    password hashing and JWT access tokens
│   ├── deps.py        shared dependencies (database session, current user)
│   └── routers/       one module per resource: auth, accounts, transactions, snapshots
├── migrations/        Alembic environment and versioned migration scripts
├── tests/             pytest tests
├── alembic.ini        Alembic configuration
└── pyproject.toml     dependencies and tool settings (pytest, ruff)
```

## Run it in Docker

You need only Docker. This builds the image, starts Postgres, applies migrations and
serves the API at http://localhost:8000/docs:

```bash
cp .env.example .env            # then change the password and JWT key
docker compose up --build
```

## Develop it locally

You need Python 3.12+ and Docker.

```bash
# 1. Start Postgres (from the repo root)
cp .env.example .env            # then change the password
docker compose up -d db

# 2. Create a virtual environment and install the API with its dev tools
cd services/api
python3.12 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# 3. Create the tables
alembic upgrade head

# 4. Start the API with auto-reload
uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs.

## Database migrations

Run these from `services/api` with the virtual environment active. The database URL
comes from `DATABASE_URL` (see `.env.example` at the repo root).

```bash
alembic upgrade head                              # apply all pending migrations
alembic revision --autogenerate -m "add budgets"  # draft a migration from model changes
alembic downgrade -1                              # roll back the latest migration
alembic history                                   # list migrations
```

Always read an autogenerated script before committing it: Alembic can miss some
changes (renames, for example) and generates a drop plus an add instead.

## Test and lint

```bash
cd services/api
pytest                          # run the tests (needs Postgres running)
ruff check . && ruff format .   # lint, then format
```

Tests create and use a separate `<database>_test` database (for example `tallyhub_test`),
and roll back every test's changes, so they never touch development data.

CI ([`.github/workflows/api.yml`](../../.github/workflows/api.yml)) runs lint, the
migrations against an empty Postgres 17 and the full test suite on every pull request
that touches `services/api/`, and on every push to `main`. After a push to `main` passes, it also
[deploys to AWS](../../infra/aws/README.md#automatic-deploys).

## v2 list

Ideas that are out of scope for the Dec 20 ship date go here.

- Rate limiting
- CSV import endpoint
- Refresh tokens and token revocation (see ADR 0003)
- Constant-time login for unknown emails (hash a dummy password so response timing doesn't reveal which emails exist)
- Opening balances and multi-currency net worth (see ADR 0004)
- Cursor pagination and pagination for accounts and snapshots
