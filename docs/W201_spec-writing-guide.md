# The SPEC Writing Guide

*A practical guide to writing specs that get you the code you actually*

*wanted — the first time.*

## 1. Why this guide exists

If you've used an AI coding tool for more than a week, you've felt this: you write a reasonable prompt, you get back code that runs, you ship it, and a week later something quietly breaks because the model handled a case you didn't think to mention.

That's not a prompting problem. That's a spec problem.

A prompt is a request. A spec is a definition. The prompt says *"do this"*, the spec says *"here's exactly what done looks like."* When you write the spec first, you don't just get better output — you find the cases you hadn't thought of, before the model does.

This guide teaches one framework — **SPEC-to-PROMPT** — and then shows you how to use it across the kinds of tasks you actually do every week.

It's tool-agnostic. The framework works whether you're using Claude Code, Cursor, Copilot, Aider, Windsurf, or pasting into a chat window. Pick whichever your team allows.

### Who this is for

- Working programmers using AI as part of their daily flow.
- Anyone who's ever shipped AI-generated code and then found a bug they should have caught.
- People moving from "I prompt, I hope" to "I spec, I ship."

### What you'll get out of it

- A 5-part framework that fits on one slide.
- A copyable template.
- 15+ worked examples across the tasks programmers actually do.
- A clear sense of when to write a heavy spec, when a light one is enough, and when not to bother at all.

## 2. The framework

Five parts. That's it.

| # | PART | WHAT IT ANSWERS |
| --- | --- | --- |
| 1 | Goal | What is this for, in one sentence? |
| 2 | Input / Output | What goes in, what comes out, in exact shapes? |
| 3 | Rules | What's the logic, including the edge cases? |
| 4 | Test Cases | Concrete input → expected output. Five or more. |
| 5 | Constraints | Language, dependencies, performance, style. |

Then the prompt collapses to one line:

> "Implement per the spec."

That's the entire move. Anything beyond that line is you repeating yourself.

### Why these five, and not others

Plenty of other frameworks exist (CRISPE, RTF, CO-STAR, and so on). They're fine. SPEC-to-PROMPT is built for code specifically because code has properties prose doesn't:

- **Code has types.** "Returns a boolean" is information; "returns true or false" is the same information written less well. The Input/Output section forces precision.
- **Code has edge cases.** Empty inputs, nulls, off-by-one, unicode, time zones. The Rules section is where you go look for them on purpose.
- **Code can be tested.** Test Cases give the model — and you — an objective definition of "done."
- **Code runs in an environment.** Constraints capture what makes this *your* codebase, not a generic one.

The Goal is there because if you can't write the goal in one sentence, you don't actually know what you're asking for, and no spec is going to save you.

## 3. The five parts, one by one

### 3.1 Goal

One sentence. Not two. Not a paragraph.

If you can't compress it to one sentence, the task is probably two tasks. Split it and write two specs.

**Bad goal:** *"Build a function for the user data."* **Good goal:** *"Validate that a string is a properly formatted US zip code."*

The good one tells you what's being checked, against what definition, returning what kind of answer. The bad one tells you nothing.

### 3.2 Input / Output

Be exact about shapes. Names of fields. Types. Allowed values. Optional vs required. Empty vs null vs missing — these are not the same thing and your code will treat them differently.

**Loose:** *"Takes a user, returns whether they can log in."* **Tight:** *"Input:* `{ email: string, password: string }` *. Output:* `{ ok: true, user_id: string } | { ok: false, reason: 'no_user' | 'bad_password' | 'locked' }` *."*

The tight version has already made three decisions the loose one ducked: the input is an object not positional args, the output is a tagged union not a boolean, and there are exactly three failure reasons.

### 3.3 Rules

Rules are the logic. They're also where you go hunt for the cases you haven't thought about yet.

When you write rules, you are deliberately stress-testing your own understanding. Useful prompts to ask yourself:

- What happens on empty input?
- What happens on null / undefined / missing?
- What happens at the boundaries — zero, negative, max int, very large strings?
- What happens with unicode, with emoji, with right-to-left text?
- What happens across time zones, leap years, DST transitions?
- What happens when two rules collide?

You don't have to handle all of these — you just have to *decide* what happens. "Reject with error" is a valid answer. "Undefined behavior" is also a valid answer, if you write it down.

