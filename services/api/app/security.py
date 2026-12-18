"""Password hashing and JWT access tokens."""


def hash_password(password: str) -> str:
    """Return a salted hash of `password`, safe to store in users.hashed_password."""
    raise NotImplementedError


def verify_password(password: str, hashed_password: str) -> bool:
    """Return True if `password` matches the stored hash."""
    raise NotImplementedError


def create_access_token(subject: str) -> str:
    """Return a signed JWT whose `sub` claim is `subject`, expiring per settings."""
    raise NotImplementedError


def decode_access_token(token: str) -> str | None:
    """Return the `sub` claim of a valid token, or None if it is invalid or expired."""
    raise NotImplementedError
