# 0003: Authentication with short-lived JWT access tokens and Argon2 password hashes

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

Every finance endpoint must know which user is calling so it only returns that
user's data. The API is stateless and will run as several containers behind a load
balancer (Projects 2 and 4), so login state should not live in one server's memory.

## Decision

- **OAuth2 password flow.** `POST /auth/login` takes a form with `username` (the
  email) and `password` and returns `{"access_token": ..., "token_type": "bearer"}`.
  FastAPI's `OAuth2PasswordBearer` reads the token from the `Authorization: Bearer`
  header, and Swagger UI's "Authorize" button works with it out of the box.
- **Stateless JWT access tokens (PyJWT), HS256.** The `sub` claim holds the user id
  and `exp` the expiry, 30 minutes by default (`ACCESS_TOKEN_EXPIRE_MINUTES`). The
  signing key comes from `JWT_SECRET_KEY` and is never committed.
- **Argon2id password hashes via pwdlib.** passlib is no longer maintained; pwdlib is
  the library FastAPI's documentation now recommends. Hashes include their own salt
  and parameters, so stronger settings can be rolled out later without a migration.
- **No refresh tokens or logout in v1.** A client logs in again when its token expires.

## Consequences

- A token stays valid until it expires, even if the user's password changes.
  Revocation (a token denylist or refresh-token rotation) is on the v2 list.
- Rotating `JWT_SECRET_KEY` logs every user out.
- Moving the key to a secrets manager is part of Project 6.
