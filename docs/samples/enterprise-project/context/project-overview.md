# Fictional migration system

**Evidence level** — design exercise only. No application implementation, build, customer policy or production incident is represented. The revision for a real inventory must come from the target repository.

| Boundary | Responsibility | Proposed source root |
| --- | --- | --- |
| React | Show migration status and request a retry | `react-ui/` |
| Spring API | Enforce ownership, authorization and one accepted transition | `spring-api/` |
| Spring Batch | Resume eligible items and reconcile external effects | `spring-batch/` |

The [baseline](../specs/baseline/migration-request/spec.md) describes the starting assumption. The [change](../specs/changes/REQ-001/spec.md) proposes new behavior. Neither document is proof that any feature is installed.

## Inventory format for a real project

| Capability | Repository and revision | Path and symbol | Evidence type | Owner and last check | Recheck when |
| --- | --- | --- | --- | --- | --- |
| Example only | Unverified | Unknown | Inferred | Unassigned | First inventory |

Capture route, HTTP contract, principal, state transition, durable side effects, worker identity, checkpoint and failure outcome. Record deployment differences and tests. Keep contradictions and decisions separate. Update impacted rows after acceptance.
