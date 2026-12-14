"""Routers: one module per group of endpoints (health, accounts, transactions, ...).

A FastAPI APIRouter is a mini-app holding a few related endpoints. main.py plugs
each router into the app with app.include_router(...), which keeps main.py short.
"""
