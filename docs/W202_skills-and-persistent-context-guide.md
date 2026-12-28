# The Skills & Persistent Context Guide

*How to teach an AI coding tool your team's way of working — once — so*

*every prompt picks it up automatically.*

## 1. Why this guide exists

If you've used an AI coding tool for more than a week, you've felt this loop:

- You explain your stack, your conventions, your "we don't use that here" list.
- You get reasonable code back.
- You start a new chat tomorrow.
- You explain it all again.

That's not the tool failing. That's you not using the persistent layer.

Every modern AI coding tool — Claude Code, Cursor, GitHub Copilot, Aider, Windsurf, Zed, and others — has a way to write down project-level instructions that get loaded automatically with every prompt. The names differ. The mechanism is the same. **You teach the tool once. It applies it everywhere, in that project, forever.**

This guide is about that layer. Specifically two things:

- **Project-level instructions** — what every prompt in this codebase should know.
- **Reusable patterns** (often called **skills**) — specific procedures or design languages the tool should follow when triggered.

Together they're the persistent layer. Once you've got them set up, your prompts get dramatically shorter, your output gets dramatically more on-brand, and "explain the project to the AI" stops being a daily tax.

### Who this is for

- Working programmers using AI as part of their daily flow.
- Anyone tired of pasting the same "by the way, we use X and never Y" preamble.
- People who've shipped AI-generated code that didn't match the rest of their codebase.

### What you'll get out of it

- A clear mental model for the persistent layer, regardless of tool.
- The anatomy of a `SKILL.md` (and the equivalents in other tools).
- Five ready-to-copy example skills for things programmers do every week.
- How auto-triggering works, and why it sometimes doesn't.
- When to write a skill, when to write a spec, when to just prompt.

## 2. The two layers

Every persistent-context system, no matter the tool, comes down to two layers.

### Layer 1: Project-level instructions

A single file at the root of your repo that describes the project. Loaded automatically every time the tool runs in this directory.

Common names:

- `CLAUDE.md` (Claude Code)
- `.cursorrules` or `.cursor/rules/*.mdc` (Cursor)
- `.github/copilot-instructions.md` (GitHub Copilot)
- `.aider.conf.yml` + `CONVENTIONS.md` (Aider)
- `AGENTS.md` (the emerging cross-tool standard several tools now read)

What goes in it:

- Stack and language versions.
- Top-level architecture in a few sentences.
- Conventions: naming, file structure, error handling.
- The "we don't do that here" list.
- Where the skills live (if your tool needs to be told).

### Layer 2: Reusable patterns (skills)

Smaller, targeted files that govern a specific concern: how commits look, how components are styled, how PRs get described, how tests are scaffolded. Each one focused. You can have many. They're triggered when the tool decides the current task matches the skill's description.

Common names:

- `SKILL.md` files inside `.claude/skills/<name>/` (Claude Code)
- Named rule files in `.cursor/rules/*.mdc` (Cursor)
- Custom prompt files in `.github/prompts/` (Copilot)
- Specific files added with `/add` (Aider)

The format varies. The idea is identical: a self-contained pattern the tool can apply when relevant.

### Together: the persistent layer

````text
your-repo/
├── <project-instructions>      ← the always-on file
├── .ai/skills/                  ← directory of focused patterns
│   ├── commits/                 ← one skill
│   ├── components/              ← another
│   ├── tests/                   ← another
│   └── pr-descriptions/         ← another
└── src/
````

Project-level says *"this is how this codebase is."* Skills say *"and when you're doing X specifically, here's how we do X."*

Written once. Lives in the repo. Travels with the code. Picks up automatically.

## 3. Why this matters more than prompting tricks

There's a whole genre of AI-coding content that's about clever prompts. "Add this magic phrase." "Phrase your request as a senior engineer." It's mostly noise.

The single biggest leverage point in AI-assisted coding is not the prompt. It's the persistent context. Here's why:

**Prompts are per-message. Persistent context is per-project.**

If you want every prompt in this repo to produce on-brand output, you can either:

(a) Remember to paste the conventions into every prompt forever, or (b) Write them down once, in a file, and let the tool load them automatically.

Option (b) wins on every dimension: less effort, more consistency, survives across team members, survives across tools changing, lives in version control, gets reviewed in PRs.

**A good persistent layer plus a decent prompt beats a great prompt plus no persistent layer, every time.**

That's the whole game.

## 4. The anatomy of a skill

Different tools format skills slightly differently. The anatomy below uses the `SKILL.md` shape because it's the cleanest, but the same parts show up everywhere.

### A complete `SKILL.md`

