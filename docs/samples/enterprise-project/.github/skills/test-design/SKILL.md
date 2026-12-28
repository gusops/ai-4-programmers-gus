---
name: test-design
description: Use when converting a feature, defect or existing behavior into independent tests.
---

# Test design

Use when converting a feature, defect or existing behavior into independent tests.

## Steps

1. Build a case-to-observation map from the approved spec. For an existing bug capture the failure on an unchanged revision if possible.
2. Test boundaries, missing data and conflicting rules. Select the lowest layer that observes the outcome and add integration tests for real boundaries.
3. Use synthetic fixtures and controlled clocks. Identify pre-existing failures, unstable tests and missing prerequisites.

## Return

Case IDs mapped to tests, expected results, actual results and pass, fail, blocked or unrun status.
