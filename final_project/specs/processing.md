# Spec: Handle classification retries

## Goal

Prevent duplicate writes and stale results.

## Input / Output

Input:

- Worker claim: {entry_id: UUID, attempt_id: UUID, lease_until: UTC timestamp}
- Provider result: [classification output](classification.md), refusal or provider error
- GET /entries/{id} and POST /entries/{id}/retry: verified session and entry UUID

Output:

- status: "pending" | "processing" | "complete" | "review" | "failed"
- GET: 200 [entry](journal.md) with status, activities and optional reason_code: string.
- POST retry: 202 with pending status and the same entry ID.

## Rules

- Claim pending work atomically with a 30-second lease. Use a 10-second timeout. Retry transient errors or expired leases once with a new attempt ID after the provider delay or two seconds by default. Exhaustion or quota failure enters failed.
- Commit activities and completion together only if still processing the same attempt. Invalid output or refusal enters review. User retry resets the budget. Return 409 for other states. Stop polling on completion, review, failure or deletion.
- Reject missing or malformed claim IDs before dispatch. Return 401 without a session and 404 for unowned or missing pages. Only an owned failed AI entry can be retried.
- Move a claimed page to processing. Treat missing parsed output as invalid. A valid empty journal completes without inserts.
- At or after lease expiry discard the old result. Manual resolution and deletion invalidate all outstanding attempts. Roll back all inserts on failure.

## Test Cases

| # | Input | Expected output |
|---|---|---|
| 1 | Two valid actions | Complete with two rows |
| 2 | Empty valid journal | Complete, zero added |
| 3 | Missing parsed response | Review, no writes to activities |
| 4 | Two timeouts | Failed, offer retry or manual input |
| 5 | Late result after deletion | No record recreated |
| 6 | Crash on second insert | Both inserts roll back |
| 7 | First timeout followed by success | Complete once under the new attempt ID |
| 8 | Old result at exactly 30 seconds | Discard, lease expired |
| 9 | Retry on complete entry | 409, no new work |
| 10 | Missing attempt ID | No call or write |

## Constraints

- Language: Python 3.14.
- Dependencies: PostgreSQL and an injected provider with SDK retries disabled.
- Performance: One automatic retry maximum per submission or user retry. Never hold a transaction during network I/O.
- Style: Use a controllable clock and safe reason codes. Keep failed classification distinct from zero actions.