````markdown
---
name: commit-messages
description: Use when writing git commit messages or staging commits.
            Governs commit message format and conventions.
---

# Commit messages

Format:
  <type>(<scope>): <subject>

Types:
  feat, fix, refactor, style, docs, chore, test

Rules:
- Imperative mood ("add", not "added").
- Subject ≤ 60 chars, no trailing period.
- Body is optional; wraps at 72 chars; explains *why*, not *what*.
- One commit per logical change. Don't squash unrelated work.

Bad:
- "fix"
- "update"
- "WIP"
- "reformat: cleaned up the project"

Good:
- "feat(auth): add password reset endpoint"
- "fix(invoices): correct rounding on EUR totals"
- "refactor(payments): split tax computation into helper"
````

That's a skill. Two parts: the frontmatter and the body.

### The frontmatter

The frontmatter — the block between `---` markers at the top — is metadata. Two fields matter:

- `name` — a short, human-readable identifier. Hyphens, lowercase. This is what the tool uses to refer to the skill internally.
- `description` — **the most important line in the file.**

The description is what triggers the skill.

When the tool decides whether to apply this skill, it reads the description and asks: *"Does the current task match this?"* If the description is vague or generic, the skill won't trigger when it should. If it's overly specific, the skill won't trigger when it could have helped.

A bad description: *"This skill is about commits."* A better one: *"Use when writing git commit messages or staging commits. Governs commit message format and conventions."*

Notice the better one names *the situation* (writing or staging commits) and *what it does* (governs format and conventions). That's what auto-triggering matches against.

### The body

The body is everything below the frontmatter. This is what the tool actually reads when the skill fires. It can include:

- Rules and conventions.
- Examples — both good and bad.
- Templates the tool should use verbatim.
- A short procedure ("first do X, then Y, then Z").
- References to other files in the repo, if needed.

Keep it focused. A skill with seven concerns is really seven skills. Split them.

### How long should a skill be?

Most useful skills are 15-50 lines. Some are 200. Almost none should be 1000.

If your skill is getting long, ask: *am I trying to teach the tool a procedure, or am I trying to write a textbook?* The tool benefits from procedures and rules. It doesn't benefit from background reading.

## 5. How auto-triggering works (and why it sometimes doesn't)

When a tool has multiple skills available, it doesn't apply all of them to every prompt. It picks the ones whose descriptions seem to match the current task.

The mechanism varies by tool. Some use semantic similarity. Some use keyword matching. Some have rules-based triggers. The practical implications are roughly the same regardless.

### What good triggering looks like

You ask the tool to add a feature. Without you saying anything about commits, the tool — when it gets to the part where it needs to commit — picks up your `commit-messages` skill and writes a properly-formatted message. You didn't mention commits in the prompt. The skill's description matched.

This is the moment skills click. The tool is doing the right thing without being told, because you taught it once.

### When triggering fails

Three common reasons, in order of frequency:

**1. The description is too vague.**

````markdown
description: This skill is for code reviews.
````

That'll match almost anything code-related, which means it'll either fire when it shouldn't or get ignored because the tool can't tell when it's relevant. Better:

````markdown
description: Use when reviewing a pull request, code diff, or proposed change.
            Provides a checklist for what to look for and how to phrase feedback.
````

**2. The description is too specific.**

````markdown
description: Use only when reviewing TypeScript code in the payments module
            for changes to currency rounding logic.
````

That'll trigger almost never. If you really do have a skill that's only relevant in a narrow case, fine — but most of the time you want broader applicability.

**3. The skill isn't in the right place.**

Tools find skills by looking in specific directories. If the skill is in the wrong folder, or the project-level file doesn't reference it, the tool won't see it. Check your tool's documentation for where skills live and whether you need to register them.

### How to tell whether a skill is firing

This is the question that comes up most. The answer is to ask:

> "Which skills did you apply to this response, and why?"

Most tools will answer honestly. If the skill you expected isn't in the list, the description is the first thing to look at.

You can also test deliberately: write a prompt that should trigger the skill, see if it does, then write one that shouldn't, and confirm it doesn't. Five minutes of testing is worth a week of "why isn't this working?"

## 6. Five ready-to-copy example skills

These are tool-agnostic in spirit. The exact filename and folder will differ depending on your tool — but the body content drops in either way.

### 6.1 Code reviewer

````markdown
---
name: code-reviewer
description: Use when reviewing a pull request, a code diff, or a proposed
            code change. Provides a checklist of what to look for and
            guidance on phrasing feedback.
---

# Code review

When reviewing a diff, check (in this order):

