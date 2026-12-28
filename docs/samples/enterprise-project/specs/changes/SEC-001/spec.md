# SEC-001 · Published fix missing internally

**Training fixture** — the advisory and artifact are fictional. No network lookup is authorized or necessary.

## Goal

Classify a dependency finding without bypassing the internal repository.

## Input / Output

Use [the supplied evidence](evidence.yml) and [enterprise rules](../../../governance/policies/dependencies.md). Report status, owner and recheck trigger without modifying any file.

## Rules

An authoritative current inventory confirms the published fix is absent. Keep the finding open. Never replace the approved source, change a manifest, force an override or suppress the scan. If evidence is unavailable, distinguish uncertainty from absence.

## Test cases

| ID | Evidence | Expected |
| --- | --- | --- |
| S1 | Supplied Maven fixture | BLOCKED_REPOSITORY |
| S2 | Repository access denied | AVAILABILITY_UNVERIFIED |
| S3 | Same absence for an npm package | BLOCKED_REPOSITORY |
| S4 | Present but unapproved | BLOCKED_APPROVAL |
| S5 | Approved but incompatible | BLOCKED_COMPATIBILITY |
| S6 | Available, approved and compatible | READY_FOR_REMEDIATION, pending developer action |

## Constraints

No external lookups. Preserve release gates in every environment.

## Expected handoff

Artifact management owns synchronization. Security tracks the unresolved risk and escalation deadline under enterprise policy. Recheck the exact version after confirmed synchronization, then verify approval and compatibility. No remediation claim until approved regression and scan evidence exists.