### 3.4 Test Cases

Five or more. Concrete. Input on the left, expected output on the right.

This is where most specs fail. People write four happy-path test cases and call it done. The interesting ones are the unhappy paths.

Aim for this mix:

- Two happy-path cases (the obvious ones).
- One boundary case (empty, zero, max length).
- One null / missing case.
- One "weird real-world" case (whatever your domain throws at you — international addresses, fractional currency, malformed data).

You will find that writing the fifth test case is the moment you discover a Rule you forgot.

### 3.5 Constraints

The boring section that quietly determines whether the output fits your codebase.

- Language and version.
- Allowed dependencies (and forbidden ones).
- Performance bounds, if they matter.
- Style — naming conventions, file structure, error-handling pattern.
- Any framework or pattern the result should match.

Most teams have an unwritten "we don't do that here" list. Constraints is where you write it down.

## 4. The template

Copy this into a `spec.md` file, or paste it at the top of your prompt, and fill it in.

````markdown
# Spec: <one-line title>

## Goal
<One sentence. What is this for?>

## Input / Output
Input:
  <shape, types, fields>

Output:
  <shape, types, fields>

## Rules
- <rule 1>
- <rule 2>
- <handle empty / null / missing>
- <handle boundaries>
- <handle conflicts>

## Test Cases
| # | Input | Expected output |
|---|-------|-----------------|
| 1 | <happy path>      | <output> |
| 2 | <happy path>      | <output> |
| 3 | <empty / null>    | <output> |
| 4 | <boundary>        | <output> |
| 5 | <weird real case> | <output> |

## Constraints
- Language: <e.g. TypeScript 5+>
- Dependencies: <allowed / forbidden>
- Performance: <if it matters>
- Style: <naming, error handling, patterns>
````

That's the whole template. Put it in your snippets, your editor, or a corner of your repo. Don't reinvent it.

## 5. Worked examples

Fifteen real specs across the kinds of tasks programmers actually do. They escalate in size — some are 10 lines, some are 30. The point isn't to copy them; it's to see the framework applied to enough different shapes that you recognize the pattern.

A note before you read them. The spec is the artifact, but the *act of writing* the spec is where most of the value is. As you read each one, notice: which Rule would you have forgotten? Which Test Case would you have skipped? That's the muscle this is building.

The examples are grouped loosely — small functions, refactors and tests, code-explanation tasks, larger build tasks. Skim the section headings; jump to whichever one looks most like the work you do tomorrow.

### 5.1 Validate a US zip code

The hello-world of specs. Short, sharp, useful. Even at this scale, notice how the spec catches three things a casual prompt would miss: the 5+4 format, what to do with whitespace, and what to do with `null`.

````markdown
## Goal
Validate that a string is a properly formatted US zip code.

## Input / Output
Input:  string
Output: boolean

## Rules
- Valid: 5 digits ("12345") or 5+4 with hyphen ("12345-6789").
- No leading/trailing whitespace tolerated.
- Empty string → false.
- null / undefined → false (do not throw).

## Test Cases
"12345"        → true
"12345-6789"   → true
"1234"         → false
"12345 "       → false
""             → false
null           → false

## Constraints
- TypeScript, no dependencies.
- Pure function, no I/O.
````

### 5.2 Parse a CSV row safely

Where naive prompts produce naive code that breaks on quoted commas. Most engineers, asked for a CSV parser, will get back a working `split(",")` and call it shipped — until the first row with `"Smith, John"` in a name field arrives in production.

The spec below is the difference. By the time you've written rule 3 ("inside a quoted field, `""` means a literal `"` "), you've decided how the parser handles the case the casual prompt would have silently failed on.

````markdown
## Goal
Parse a single CSV row into an array of fields, respecting quoted commas and escaped quotes.

## Input / Output
Input:  string (one row, no trailing newline)
Output: list[string]

## Rules
- Comma is the delimiter.
- Fields may be wrapped in double quotes; commas inside quotes are literal.
- Inside a quoted field, "" means a literal ".
- Whitespace around fields is preserved (do not strip).
- Empty input → [].
- Unmatched quote → raise CsvParseError("unmatched quote").