1. **Correctness.** Does it do what the description says? Are the edge
   cases handled? Are there obvious bugs?
2. **Tests.** Are new branches covered? Do existing tests still pass?
   Are the tests testing the right thing, or just the implementation?
3. **Hallucinated APIs.** Does every imported function actually exist?
   Do the function signatures match? (LLM-written code drops phantom
   imports more often than humans do.)
4. **Over-engineering.** Are there abstractions that aren't paying for
   themselves yet? Configuration that nothing configures?
5. **Style.** Does it match the repo's conventions? (Naming, file
   organization, error handling, comment style.)
6. **Security.** Any input that crosses a trust boundary unvalidated?
   Any secrets in code or logs?

How to phrase feedback:

- Lead with the most important issue, not the easiest one to spot.
- Distinguish blocking comments from suggestions. Use "blocking:" or
  "nit:" prefixes.
- Suggest concrete alternatives, not just "this is wrong."
- Praise good choices that aren't obvious — short reviews are fine,
  silent reviews aren't.

Avoid:
- Generic "looks good to me" comments.
- Bikeshedding (debating one-word naming for an hour).
- Restating what the diff already shows ("you added a function").
````

### 6.2 Commit message writer

````markdown
---
name: commit-messages
description: Use when writing git commit messages or staging commits.
            Governs commit message format and conventions.
---

# Commit messages

Format:
  <type>(<scope>): <subject>

Types:
  feat, fix, refactor, style, docs, chore, test, perf

Rules:
- Imperative mood ("add", not "added", not "adds").
- Subject ≤ 60 chars, no trailing period.
- Scope is the directory or module touched (e.g. auth, payments, ui).
- Body (optional) wraps at 72 chars and explains *why*, not *what*.
- One commit per logical change. Don't squash unrelated work.

Examples — bad:
- "fix"
- "update stuff"
- "WIP"
- "more changes"

Examples — good:
- "feat(auth): add password reset endpoint"
- "fix(invoices): correct rounding on EUR totals"
- "refactor(payments): split tax computation into helper"
- "docs(readme): document the new --watch flag"
````

### 6.3 Test scaffolder

````markdown
---
name: test-scaffolder
description: Use when writing new tests for a function or module.
            Governs test structure, naming, and coverage expectations.
---

# Test scaffolding

For every new function, the test file should include at minimum:

1. **Two happy-path tests** — the obvious common cases.
2. **One boundary test** — empty input, zero, max length, etc.
3. **One null / missing test** — what happens when something isn't there.
4. **One "weird real-world" test** — whatever the domain throws at you
   (international, malformed, mixed types).

Naming:
- Test names describe the behavior, not the implementation.
- Pattern: `test_<what_happens>_when_<condition>`.
- Bad: `test_foo_1`, `test_helper`, `test_works`.
- Good: `test_returns_none_when_input_is_empty`, `test_raises_on_unmatched_quote`.

Structure:
- One assertion per test, where possible.
- Arrange / Act / Assert with a blank line between sections.
- No I/O, no network, no time.sleep. If the function under test does I/O,
  inject the dependency.

Avoid:
- Tests that test the mock instead of the behavior.
- "Test scaffolding" tests that just import the module and assert True.
- Long shared fixtures that obscure what each test is actually checking.
````

### 6.4 Doc writer

````markdown
---
name: doc-writer
description: Use when writing or updating documentation — README sections,
            inline docstrings, or standalone guides. Governs voice,
            structure, and what to include.
---

# Documentation

Voice:
- Direct. "Run `npm install`" not "You may wish to run `npm install`."
- Plain English. No marketing language ("powerful", "robust", "seamless",
  "cutting-edge", "AI-powered").
- Second person ("you") for guides; imperative for instructions.

Structure for any "how to" section:
1. One-sentence what-it-does.
2. Minimum viable example (copy-pasteable).
3. The two or three knobs the reader will actually turn.
4. Where to go for more.

For docstrings:
- One-line summary first. End with a period.
- Blank line, then the longer explanation if any.
- Document parameters, return values, and exceptions only when they
  aren't obvious from the signature.

