# 0004: REST resource design for accounts, transactions and snapshots

- **Status:** Accepted
- **Date:** 2026-12-19

## Context

Every finance resource belongs to exactly one user, and transactions belong to one
account. The API has to make cross-user access impossible, keep money exact, and stay
simple enough to extend in later projects (ERP sync, AI search).

## Decision

- **Ownership comes from the token, never the request body.** No schema accepts
  `user_id`. Every query filters by the current user, through one helper per resource
  (`get_owned_account`, `get_owned_transaction`) so the check can't be skipped.
- **404, not 403, for another user's resources,** so ids can't be probed for existence.
- **Transactions are nested under their account**
  (`/accounts/{id}/transactions/{tid}`). The account in the URL is checked for ownership
  first, and a transaction is only found through the account it belongs to.
- **PATCH is a partial update.** Only fields present in the body change. Explicit
  `null` clears nullable fields (`category`) and is ignored for required ones.
- **Offset pagination** (`limit`, `offset`) on the transaction list, newest first, with
  a 200-row cap. Accounts and snapshots are small per user and unpaginated for now.
- **Snapshots are computed, not entered.** `POST /snapshots` sums the user's
  transactions up to `as_of` across all accounts and stores the result, one per date
  (enforced by the existing unique constraint).
- **Decimals as JSON strings** (Pydantic's default), so clients never round amounts
  through floats.

## Consequences

- Net worth assumes account balances start at zero and are built from transactions.
  Opening balances (a first transaction) or currency conversion would be needed for
  mixed-currency users; both are on the v2 list.
- Offset pagination gets slower on very deep pages; cursor pagination can replace it
  without changing the default page.
