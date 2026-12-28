---
name: gitlab-ci
description: Use for GitLab pipeline changes, failing jobs or component-specific checks.
---

# Gitlab ci

Use for GitLab pipeline changes, failing jobs or component-specific checks.

## Steps

1. Trace includes, rules, needs, runners and artifact flow. Identify whether the failure predates the change. Work with sanitized logs only.
2. Verify approved images, artifact sources and CI variable scope. Ensure shared contract edits trigger consumer checks. Never weaken required security jobs.
3. Validate in the authorized GitLab environment before rollout. Keep deployment protected and document how to revert the CI diff.

## Return

Job matrix, proposed patch, lint status, required approvals and rollback steps.
