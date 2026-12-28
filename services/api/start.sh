#!/bin/sh
# Container entry point: apply pending migrations, then serve the API.
set -e

alembic upgrade head

# exec makes uvicorn PID 1, so it receives the stop signal and shuts down cleanly.
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
