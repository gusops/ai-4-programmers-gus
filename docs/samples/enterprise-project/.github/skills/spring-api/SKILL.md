---
name: spring-api
description: Use when implementing a Spring Boot controller, service operation or persistence change.
---

# Spring api

Use when implementing a Spring Boot controller, service operation or persistence change.

## Steps

1. Trace an adjacent use case. Reuse its request validation, principal resolution, transaction scope and error mapping conventions.
2. Enforce ownership server-side before writes. Put business transitions in the domain or established service layer. Enforce uniqueness atomically when requests can race.
3. Check rollback on failure and isolate external calls from database transactions. Verify status codes, payload shape and persisted state.

## Return

A minimal patch and tests covering valid input, forbidden access, conflicts and rollback.
