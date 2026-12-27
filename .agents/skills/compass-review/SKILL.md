---
name: compass-review
description: Use when reviewing Life Compass diffs, pull requests or proposed changes. Checks correctness, coverage and private data handling.
---

# Code review

## Review in order

1. **Correctness.** Compare the diff with its spec. Trace a fictional entry through the affected paths, including manual mode, failed classification, late responses and deletion.
2. **Tests.** Look for regressions, missing boundaries and tests that only assert mock calls. Run relevant checks where available.
3. **API validity.** Verify imports, SDK methods, response fields and transaction behavior against actual dependencies.
4. **Complexity.** Flag extra calls, dependencies or abstractions only when they impose a concrete cost.
5. **Conventions.** Check naming, errors and module boundaries against nearby code.
6. **Security.** Check ownership on reads, edits and retries. Confirm manual mode bypasses the provider. Inspect logs, traces and exceptions for journal text and secrets.

## Feedback

Lead with the highest-impact issue. Give location, failure scenario, consequence and smallest fix. Separate blocking findings from suggestions. Report unverified checks even when there are no findings.

## Examples

- Blocking: A stale response can restore a deleted activity. Check the attempt ID and state inside the write transaction.
- Nit: Rename the fixture to identify the midnight boundary it covers.

## Avoid

- Restating the diff, debating harmless preferences or claiming an unrun check passed.
- Using real journal entries to reproduce a defect.
