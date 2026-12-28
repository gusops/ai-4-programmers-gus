---
name: authorization-review
description: Use for changes involving identity, permissions, tenancy or environment access.
---

# Authorization review

Use for changes involving identity, permissions, tenancy or environment access.

## Steps

1. Map actors and resources to allowed actions. Locate server-side checks before reads, writes and job submission. Treat UI visibility only as presentation.
2. Review the effect of missing identity, incorrect tenant, revoked permission and configuration overrides. Verify no sensitive identifiers leak through errors or logs.
3. Require synthetic negative test evidence including absence of writes or scheduled work. Refer ambiguous entitlements to the policy owner.

## Return

A permission matrix, affected operations and evidence gaps.
