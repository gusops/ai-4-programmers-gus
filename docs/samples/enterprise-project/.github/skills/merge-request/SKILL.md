---
name: merge-request
description: Use when drafting a GitLab merge request summary for human review.
---

# Merge request

Use when drafting a GitLab merge request summary for human review.

## Steps

1. Read the actual diff, change ID and check evidence. State what changed and why in terms of observable behavior.
2. List affected components, environment differences, rollout order, rollback limits and missing checks. Include exact reproduction instructions.
3. Link any unresolved security findings and separate requested from granted approvals. Do not publish or merge.

## Return

A concise draft MR description with risks and test results.
