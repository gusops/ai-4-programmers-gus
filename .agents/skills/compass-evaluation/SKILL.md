---
name: compass-evaluation
description: Use when designing, running or reviewing Life Compass model and prompt evaluations. Governs scoring and release decisions.
---

# AI evaluation

## Procedure

1. Read the [evaluation spec](../../../final_project/specs/evaluation.md) and [proposal](../../../README.md). Record candidate and dataset versions.
2. Verify fictional data, disjoint development and held-out IDs, coverage and preapproved category alternatives. Resolve reviewer disagreements before scoring.
3. For a release run, retain each first attempt including failures. Match events one-to-one by meaning, then check category codes. Treat duplicate predictions as extra events.
4. Compute precision, recall, accuracy by aspect and overall, valid empty results and first-response validity. Compare unrounded metrics with the spec for each run.
5. Report each run, denominators, failed criteria, acceptance-test status and remaining uncertainty. Mark incomplete evidence as unevaluated.

## Examples

- Correct: One expected walk predicted twice scores 50% precision and 100% recall.
- Incorrect: Awarding two matches because both descriptions mention walking.

## Avoid

- Tuning on held-out entries, replacing failures with retries or averaging away a failed run.
- Sending real journal text to LangSmith or claiming synthetic fixtures establish pilot outcomes.
