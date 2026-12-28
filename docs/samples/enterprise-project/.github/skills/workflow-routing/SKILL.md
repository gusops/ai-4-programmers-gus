---
name: workflow-routing
description: Use when deciding which roles, approvals and checks a change requires.
---

# Workflow routing

Use when deciding which roles, approvals and checks a change requires.

## Steps

1. Identify work mode, affected components, baseline revision, permitted writes and business impact. For multiple repositories use one shared change ID and spec reference. Verify aliases and assign separate tasks, revisions and allowed paths per root.
2. Select only necessary workers. Sequence contract decisions before implementation. Keep independent reviews separate from edits.
3. Escalate cross-service changes, production restrictions and uncertain business rules. Missing access requires evidence from the owner.

## Return

A brief per worker with scope, input paths, test IDs, stop conditions and expected response.
