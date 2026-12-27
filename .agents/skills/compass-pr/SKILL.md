---
name: compass-pr
description: Use when drafting or updating a Life Compass pull request description. Organizes evidence, verification and risks.
---

# Pull request descriptions

## Structure

Use the following order and omit empty sections.

1. **What** lists one to three observable changes.
2. **Why** gives one sentence of motivation and links the issue when supplied.
3. **How to test** gives reproducible steps, expected results and which checks ran.
4. **Risks** flags review priorities or says None known if supported.
5. **Screenshots** includes sanitized images only for visible UI changes.

## Rules

Use the diff, linked issue and verified test output. Keep the description readable in under a minute. Distinguish proposal edits from deployed behavior.

## Examples

- Useful: Review the retry table and confirm a late response cannot recreate a deleted entry.
- Weak: Check everything works.

## Avoid

- Invented issues, unsupported results, marketing, apologies and decorative badges.
- Screenshots with personal data or credentials.
