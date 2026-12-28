---
name: dependency-availability
description: Use before selecting a new or patched dependency from restricted artifact registries.
---

# Dependency availability

Use before selecting a new or patched dependency from restricted artifact registries.

## Steps

1. Identify the approved source for the ecosystem and package scope. Use only an authorized lookup or dated repository inventory for the exact artifact and version.
2. A failed lookup, stale snapshot or missing access means AVAILABILITY_UNVERIFIED. A confirmed absence of a published fix means BLOCKED_REPOSITORY. Stop changes in both cases.
3. Record the synchronization owner and recheck trigger. No public fallback, manual copies, alternate mirrors, forced overrides or suppression. Availability alone grants no approval.

## Return

Artifact identity, source, evidence date, status and owner. Never record credentials.
