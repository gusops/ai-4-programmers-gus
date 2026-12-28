# Dependency decisions

The sample runs offline. Use the supplied evidence. In a real repository, verify the authority, freshness and scope of each record before accepting it. Never resolve a missing internal artifact by downloading externally, changing mirrors, copying artifacts, weakening TLS, forcing overrides, replacing the library ad hoc or suppressing a finding.

| Evidence | Record | Next permitted action |
| --- | --- | --- |
| Report received | IDENTIFIED | Match coordinates and resolved version. |
| Matching affected version | CONFIRMED | Identify vendor fixes and affected modules. |
| Evidence rules out a match | NOT_AFFECTED | Preserve proof for security review. |
| Vendor has no fix | AWAITING_VENDOR_FIX | Track the advisory with the security owner. |
| Repository unavailable, access denied or evidence stale | AVAILABILITY_UNVERIFIED | Request current internal evidence. |
| Approved repository confirms published fix absent | BLOCKED_REPOSITORY | Wait for synchronization. Recheck only through approved sources. |
| Artifact present without required approval | BLOCKED_APPROVAL | Ask the authorized owner for a decision. |
| Incompatible or compatibility unknown | BLOCKED_COMPATIBILITY | Document the compatibility gap for review. |
| Available, approved, compatible and in scope | READY_FOR_REMEDIATION | Propose the smallest permitted upgrade to the developer. |
| Patch applied, evidence incomplete | PENDING_VALIDATION | Verify the resolved graph, regression checks and rescan. |
| Evidence confirms resolution | REMEDIATED | Link the approved scanner result to the tested revision. |
| Signed, scoped, unexpired human risk decision | RISK_ACCEPTED | Track expiry and reopen on change. Keep remediation separate. |

For any blocker leave code, manifests, lockfiles and security gates intact. Record owner, risk, deadline under the applicable policy and recheck trigger. Escalate urgent exposure through the existing incident process. Never manufacture a due date or risk acceptance. A newly synchronized artifact must pass approval and compatibility checks again.
