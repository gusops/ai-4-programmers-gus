---
name: code-review
description: Use to independently review a supplied diff against requirements and related callers.
---

# Code review

Use to independently review a supplied diff against requirements and related callers.

## Steps

1. Trace each changed behavior to a case. Inspect adjacent callers and contract compatibility. Check rollback, partial failure and concurrent access.
2. Check tests for actual behavior and forbidden side effects. Identify accidental scope expansion and differences between environments.
3. Report concrete reproducible issues first. Separate release blockers from suggestions and unknowns. Avoid speculative rewrites.

## Return

Findings with impact, location, triggering input, expected outcome and missing checks.
