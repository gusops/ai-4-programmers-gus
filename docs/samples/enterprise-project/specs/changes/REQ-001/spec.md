# REQ-001 · Retry a failed migration

**Draft · planning only**. Starting point: [status baseline](../../baseline/migration-request/spec.md). The owner must confirm the design before edits.

## Goal

Allow an authorized operator to resume a failed migration without repeating successful external effects.

## Input / Output

`POST /migration-requests/{id}/retry` takes an authenticated operator, a required `Idempotency-Key` header and no body. A 202 response includes `requestId` and `attemptId`. A repeated accepted key for the same tenant, operator and request returns the original attempt. Errors contain a code and no customer data.

## Rules

- R1. Authenticate, check retry permission and tenant visibility before reading a prior attempt. Do not reveal a foreign record.
- R2. Require a nonempty key. Resolve a known key before evaluating current state. For a new key accept only FAILED and move to QUEUED once.
- R3. Create one durable work item with the transition. Competing new keys cannot both succeed. Preserve the previous state if recording work fails.
- R4. Reconcile completed item IDs before replay. Ambiguous outcomes pause for reconciliation. The UI disables repeat submissions while pending and refreshes on conflict.

## Test cases

| ID | Input | Expected result |
| --- | --- | --- |
| T1 | Authorized, FAILED, fresh key | 202, one attempt and one durable work item |
| T2 | Replay T1 with the same identity and key | 202, original attempt, no extra work |
| T3 | Two different keys race on FAILED | One 202, one 409, one attempt |
| T4 | Missing key | 400, no state change |
| T5 | Missing permission or revoked after T1 | 403, no attempt data |
| T6 | Foreign tenant ID | 404, no queued work |
| T7 | COMPLETED, fresh key | 409, no state change |
| T8 | Three of five items already committed | Two remaining effects, five total distinct successes |
| T9 | Failure while recording work | No success response, no partial transition |
| T10 | Worker loses checkpoint after external acknowledgement | Reconcile by durable item identity before replay |
| T11 | Double click then server conflict | One in-flight request, refreshed state, accessible message |

## Constraints

Keep the previous GET schema and state vocabulary. Do not add a dependency without internal availability and approval. No live jobs in verification.

## Environment behavior

Use simulated effects in dev and sandbox effects in test. Validate the protected production configuration offline. The same authorization and replay rules apply everywhere.

## Enterprise compliance

Use only synthetic fixtures. No cross-tenant response data or sensitive logs. Follow the [profile](../../../governance/enterprise-profile.yml).

## Dependencies and restrictions

No new library proposed. Confirm the durable queue mechanism and worker deduplication contract in [the impact assessment](impact-analysis.md).
