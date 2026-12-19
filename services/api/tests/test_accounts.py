def create_account(client, headers, **overrides):
    body = {"name": "Everyday Checking", "type": "checking"} | overrides
    return client.post("/accounts", json=body, headers=headers)


def test_create_account_defaults_currency_to_usd(client, auth_headers):
    response = create_account(client, auth_headers)

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Everyday Checking"
    assert body["type"] == "checking"
    assert body["currency"] == "USD"


def test_create_account_rejects_unknown_type(client, auth_headers):
    response = create_account(client, auth_headers, type="crypto-wallet")

    assert response.status_code == 422


def test_accounts_require_login(client):
    assert client.get("/accounts").status_code == 401


def test_list_accounts_returns_only_own_accounts(client, auth_headers, other_auth_headers):
    create_account(client, auth_headers, name="Mine")
    create_account(client, other_auth_headers, name="Theirs")

    response = client.get("/accounts", headers=auth_headers)

    assert [a["name"] for a in response.json()] == ["Mine"]


def test_update_account_changes_only_sent_fields(client, auth_headers):
    account_id = create_account(client, auth_headers).json()["id"]

    response = client.patch(f"/accounts/{account_id}", json={"name": "Bills"}, headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["name"] == "Bills"
    assert response.json()["type"] == "checking"


def test_delete_account_then_get_returns_404(client, auth_headers):
    account_id = create_account(client, auth_headers).json()["id"]

    assert client.delete(f"/accounts/{account_id}", headers=auth_headers).status_code == 204
    assert client.get(f"/accounts/{account_id}", headers=auth_headers).status_code == 404


def test_other_users_account_is_not_found(client, auth_headers, other_auth_headers):
    account_id = create_account(client, other_auth_headers).json()["id"]
    url = f"/accounts/{account_id}"

    assert client.get(url, headers=auth_headers).status_code == 404
    assert client.patch(url, json={"name": "x"}, headers=auth_headers).status_code == 404
    assert client.delete(url, headers=auth_headers).status_code == 404