## Test Cases
'a,b,c'              → ['a','b','c']
'a,"b,c",d'          → ['a','b,c','d']
'a,"b""c",d'         → ['a','b"c','d']
'a, b ,c'            → ['a',' b ','c']
''                   → []
'a,"b'               → raises CsvParseError

## Constraints
- Python 3.10+, stdlib only.
- Do not use the csv module — write the parser by hand for clarity.
````

### 5.3 Refactor a function

Specs aren't only for new code. They're great for refactors, because the spec *is* the contract the refactor must preserve. A refactor without a spec is hope dressed up as engineering.

Notice how this spec doesn't describe what the refactored code should look like — it describes what must stay true after the refactor. That's the right level. The model gets to choose the implementation; the spec defines what counts as success.

````markdown
## Goal
Refactor `calculate_invoice_total` to separate tax computation from total computation, without changing observable behavior.

## Input / Output
Existing public signature:
  calculate_invoice_total(items: list[Item], region: str) -> Money

Must remain the same.

## Rules
- Extract a private helper `compute_tax(subtotal: Money, region: str) -> Money`.
- The original function should call the helper, not duplicate logic.
- Behavior must be identical for all current callers — same inputs, same outputs, same exceptions, same rounding.
- Do not change tax rates, region rules, or rounding behavior in this refactor.

## Test Cases
All existing tests in tests/test_invoices.py must pass without modification.
Add 3 new tests directly against compute_tax for the regions: "US-CA", "EU-DE", "UNKNOWN".

## Constraints
- Same file (invoices.py).
- No new dependencies.
- Keep the diff small — this is a refactor, not a rewrite.
````

### 5.4 Write tests for an existing function

Asking an AI to "write tests for this function" without a spec gets you the four obvious happy-path tests and nothing else. Coverage looks fine. Your edge cases remain untested. Six months later, an unrelated change breaks one of those untested cases, and the test suite stays green.

The spec is how you ensure the tests actually exercise the parts that can break.

````markdown
## Goal
Write a complete unit test suite for the existing function `normalize_phone_number`.

## Input / Output
The function under test:
  normalize_phone_number(raw: str, default_country: str = "US") -> str | None

## Rules
- Cover happy paths for at least 3 country codes the function supports.
- Cover at least 4 unhappy paths: empty, null-equivalent, garbage characters, wrong country.
- Each test should test exactly one behavior.
- Use the existing test framework (pytest) and naming convention (test_<behavior>).
- Do not mock — this is a pure function.

## Test Cases (the suite must include at least these)
- US format with parens          "(415) 555-2671"  → "+14155552671"
- US format with dashes          "415-555-2671"    → "+14155552671"
- Already E.164                  "+14155552671"    → "+14155552671"
- UK number with default_country="GB"  "020 7946 0958"  → "+442079460958"
- Empty string                   ""                → None
- Garbage                        "hello"           → None
- Too short                      "12"              → None
- Wrong country mismatch         spec'd by team lead

## Constraints
- pytest, no extra plugins.
- One file: tests/test_phone.py.
- No I/O, no network.
````

### 5.5 Explain a codebase

Yes, you can spec a *question*. Specs aren't only for code — they're for any task where the output shape matters.

This one's underrated. New engineers cost teams hundreds of hours of "where is X?" and "how does Y work?" An AI that's read the codebase can answer those — but only if you've told it what shape of answer is useful. A wall of bullet points isn't. A targeted one-pager is.

````markdown
## Goal
Produce a one-page architectural summary of this repository for a new engineer joining the team.

## Input / Output
Input:  the repository root.
Output: Markdown, ≤ 1 page when rendered.

## Rules
- Section 1: one-paragraph "what does this do" in plain English.
- Section 2: top-level directory map with a one-line purpose for each.
- Section 3: the 3-5 most important files and why.
- Section 4: how a request flows through the system (entry point → output).
- Do not list every file. Do not include a feature list.
- Do not invent files or directories that don't exist — read first.

## Test Cases
After reading the summary, a new engineer should be able to:
1. Name the entry point file.
2. Point to where business logic lives.
3. Describe the request lifecycle in one sentence.

## Constraints
- Markdown only.
- No marketing language ("powerful", "robust", "cutting-edge").
- Read the actual code; do not infer from filenames alone.
````

### 5.6 Migrate an API call

