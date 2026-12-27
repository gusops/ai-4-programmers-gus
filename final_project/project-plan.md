# Life Compass delivery plan

The [Option 2 memo](../README.md) contains the full product definition and both prompt examples. This plan tracks implementation separately from the [Option 2 deliverables](https://springboardedu.instructure.com/courses/333/modules/items/32258).

## Proposed implementation order

| Work item | Completion condition |
|---|---|
| [Save a private entry](../final_project/specs/journal.md) | Keep the original page available even if AI fails. |
| [Correct saved activities](../final_project/specs/review.md) | Let the writer correct the interpretation while preserving the source. |
| [Calculate the distribution](../final_project/specs/dashboard.md) | Identify the least-recorded aspects in a selected period. |
| [Extract completed activities](../final_project/specs/classification.md) | Map each distinct completed action to one life aspect. |
| [Handle classification retries](../final_project/specs/processing.md) | Prevent duplicate writes and stale results. |
| [Evaluate a candidate release](../final_project/specs/evaluation.md) | Decide whether a model or prompt meets the memo's quality targets. |

Build the manual journal, correction controls and dashboard together first so a writer can verify a complete day without model access. Then connect extraction and retry handling. Run the evaluation before a pilot.

## Working assumptions

- AI processing is opt-in. A valid result counts immediately and remains editable. Manual pages can be saved before adding actions.
- Each page represents one local date. The slider uses calendar periods. Last recorded dates span all history.
- FastAPI, PostgreSQL, the model candidate, operational limits and evaluation thresholds are design choices to validate before rollout.

## Development guidance

See [project instructions](../final_project/AGENTS.md) and the reusable skills below.

- [Feature specifications](../.agents/skills/compass-spec/SKILL.md)
- [Code review](../.agents/skills/compass-review/SKILL.md)
- [Test scaffolding](../.agents/skills/compass-tests/SKILL.md)
- [Documentation](../.agents/skills/compass-docs/SKILL.md)
- [Commit messages](../.agents/skills/compass-commits/SKILL.md)
- [Pull request descriptions](../.agents/skills/compass-pr/SKILL.md)
- [AI evaluation](../.agents/skills/compass-evaluation/SKILL.md)
