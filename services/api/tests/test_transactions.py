import pytest


@pytest.fixture
def account_id(client, auth_headers):
    response = client.post(
        "/accounts", json={"name": "Checking", "type": "checking"}, headers=auth_headers
    )
    return response.json()["id"]


def create_transaction(client, headers, account_id, **overrides):
    body = {"amount": "-42.50", "description": "Groceries", "occurred_on": "2026-12-01"}
    return client.post(
        f"/accounts/{account_id}/transactions", json=body | overrides, headers=headers
    )


def test_create_transaction_keeps_exact_amount(client, auth_headers, account_id):
    response = create_transaction(client, auth_headers, account_id, category="food")

    assert response.status_code == 201
    body = response.json()
    assert body["amount"] == "-42.50"
    assert body["account_id"] == account_id
    assert body["category"] == "food"


def test_create_transaction_rejects_fractional_cents(client, auth_headers, account_id):
    response = create_transaction(client, auth_headers, account_id, amount="1.005")

    assert response.status_code == 422


def test_list_transactions_filters_by_date_newest_first(client, auth_headers, account_id):
    for day in ("2026-11-15", "2026-12-01", "2026-12-10"):
        create_transaction(client, auth_headers, account_id, occurred_on=day)

    response = client.get(
        f"/accounts/{account_id}/transactions",
        params={"start": "2026-12-01", "end": "2026-12-31"},
        headers=auth_headers,
    )

    assert [t["occurred_on"] for t in response.json()] == ["2026-12-10", "2026-12-01"]


def test_list_transactions_paginates(client, auth_headers, account_id):
    for day in ("2026-12-01", "2026-12-02", "2026-12-03"):
        create_transaction(client, auth_headers, account_id, occurred_on=day)
    url = f"/accounts/{account_id}/transactions"

    page = client.get(url, params={"limit": 2, "offset": 2}, headers=auth_headers).json()

    assert [t["occurred_on"] for t in page] == ["2026-12-01"]


def test_update_transaction_can_clear_category(client, auth_headers, account_id):
    transaction_id = create_transaction(client, auth_headers, account_id, category="food").json()[
        "id"
    ]
    url = f"/accounts/{account_id}/transactions/{transaction_id}"

    response = client.patch(url, json={"category": None, "amount": "-40.00"}, headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["category"] is None
    assert response.json()["amount"] == "-40.00"
    assert response.json()["description"] == "Groceries"


def test_delete_transaction(client, auth_headers, account_id):
    transaction_id = create_transaction(client, auth_headers, account_id).json()["id"]
    url = f"/accounts/{account_id}/transactions/{transaction_id}"

    assert client.delete(url, headers=auth_headers).status_code == 204
    assert client.get(url, headers=auth_headers).status_code == 404


def test_other_users_transactions_are_not_found(
    client, auth_headers, other_auth_headers, account_id
):
    transaction_id = create_transaction(client, auth_headers, account_id).json()["id"]

    list_url = f"/accounts/{account_id}/transactions"
    assert client.get(list_url, headers=other_auth_headers).status_code == 404
    body = {"amount": "1.00", "description": "x", "occurred_on": "2026-12-01"}
    assert client.post(list_url, json=body, headers=other_auth_headers).status_code == 404
    item_url = f"{list_url}/{transaction_id}"
    assert client.get(item_url, headers=other_auth_headers).status_code == 404
    assert client.delete(item_url, headers=other_auth_headers).status_code == 404


def test_transaction_must_belong_to_account_in_url(client, auth_headers, account_id):
    transaction_id = create_transaction(client, auth_headers, account_id).json()["id"]
    other_account_id = client.post(
        "/accounts", json={"name": "Savings", "type": "savings"}, headers=auth_headers
    ).json()["id"]

    response = client.get(
        f"/accounts/{other_account_id}/transactions/{transaction_id}", headers=auth_headers
    )

    assert response.status_code == 404