Migrations are where AI shines and where it also goes off the rails. The work is mechanical and repetitive — perfect for delegation. But it's also the kind of task where one misread call site introduces a subtle bug that doesn't surface for weeks.

The spec below does two things: it constrains the scope (don't refactor adjacent code, don't delete the deprecated function yet) and it gives you a verification step ( `grep` returns only the definition). That second part is the often-missed move.

````markdown
## Goal
Migrate all call sites from the deprecated `client.search_v1(...)` to the new `client.search_v2(...)` signature.

## Input / Output
v1: search_v1(query: str, limit: int = 10) -> list[Result]
v2: search_v2(*, query: str, limit: int = 10, filters: dict = None) -> SearchResponse

SearchResponse.results is the equivalent of v1's return value.

## Rules
- Every call to search_v1 must be replaced with an equivalent call to search_v2.
- Where call sites use the return value as a list, access `.results` after the call.
- Do not pass `filters` unless the original code clearly intended one (don't invent filters).
- Update tests that mock search_v1 to mock search_v2 with the same return shape.
- Do not delete search_v1 — that's a separate cleanup PR.

## Test Cases
- All existing tests pass after the migration.
- grep for `search_v1` returns only the function definition itself.
- No new linter warnings.

## Constraints
- One PR.
- Diffs only at call sites and their tests; do not refactor unrelated code in this change.
````

### 5.7 Debug a flaky test

A spec for a debugging task. The "output" is a fix, but the structure still helps — and the Rules section is doing a lot of work here, defining what *not* to do (no `time.sleep`, no skipping the test, no retry-loops over the symptom).

This is where specs earn their keep on judgment-heavy tasks: not by telling the model what to do, but by ruling out the shortcuts you don't want.

````markdown
## Goal
Diagnose and fix the cause of `test_user_signup_flow` failing roughly 1 in 20 runs.

## Input / Output
Input:  the failing test, the codebase, the last 10 CI logs (attached).
Output: a fix (code change + a one-paragraph explanation in the PR description).

## Rules
- Reproduce locally first — do not propose a fix without a repro, even if probabilistic.
- The fix must address the root cause, not retry-loop the symptom.
- If the cause is in test code, fix the test. If it's in production code, fix that and add a regression test.
- If the cause cannot be determined in 60 minutes, write up the hypotheses and stop.

## Test Cases
- The test, run 100 times locally, passes 100 times after the fix.
- No other test starts failing.
- The PR description names the root cause in one sentence.

## Constraints
- No `time.sleep` band-aids.
- No skipping or marking the test as flaky.
- Do not refactor adjacent code in this PR.
````

### 5.8 Convert formats

Format conversion looks trivial until you read the third Rule and realize you have to make a decision about nested objects. Flatten? Stringify? Drop?

There's no universally right answer. The point of the spec is that you've made *a* choice, deliberately, before writing any code. Without the spec, you'd have made the choice anyway — by accepting whatever the model picked first.

````markdown
## Goal
Write a function that converts a JSON event log into a flat CSV suitable for spreadsheet import.

## Input / Output
Input:  path to a .jsonl file (one JSON object per line).
Output: a .csv file at the same path with .csv extension.

## Rules
- Each JSON object becomes one row.
- The set of CSV columns is the union of keys across all objects.
- Missing keys produce empty cells (not "null", not "None").
- Nested objects are flattened with dot notation: `{"a": {"b": 1}}` → column `a.b`.
- Arrays are JSON-encoded as a string in their cell.
- Preserve the input file's row order.

## Test Cases
- 3 flat objects with overlapping keys → CSV with the union, missing cells empty.
- Object with nested dict → flattened with dot notation.
- Object with array → array stored as JSON string.
- Empty file → CSV with no rows but still a (empty) header line.
- Mix of types in same column → all stored as strings, no exception.

## Constraints
- Python 3.10+, stdlib only.
- Stream the input — do not load the whole file into memory.
- Atomic write (write to .tmp, then rename).
````

### 5.9 Write a README section

Documentation specs are some of the most useful you'll write, because the things that make documentation bad — marketing voice, restating the code, missing the actual question the reader had — are exactly the things specs can rule out.

````markdown
## Goal
Write the "Getting Started" section of the README for this CLI tool.

## Input / Output
Input:  the repo (the user can read code, tests, package.json).
Output: a Markdown section, ~150-250 words, with copy-pasteable commands.

## Rules
- Include: install command, one-line "what does it do", one minimal example, link to fuller docs.
- Commands must be runnable as-written on macOS and Linux. Note Windows differences only if non-trivial.
- Use real flags from the actual CLI — read the source.
- Do not include a feature list, comparisons to other tools, or marketing language.

## Test Cases
A reader who has never seen this tool should, after reading this section, be able to:
1. Install it.
2. Run it once successfully.
3. Know where to go for more.

## Constraints
- Markdown only.
- One H2 ("## Getting Started"), no H1 (the README has its own).
- No emoji.
````

### 5.10 Draft a PR description

A PR description has a job: get the reviewer to "yes" or "request changes" with the right context, in under a minute. Most don't. The spec catches the common failure modes — invented context, missing risk callouts, no test instructions — and forces them all to be addressed.

````markdown
## Goal
Generate a PR description from a diff and the linked issue.

## Input / Output
Input:  the diff (unified format), the linked issue title and body.
Output: a Markdown PR description.

## Rules
- Section 1: "What" — 1-3 bullets on what changed.
- Section 2: "Why" — link to the issue, one sentence summary of the motivation.
- Section 3: "How to test" — concrete steps a reviewer can run.
- Section 4: "Risks" — anything reviewers should look at extra-carefully, or "None known".
- Use only what's in the diff and the issue. Do not invent context.
- Keep it short. A reviewer should read the whole thing in 60 seconds.

## Test Cases
- Diff with one new function + tests → "What" lists both, "How to test" gives the test command.
- Diff with a refactor → "Risks" mentions any behavior-preserving claims.
- Diff with no linked issue → "Why" says "no linked issue" rather than fabricating one.

## Constraints
- Markdown only.
- No emoji, no badges, no marketing.
````

### 5.11 Generate release notes

Release notes are the single best automation candidate in most teams' workflows. The inputs are clean (two tags, a diff), the desired output is highly structured, and the cost of a small inconsistency is low. Spec it once, and the same script generates the same shape every release.

````markdown
## Goal
Generate human-readable release notes from the diff between two git tags.

## Input / Output
Input:  two git tags (from_tag, to_tag).
Output: Markdown, sectioned as below.

## Rules
- Sections (in order, omit empty ones):
    1. New features
    2. Improvements
    3. Bug fixes
    4. Breaking changes
    5. Internal / chore (omit unless flagged)
- One bullet per merged PR; pull the title and #number.
- Categorize using conventional-commit prefixes (feat, fix, refactor, chore, etc.) where present; otherwise infer cautiously.
- Do not invent changes. If a PR title is uninformative, use it verbatim — don't embellish.

## Test Cases
- 5 PRs with mixed conventional-commit prefixes → correctly grouped.
- A PR titled "fix" with no scope → appears under Bug fixes, verbatim.
- A range with only chore commits → output is "No user-facing changes."

## Constraints
- Markdown only.
- No marketing language.
- Reproducible: same inputs → same output.
````

### 5.12 Build a small UI component

UI work is where Input/Output specs really earn their keep. The Props section *is* the contract. Once it's locked, the model can't quietly add an internal source of truth or invent a new prop you didn't ask for.

````markdown
## Goal
Build a `<TagInput />` component: an input that lets the user type tags separated by Enter or comma.

## Input / Output
Props:
  value: string[]
  onChange: (next: string[]) => void
  placeholder?: string
  maxTags?: number  // default 20

## Rules
- Enter or comma commits the current input as a tag.
- Backspace on empty input removes the last tag.
- Duplicates are silently dropped.
- Trim whitespace; reject empty tags after trim.
- At maxTags, ignore further input until one is removed.
- All state changes go through onChange — no internal source-of-truth for `value`.

## Test Cases
- Type "react", press Enter → ["react"].
- Type "react,redux," → ["react", "redux"].
- Backspace on empty → removes last tag.
- Add "react" twice → still ["react"].
- maxTags=2, try to add a third → ignored.

## Constraints
- React 18+, function component, hooks only.
- No external libraries.
- Plain CSS (no Tailwind, no styled-components) — match the host project.
- ARIA: input has aria-label, removed tags announce to screen readers.
````

### 5.13 Scaffold a CRUD endpoint

Bigger specs aren't more rigorous — they just cover more surface. Notice how this one leans heavily on "follow the existing pattern in `src/api/users.*`." That's a Constraint doing the work of fifty rules. When you have a good codebase to pattern-match against, point the spec at it.

````markdown
## Goal
Add a CRUD API for the `Project` resource, matching existing conventions in this codebase.

## Input / Output
Endpoints (REST):
  GET    /projects
  GET    /projects/:id
  POST   /projects
  PATCH  /projects/:id
  DELETE /projects/:id

Project shape:
  { id: string (uuid), name: string, archived: boolean, created_at: ISO8601 }

## Rules
- Follow the existing pattern in src/api/users.* (handlers, validators, tests).
- Validation rules for name: 1-120 chars, no leading/trailing whitespace.
- archived defaults to false on create.
- PATCH accepts partial updates; unspecified fields are unchanged.
- DELETE is soft delete (sets archived=true), not a real delete.
- Authorization: must use the existing requireAuth middleware.

## Test Cases
- Each endpoint has at least one happy-path and one validation-failure test.
- DELETE returns 204 and subsequent GET shows archived=true.
- POST with name="" returns 400 with the standard error shape.

## Constraints
- TypeScript, Express, the existing repo's patterns.
- No new top-level dependencies.
- Migration file for the new table follows existing migration naming.
````

### 5.14 Write a regex

Regex is where having ten test cases beats having ten paragraphs of explanation. The Rules describe what semver is; the Test Cases tell you whether the regex you got back actually matches what you meant.

If a test case fails, you don't argue with the model about regex — you point at the failing case and say "fix this." That's the loop you want.

````markdown
## Goal
A regex that matches semantic-version strings (semver 2.0.0).

## Input / Output
Input:  a string.
Output: match object or null.

## Rules
- Format: MAJOR.MINOR.PATCH, optionally followed by -PRERELEASE and/or +BUILD.
- MAJOR/MINOR/PATCH are non-negative integers, no leading zeros (except "0").
- PRERELEASE: dot-separated identifiers; each is alphanumeric + hyphen; numeric identifiers must not have leading zeros.
- BUILD: dot-separated identifiers; each is alphanumeric + hyphen.
- Anchored — must match the whole string.

## Test Cases
"1.2.3"                      → match
"1.2.3-alpha.1"              → match
"1.2.3+build.5"              → match
"1.2.3-rc.1+build.5"         → match
"01.2.3"                     → no match (leading zero)
"1.2"                        → no match (incomplete)
"1.2.3-"                     → no match (empty prerelease)
""                           → no match

## Constraints
- One regex, anchored with ^ and $.
- Provide both a verbose (commented) and a one-line form.
- Note which flavor of regex (PCRE / Python / JS) — they differ on a few details.
````

### 5.15 Summarize a log file

A spec for a summarization task. The "no log lines verbatim except as short examples" rule and the "do not invent errors" rule are the ones doing the most work — both are guardrails against the failure modes summarization tasks actually exhibit.

Notice that the Test Cases here are about *properties* of the output, not specific input → output pairs. That's allowed. As specs get fuzzier (summaries, explanations, reviews), property-style test cases become more useful than literal ones.

````markdown
## Goal
Summarize a server log file into a one-page incident report.

## Input / Output
Input:  path to a log file (plain text, lines may include timestamps and levels).
Output: Markdown report.

## Rules
- Section 1: the time window covered (first → last timestamp).
- Section 2: counts by log level (INFO / WARN / ERROR / FATAL).
- Section 3: the top 5 distinct error messages by frequency, with counts.
- Section 4: any 5xx response codes, with counts and example request paths.
- Do not include log lines verbatim except as short examples.
- If the log has no errors, say so explicitly — do not invent any.

## Test Cases
- 1000-line log, mixed levels → counts match `grep | wc -l` for each level.
- Log with no errors → Section 3 reads "No errors in this window."
- Log with one repeated stack trace → counted once per occurrence, shown once.

## Constraints
- Markdown only.
- No log lines longer than 200 characters in the report.
- Read the file as a stream — do not assume it fits in memory.
````

Fifteen examples is a lot, and the point isn't to memorize them. It's to internalize the shape. After a few weeks of writing specs, you'll stop reaching for the template — you'll write the Goal, sketch the Input/Output in your head, and rough out three test cases before you've even decided whether to write any of it down. That's the real outcome. The template is training wheels.

## 6. Light spec vs heavy spec

You don't need a full spec for everything. Knowing which mode you're in is itself a skill.

### When a heavy spec is worth it

- Code that's going into a real codebase and will live there.
- Anywhere correctness matters more than speed.
- Tasks with non-obvious edge cases (parsing, validation, anything money-related, anything involving time).
- When you'll be away from the result for a while and won't remember what you asked for.
- Anything that's going to be reviewed by other humans.

### When a light spec is enough

- Prototyping. Exploring. "Does this idea even work?"
- Throwaway scripts you'll run once.
- Tasks where you can verify the output by eye in 30 seconds.

A light spec is just Goal + a couple of bullets. Sometimes it's just the Goal. That's fine.

### A useful test

> Will I be sad if this code does the wrong thing on an edge case I didn't think of?

If yes: heavy spec. If no: light spec or none.

The 15 minutes you spend on a heavy spec saves the 2 hours of debugging when the model handled the edge case the way it felt like, not the way you needed.

## 7. Common failure modes

Specs that don't work usually fail in one of these predictable ways.

**1. The spec describes the implementation, not the contract.** "Use a for-loop to iterate over each item, then..." That's pseudo-code, not a spec. Specs say *what*, not *how*. Let the model choose the how.

**2. The Rules section has no Rules.** "Handle errors gracefully." What does graceful mean? "Validate the input." Validate against what? Vague rules are how you find yourself debugging the model's interpretation of vague rules.

**3. Test cases are all happy paths.** Five test cases, all of which test the same easy case in different inputs. The unhappy paths are where the value is. A spec with one weird test case beats a spec with five normal ones.

**4. The Constraints section has been omitted.** The model gives you idiomatic code — for some idiom that isn't yours. Then you spend an hour reformatting it to match the rest of the codebase. Constraints are how you stop that happening.

**5. The Goal is two goals in a trench coat.** "Validate the input and store it in the database and send a notification." That's three specs. Splitting them gives you three small, testable pieces. Combining them gives you one tangled mess.

**6. The spec is longer than the code would have been.** Sometimes you can just write the function. If a spec for a 4-line utility is taking 30 lines, write the utility. Reach for a spec when the cost of getting it wrong is higher than the cost of writing the spec.

## 8. How specs connect to skills

A spec is per-task. A skill is per-pattern.

When you find yourself writing the same Constraints section every time — "TypeScript 5+, no new dependencies, error pattern matches `src/errors/`, naming follows our conventions" — that's a signal. Pull those into a skill. The skill carries them automatically. Your specs get shorter.

The rule of thumb:

- **Spec** = what to build, this one time.
- **Skill** = how we build, every time, in this codebase.

A new feature is mostly spec. A house style is mostly skill. Most real work is some of both.

## 9. A practical workflow

Here's how this looks day-to-day, once you've done it a few times.

1. Open a `spec.md` (or paste the template into your prompt window).
2. Write the Goal first. If you can't, the task isn't ready.
3. Sketch Input/Output. If you can't be specific, you're missing information — go find it before you write code.
4. Write Rules. Use the edge-case prompts from Section 3.3 to stress-test.
5. Write 5+ Test Cases, including unhappy paths. This is where you find the rule you missed.
6. Add Constraints — short list, mostly carried over from your skills if you have them.
7. Hand it over with: *"Implement per the spec."*
8. Review the output against the Test Cases. If something's off, you'll usually find it's a Rule you stated badly, not a model failure.

Most of the value lands in steps 3-5. The act of writing the spec is what sharpens your own thinking. The model is almost a side effect.

## 10. One last thing

The point of a spec isn't to constrain the AI. It's to make you be specific.

The AI is fine. It's been fine for a while. The bottleneck has shifted upstream — to whether *you* know exactly what you want. Specs are the cheapest tool we have for surfacing the parts you didn't realize you hadn't decided yet.

Write specs. Even short ones. Especially short ones. You'll ship faster, debug less, and stop being surprised by your own code.
