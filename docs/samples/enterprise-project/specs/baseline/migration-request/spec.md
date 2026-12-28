# Migration request status

**Status** — fictional baseline for the retry exercise. Verify against source before adopting.

## Goal

Let a permitted user inspect migration progress for a request in their tenant.

## Input / Output

`GET /migration-requests/{id}` takes an opaque request ID and authenticated principal. A successful response contains `id`, `state`, `completed` and `total`. Errors reveal no cross-tenant information.

## Rules

- Return 401 for missing identity and 403 for an authenticated user without read permission.
- Return 404 for unknown or out-of-tenant IDs. A read never schedules processing.
- States are QUEUED, RUNNING, FAILED and COMPLETED. Completed item count lies between zero and total.

## Test cases

| ID | Input | Expected |
| --- | --- | --- |
| B1 | Own running request | 200 with progress |
| B2 | Own failed request | 200 with partial count |
| B3 | Completed empty job | 200 with 0 of 0 |
| B4 | Missing identity | 401 |
| B5 | Another tenant's ID | 404 without state |

## Constraints

No new state labels for existing clients. No secrets or data payloads in status responses. The [environment matrix](../../../environments/environment-matrix.md) applies.
