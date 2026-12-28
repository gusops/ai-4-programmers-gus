---
name: environment-management
description: Use when comparing environment-specific settings or changing an application profile.
---

# Environment management

Use when comparing environment-specific settings or changing an application profile.

## Steps

1. Compare sanitized shared defaults with profile-specific values and deployment overrides for API, worker and public UI configuration.
2. Separate intended variation from drift. Check endpoints, identity, data class, scheduling and notifications. Reject unknown modes and live settings outside approved production.
3. Verify effective configuration in isolated tests, including missing profiles and invalid combinations. Never print secret values or contact live targets.

## Return

An environment matrix with source, intentional differences, invalid combinations and startup assertions.
