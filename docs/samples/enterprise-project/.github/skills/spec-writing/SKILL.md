---
name: spec-writing
description: Use to draft or refine one testable specification from a request and verified facts.
---

# Spec writing

Use to draft or refine one testable specification from a request and verified facts.

## Steps

1. Write one goal. Define exact input and output shapes, null semantics, errors and authorization. Separate desired behavior from implementation choices.
2. Assign rule IDs. Cover two valid inputs, one boundary, a missing input and a domain-specific failure. For each test state expected outcomes and forbidden side effects.
3. Add constraints, deployment differences, enterprise approvals and dependency restrictions. Forward ambiguities to an analyst before implementation.

## Return

A draft with traceable cases, open questions and explicit approval status.
