# 0002: Database access with sync SQLAlchemy 2.x, Alembic and exact money types

- **Status:** Accepted
- **Date:** 2026-12-14

## Context

The API stores users, accounts, transactions and net-worth snapshots in Postgres.
It needs an ORM, a way to evolve the schema safely across environments (local,
CI, AWS), and a storage type for money that never loses cents.

## Decision

- **SQLAlchemy 2.x, synchronous sessions.** FastAPI runs sync route handlers in a
  thread pool, which is plenty for this workload. Async SQLAlchemy adds driver,
  session-lifecycle and testing complexity without a measurable benefit here.
- **psycopg 3** as the Postgres driver.
- **Alembic** for migrations, with autogenerate as a starting point. Every generated
  script is reviewed before it is committed. `migrations/env.py` reads the URL from
  the app's settings, so the app and its migrations always target the same database.
- **A fixed constraint naming convention** on the shared `MetaData`, so later
  migrations can refer to constraints by predictable names.
- **Money as `Numeric(12, 2)`** (Python `Decimal`), never `float`. Binary floats
  cannot represent most decimal amounts exactly, and the errors add up in totals.
  Amounts are signed: negative for money leaving an account.

## Consequences

- Moving to async later means swapping the engine, sessions and driver, but the
  models and migrations stay the same.
- Each schema change ships as a migration in the same PR as the model change.
- Code that works with amounts uses `Decimal` end to end, including API schemas.
