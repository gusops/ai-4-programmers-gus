---
name: java-unit-testing
description: Use for isolated Java domain and service tests using the repository's test stack.
---

# Java unit testing

Use for isolated Java domain and service tests using the repository's test stack.

## Steps

1. Read the nearest test for framework version, fixture style and naming. Instantiate the subject directly if Spring wiring is irrelevant.
2. Use fixed time and known identities. Mock external boundaries only. Assert returned state or a specific domain failure and absence of forbidden writes.
3. Include valid, boundary and invalid transitions. Move tests that depend on transaction semantics to integration coverage.

## Return

Focused test methods and the exact local command or unrun reason.
