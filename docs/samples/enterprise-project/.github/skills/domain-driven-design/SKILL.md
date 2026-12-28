---
name: domain-driven-design
description: Use when changing a business invariant, aggregate, domain event or ownership boundary.
---

# Domain driven design

Use when changing a business invariant, aggregate, domain event or ownership boundary.

## Steps

1. Map terms to the business owner and existing packages. Identify the command, entity identity and invariant that must hold at commit.
2. Decide which aggregate can enforce the invariant. Describe concurrent updates and the exception or result seen by callers. Keep transport and storage objects at their existing boundaries.
3. Choose the smallest change. Introduce a new context only with a concrete ownership or consistency justification.

## Return

A command-to-invariant map with aggregate, transaction boundary, emitted facts and domain tests.
