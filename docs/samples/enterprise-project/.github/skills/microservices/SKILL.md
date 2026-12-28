---
name: microservices
description: Use when a change spans independently deployable components or proposes a new service.
---

# Microservices

Use when a change spans independently deployable components or proposes a new service.

## Steps

1. Identify data ownership, API or event version, authentication boundary and the direction of each call.
2. Walk timeout, duplicate delivery, late response and partial commit cases. Retry only operations with safe replay and bounded attempts.
3. Compare old and new consumers. Define rollout order, observability and rollback. Evaluate whether an existing module is sufficient.

## Return

An interaction sequence with consistency decisions, recovery, compatible release order and rejected alternatives.