Avoid:
- Restating what the code already shows ("This function takes x and
  returns y").
- Documenting every parameter with "the X parameter is the X."
- Marketing-style intros before getting to the actual instructions.
````

### 6.5 PR description writer

````markdown
---
name: pr-descriptions
description: Use when writing or drafting a pull request description.
            Governs the structure and voice of PR text.
---

# PR descriptions

Structure (in this order, omit empty sections):

1. **What** — 1 to 3 bullets on what changed.
2. **Why** — link to the issue, one sentence on the motivation.
3. **How to test** — concrete steps a reviewer can run locally.
4. **Risks** — anything the reviewer should look at extra-carefully,
   or "None known."
5. **Screenshots** — only if there's a visible UI change.

Rules:
- Use only what's in the diff and the linked issue. Do not invent context.
- Reviewer should be able to read the entire description in 60 seconds.
- Link the issue number. Don't paraphrase the issue title — link it.

Avoid:
- Marketing language.
- Self-praise ("nice clean refactor").
- Apologies ("sorry this is messy" — if it's messy, clean it up).
- Emojis, badges, or shields.
````

## 7. When to write a skill vs a spec vs just prompt

Three tools, three jobs.

| TOOL | WHEN | LIFESPAN |
| --- | --- | --- |
| Just prompt | One-off task. Throwaway. You can verify the output by eye. | Seconds. |
| Spec | One specific thing to build. Correctness matters. Edge cases exist. | This task. |
| Skill | A pattern that repeats across many tasks in this codebase. | Forever. |

A useful test: *"How many times will I want this same behavior?"*

- Once → prompt.
- Once but it has to be right → spec.
- Many times → skill.

You also combine them. A skill governs *how we do PR descriptions* in this repo. A spec governs *what this specific PR description says*. They compose: the skill makes the structure and voice consistent; the spec gives this particular PR its content. The prompt becomes a single line.

## 8. Common failure modes

These show up over and over once you start using skills seriously.

**1. The description doesn't describe a _trigger_, it describes a topic.**

`description: "About commits."` doesn't tell the tool when to use the skill. `description: "Use when writing git commit messages or staging commits."` does. Always include the *when*.

**2. One enormous skill instead of three focused ones.**

A 400-line "general code style" skill will fire on everything and contribute fog to every response. Three smaller skills — one for naming, one for error handling, one for tests — are easier to trigger correctly and easier to maintain.

**3. Skills that contradict the project-level file.**

Project-level says "we use 4-space indents." A skill says "always use 2 spaces for nested sections." Now the tool has to pick. It'll pick wrong sometimes. Pick one source of truth and stick to it. (Project-level usually wins for general conventions; skills win for specific situations.)

**4. Skills that aren't actually being used.**

Write a skill, never check it's firing, six months later you find out it never triggered once because the description was too vague. Test your skills — write a prompt that should trigger them and confirm. Five minutes of testing is worth a week of "why isn't the AI following our conventions?"

**5. Skills written from memory, not from reality.**

You write down what you *think* the team's conventions are. Then you read the actual codebase and find half of them aren't true. Skills should reflect what the code actually does, not what you wish it did. (Or — fine, write down what you wish it did, but commit to changing the code to match.)

**6. Skills that try to teach the tool common knowledge.**

You don't need a skill that says "use semantic HTML" or "write tests." The tool knows. Skills are for the *non-obvious*, *team-specific* parts. The 20% that's actually about your codebase, not the 80% that's general practice.

## 9. A practical workflow

Here's how this looks in practice once you're doing it routinely.

**Setting up a new repo:**

1. Create the project-level instructions file ( `CLAUDE.md`, `.cursorrules`, `AGENTS.md`, whatever your tool uses).
2. Write the bare minimum: stack, top-level architecture, the 2-3 conventions you care most about, the "don't do that here" list. Ten lines is fine. You can add more later.
3. Commit. Done with layer 1.

**Adding skills, organically:**

You don't sit down and write all your skills on day one. You write them when you notice the same instruction landing in your prompts repeatedly.

The pattern:
1. You give the tool an instruction. (E.g. "make sure the commit message follows our format.")
2. You give the same instruction next week. And the week after.
3. The third time, you stop and write a skill instead.

That's how the right skills emerge. Don't pre-write skills speculatively.

**Maintaining the layer:**

- When the codebase changes meaningfully, update the project-level file.
- When a skill stops matching reality, update or delete it. Old skills are worse than no skills.
- PR-review the skills like you'd PR-review code. They're code, in the way that matters: they affect output, they have bugs, they need maintenance.

## 10. One last thing

The persistent layer is the difference between using AI like a search engine and using AI like a teammate.

A search engine: every query is independent. You explain yourself every time. You re-paste the same context. The tool has no memory of you, your project, or your conventions.

A teammate: knows the codebase, knows the conventions, knows what your team doesn't do. Doesn't need to be told twice. Reads the room.

The persistent layer is how you turn the search engine into the teammate. You don't get there with a clever prompt. You get there with a few small files in your repo.

Write them. Commit them. Forget about them. They keep working.

That's the whole point.
