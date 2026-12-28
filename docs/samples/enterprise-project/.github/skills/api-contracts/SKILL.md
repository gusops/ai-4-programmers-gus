---
name: api-contracts
description: Use when evolving an endpoint, shared schema, event or its consumers.
---

# Api contracts

Use when evolving an endpoint, shared schema, event or its consumers.

## Steps

1. Locate the authoritative contract and consumer versions. Compare field types, nullability, error codes, scopes and idempotency semantics.
2. Identify additions versus breaking changes. Check older clients against new responses, including unfamiliar enum values.
3. Define producer and consumer tests using the same fixtures. Document the deployment window and rollback order.

## Return

A compatibility table and concrete success, validation, forbidden and conflict examples.
