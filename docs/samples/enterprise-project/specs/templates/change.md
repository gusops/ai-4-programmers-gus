# <ID> · <one behavior>

Draft. Record owner, change type, base revision, affected repositories and baseline link. Record scope and design decisions separately.

## Repository coordination

For a multi-repository change, keep this specification in common. Link the approved revision from each MR. Use aliases from the project registry and add one row per affected repository. Omit this section for standalone work.

| Alias | Owner | Base revision | Contract and supported versions | Tasks and case IDs | MR and tested revision |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Record release order, compatibility window, rollback boundaries and evidence that each application can build and run independently.

## Goal

What observable outcome should change? For refactoring, name the behavior to preserve.

## Input / Output

Define actors, request shape, missing values, responses, errors and durable effects.

## Rules

Give each rule an ID. Specify precedence and the expected outcome on failure. For defects include a minimal reproduction and the current result.

## Test cases

| ID | Rule | Input and state | Expected outcome and forbidden effects |
| --- | --- | --- | --- |
| T1 | | Valid case | |
| T2 | | Alternate valid case | |
| T3 | | Boundary | |
| T4 | | Missing value | |
| T5 | | Domain failure | |

## Constraints

List contract, compatibility, capacity and rollback constraints.

## Environment behavior

Record dev, test and prod differences and negative cases, or justify no change.

## Enterprise compliance

Identify policy revision, evidence, pending decisions and authorized approvers.

## Dependencies and restrictions

Identify approved source, affected versions, availability, compatibility and blockers. For a finding record owner, risk and next verification.

## Verification

Link test IDs, revision, commands, actual outcomes, remaining gaps and review decisions. Leave approval pending until explicitly recorded.
