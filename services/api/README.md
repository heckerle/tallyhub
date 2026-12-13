# TallyHub API

A personal finance REST API: accounts, transactions and net-worth snapshots, with
JWT login. Built with FastAPI and Postgres. This is Project 1 of the
[Side Project Sprint](../../docs/plan.md); ship date Dec 20, 2026.

## Status

Scaffold only: the app starts and serves its OpenAPI docs. Next up: `/health`,
then the database layer (SQLAlchemy + Alembic), the three resources, and JWT login.

## Layout

```
services/api/
├── app/
│   ├── main.py        creates the FastAPI app and plugs in the routers
│   ├── config.py      settings read from environment variables
│   └── routers/       one module per group of endpoints
├── tests/             pytest tests
└── pyproject.toml     dependencies and tool settings (pytest, ruff)
```

## Run it locally

You need Python 3.12+ and Docker.

```bash
# 1. Start Postgres (from the repo root)
cp .env.example .env            # then edit the values if you like
docker compose up -d db

# 2. Create a virtual environment and install the API with its dev tools
cd services/api
python3.12 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# 3. Start the API with auto-reload
uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs.

## Test and lint

```bash
cd services/api
pytest                          # run the tests
ruff check . && ruff format .   # lint, then format
```

## v2 list

Ideas that are out of scope for the Dec 20 ship date go here.

- Rate limiting
- CSV import endpoint
