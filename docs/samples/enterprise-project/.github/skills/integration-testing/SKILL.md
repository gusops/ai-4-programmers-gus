---
name: integration-testing
description: Use to verify persistence, client contracts or job recovery beyond unit tests.
---

# Integration testing

Use to verify persistence, client contracts or job recovery beyond unit tests.

## Steps

1. Select an approved disposable environment. Confirm endpoints cannot reach production and fixtures contain no customer data.
2. Exercise real serialization, constraints and transaction behavior. For event delivery include duplicate and out-of-order messages. For concurrent requests synchronize starts with a barrier.
3. Verify durable results after commit and rollback. Clean only test-owned data. Record unavailable infrastructure as blocked.

## Return

Scenario, versions, isolated dependencies, assertion results and reproducible commands.
