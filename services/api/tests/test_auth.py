from fastapi.testclient import TestClient

from app.security import create_access_token

EMAIL = "luke@example.com"
PASSWORD = "hunter22"


def register(client: TestClient, email: str = EMAIL, password: str = PASSWORD):
    return client.post("/auth/register", json={"email": email, "password": password})


def login(client: TestClient, email: str = EMAIL, password: str = PASSWORD):
    return client.post("/auth/login", data={"username": email, "password": password})


def test_register_creates_user_without_exposing_password(client):
    response = register(client, email="Luke@Example.com")

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == EMAIL
    assert "password" not in body
    assert "hashed_password" not in body


def test_register_rejects_duplicate_email(client):
    register(client)

    response = register(client, email=EMAIL.upper())

    assert response.status_code == 409


def test_register_rejects_short_password(client):
    response = register(client, password="short")

    assert response.status_code == 422


def test_login_returns_token_that_unlocks_me(client):
    register(client)

    token = login(client).json()["access_token"]
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    assert response.json()["email"] == EMAIL


def test_login_rejects_wrong_password(client):
    register(client)

    response = login(client, password="wrong-password")

    assert response.status_code == 401


def test_me_rejects_missing_and_invalid_tokens(client):
    assert client.get("/auth/me").status_code == 401
    bad = {"Authorization": "Bearer not-a-real-token"}
    assert client.get("/auth/me", headers=bad).status_code == 401


def test_me_rejects_token_for_unknown_user(client):
    token = create_access_token("999999")

    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 401
