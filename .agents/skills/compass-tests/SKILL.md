---
name: compass-tests
description: Use when writing or reviewing Life Compass unit tests, integration tests or fixtures. Defines coverage, naming and isolation.
---

# Test scaffolding

## Minimum coverage

For each new behavior, map cases to the owning spec and cover at least:

1. Two normal paths with distinct expected results.
2. A boundary such as exactly 5,000 code points.
3. A missing or null field.
4. An unusual case such as manual correction during a late retry.

For mutations include authorization, replay where applicable and failed writes. For classification distinguish valid empty output from failure.

## Naming and structure

- Use `test_<what_happens>_when_<condition>` for Python tests.
- Separate Arrange, Act and Assert with blank lines. Prefer one observable outcome per test.
- Use short synthetic fixtures, a frozen clock and injected providers. Keep filesystem, database, network and sleep calls out of unit tests.
- Exercise locking and rollback separately in isolated database integration tests. Report passed, failed and unrun checks separately.

## Examples

- Good: `test_preserves_manual_action_when_worker_returns_late`
- Weak: `test_worker_1`

## Avoid

- Import-only tests, tautologies, large shared fixtures and assertions about mock internals alone.
- Reporting a mocked provider response as a measured evaluation.
