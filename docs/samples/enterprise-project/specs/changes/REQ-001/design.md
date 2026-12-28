# Proposed retry design

The request aggregate owns the transition. Enforce uniqueness in durable storage across competing callers. Persist the attempt and a durable dispatch record in the same transaction if the existing store permits it. A dispatcher may deliver more than once. The worker uses the original request and item ID to identify completed effects across attempts.

```mermaid
sequenceDiagram
    participant UI as React
    participant API as Spring API
    participant DB as Request store
    participant W as Batch worker
    UI->>API: Retry with key
    API->>API: Check identity, permission and scope
    API->>DB: Resolve replay or commit eligible attempt
    alt Already accepted
        DB-->>API: Original attempt
        API-->>UI: Return original result
    else Newly accepted
        DB-->>API: Committed attempt and work
        API-->>UI: Accepted
        W->>DB: Claim committed work
        W->>W: Reconcile effects before processing
    else Ineligible
        API-->>UI: Conflict
    end
```

A direct asynchronous call after commit risks lost dispatch. Confirm existing transaction support before choosing an outbox or equivalent mechanism. Without an external idempotency key or reliable lookup, pause ambiguous items for review.

Roll out compatible storage and worker support first, then API, then UI. Pause new retries and reconcile queued attempts before rolling back a worker. Retain records needed for replay protection.
