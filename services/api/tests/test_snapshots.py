def add_transaction(client, headers, amount, occurred_on, account_type="checking"):
    account_id = client.post(
        "/accounts", json={"name": account_type.title(), "type": account_type}, headers=headers
    ).json()["id"]
    client.post(
        f"/accounts/{account_id}/transactions",
        json={"amount": amount, "description": "x", "occurred_on": occurred_on},
        headers=headers,
    )


def test_snapshot_sums_transactions_up_to_date_across_accounts(
    client, auth_headers, other_auth_headers
):
    add_transaction(client, auth_headers, "1000.00", "2026-12-01", "checking")
    add_transaction(client, auth_headers, "-250.25", "2026-12-05", "credit")
    add_transaction(client, auth_headers, "500.00", "2026-12-20", "savings")
    add_transaction(client, other_auth_headers, "99999.00", "2026-12-01")

    response = client.post("/snapshots", json={"as_of": "2026-12-10"}, headers=auth_headers)

    assert response.status_code == 201
    assert response.json()["total"] == "749.75"


def test_snapshot_with_no_transactions_is_zero(client, auth_headers):
    response = client.post("/snapshots", json={}, headers=auth_headers)

    assert response.status_code == 201
    assert response.json()["total"] == "0.00"


def test_duplicate_snapshot_date_conflicts(client, auth_headers):
    client.post("/snapshots", json={"as_of": "2026-12-10"}, headers=auth_headers)

    response = client.post("/snapshots", json={"as_of": "2026-12-10"}, headers=auth_headers)

    assert response.status_code == 409


def test_list_snapshots_oldest_first_and_only_own(client, auth_headers, other_auth_headers):
    for day in ("2026-12-15", "2026-12-01"):
        client.post("/snapshots", json={"as_of": day}, headers=auth_headers)
    client.post("/snapshots", json={"as_of": "2026-12-05"}, headers=other_auth_headers)

    response = client.get("/snapshots", headers=auth_headers)

    assert [s["as_of"] for s in response.json()] == ["2026-12-01", "2026-12-15"]


def test_delete_snapshot_only_own(client, auth_headers, other_auth_headers):
    snapshot_id = client.post(
        "/snapshots", json={"as_of": "2026-12-01"}, headers=auth_headers
    ).json()["id"]

    assert client.delete(f"/snapshots/{snapshot_id}", headers=other_auth_headers).status_code == 404
    assert client.delete(f"/snapshots/{snapshot_id}", headers=auth_headers).status_code == 204
