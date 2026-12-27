---
name: compass-commits
description: Use when drafting commit messages or preparing authorized Life Compass commits. Governs scope and formatting.
---

# Commit messages

## Format

`<type>(<scope>): <subject>`

Use feat, fix, refactor, style, docs, chore, test or perf. Choose a scope matching the affected directory or module.

## Rules

1. Inspect the staged diff or the requested change set. Keep each logical change together and identify unrelated edits.
2. Use an imperative verb. Keep the complete subject at 60 characters or fewer with no trailing period.
3. If the reason is unclear, add a blank line and explain why in a body wrapped at 72 characters.
4. Return a draft when asked for wording. Stage or commit only within the authorized task.

## Examples

- Good: `docs(specs): define journal retry behavior`
- Good: `test(dashboard): cover Monday boundaries`
- Weak: `Updated some stuff.`

## Avoid

- Mixing unrelated weekly exercises with project changes.
- Including secrets or claiming an implementation in a documentation commit.
