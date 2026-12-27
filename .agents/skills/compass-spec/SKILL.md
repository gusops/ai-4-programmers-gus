---
name: compass-spec
description: Use when defining or changing Life Compass behavior, API contracts or acceptance criteria. Produces a testable feature spec.
---

# Feature specifications

## Workflow

1. Read the [memo](../../../README.md) and find the owning file in [specs](../../../final_project/specs/). Keep one independently testable goal per file.
2. Start with `# Spec: <one-line title>`. Use the five headings below in order.
3. Check linked contracts, UI behavior, privacy and evaluation examples for conflicts. Report assumptions and update affected references together.

## Required sections

- **Goal** gives one sentence describing the outcome.
- **Input / Output** separates `Input:` and `Output:` blocks. Name types, required fields, allowed values, errors and return shapes.
- **Rules** resolve blank, null, missing, boundary and conflicting inputs. Specify who owns the data and which result wins in a race.
- **Test Cases** uses a numbered Input and Expected output table with two normal cases, a missing value, a boundary and an unusual realistic case.
- **Constraints** lists Language, Dependencies, Performance and Style. Mark inapplicable constraints explicitly.

## Examples

- Weak wording: Handle duplicate requests gracefully.
- Testable wording: Replaying the same request ID and body returns 200 with the existing entry ID and creates no new job.

## Avoid

- Inventing product decisions silently or leaving placeholders.
- Treating a documented test case as executed evidence.
