---
name: react-unit-testing
description: Use for component and hook behavior tests covering UI states and user actions.
---

# React unit testing

Use for component and hook behavior tests covering UI states and user actions.

## Steps

1. Render with the existing providers and a deterministic API adapter. Use accessible names and roles to locate controls.
2. Exercise keyboard activation, double submission, delayed success, denial and retry after failure. Resolve promises explicitly without arbitrary sleeps.
3. Assert visible feedback and request count. Verify stale responses do not replace current data. Avoid assertions on private hook state.

## Return

A test-to-state mapping with any unsupported states called out.
