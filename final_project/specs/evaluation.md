# Spec: Evaluate a candidate release

## Goal

Decide whether a model or prompt meets the memo's quality targets.

## Input / Output

Input:

- Three runs of 70 held-out fictional cases per candidate.
- Case: {id: string, references: Event[], prediction: [classification result](classification.md) or null}
- Event: {description: string, accepted_codes: nonempty LifeAspect[]}
- Metadata: model, prompt and dataset versions (strings), acceptance_passed (boolean).

Output:

- Per run: precision, recall and category_accuracy (numbers in [0,1] or null), per-aspect accuracy, valid_empty and valid_first (integers), passed (boolean).
- Candidate: passed (boolean) and failed criteria (string array).

## Rules

- Keep 30 development examples separate. Match events by meaning one-to-one before checking exact allowed codes. Invalid predictions add all reference events as misses.
- Divide matched by predicted, matched by expected and correctly categorized by matched respectively. Undefined metrics block passing. Apply unrounded README thresholds separately to each of three runs. Require all acceptance tests.
- Two reviewers resolve labels before testing. Reserve ten empty cases and at least ten reference actions per aspect. Reject duplicate IDs and incomplete reference data. A missing prediction is an invalid first response.
- Count unmatched duplicates as extra predictions. An invalid response contributes no predicted actions. Report undefined aggregate ratios as null.
- Require precision >= 0.95, recall >= 0.90, category accuracy >= 0.90, 10/10 correct empty cases and >= 69/70 valid first responses in each run. Never average away failures.

## Test Cases

| # | Input | Expected output |
|---|---|---|
| 1 | Correct paraphrase | One match |
| 2 | Approved alternate code | Full credit |
| 3 | Missing result for two actions | Two misses and invalid response |
| 4 | One event predicted twice | 50% precision and 100% recall |
| 5 | Wrong code for matched event | Match with zero category credit |
| 6 | No predictions | Undefined precision, fail |
| 7 | 69 valid answers with a failed empty case | Fail empty-result gate |
| 8 | All ratios exactly at threshold, 10 empty correct, 69 valid, all acceptance tests pass in all runs | Pass |
| 9 | One run at 94.99% precision | Fail even if displayed as 95% |
| 10 | Duplicate held-out ID | Reject dataset before evaluation |

## Constraints

- Language: Python 3.14.
- Dependencies: LangSmith for synthetic experiments only. Keep the scorer runnable offline.
- Performance: Score 210 first attempts per candidate. Exclude retries from the evaluated set.
- Style: Record reviewer matches and version IDs. Separate pilot feedback from measured release criteria.
