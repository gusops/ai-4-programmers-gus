---
name: impact-analysis
description: Use when scoping the consequences of a defect, feature, profile or contract change.
---

# Impact analysis

Use when scoping the consequences of a defect, feature, profile or contract change.

## Steps

1. Locate the trigger and current baseline. Follow direct callers, persisted fields, emitted messages and configuration overrides.
2. Classify each component as changed, compatibility check only, or unaffected with evidence. Include other repositories and older deployed consumers.
3. Identify tests and decision owners. Stop expansion when a boundary is unchanged and covered by a stable contract.

## Return

An impact table with component, source path, release dependency, failure risk and verification.
