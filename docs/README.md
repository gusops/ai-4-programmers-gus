# Copilot guide to spec-oriented development

Start here when a developer asks you to use this documentation. Identify the target workspace and the requested outcome, then follow the matching path below. Read only the references needed for that task.

**Treat `samples/` as reference material.** Work in the developer's target project unless they explicitly ask to edit the starter. The fictional migration system, enterprise policies, registry entries and test results do not establish facts or permissions for another project.

## Choose the workflow

| Developer's goal | Start here | First deliverable |
| --- | --- | --- |
| Onboard existing repositories | [Multi-repository onboarding prompt](samples/enterprise-project/.github/prompts/onboard-multi-repo.prompt.md) and [workspace guide](samples/enterprise-project/onboarding/multi-repo.md) | Read-only architecture assessment and a file plan grouped by Git root |
| Create a project from scratch | [New-project prompt](samples/enterprise-project/.github/prompts/create-project.prompt.md) | A proposed stack, directory tree and first testable capability based on the developer's goal |
| Change an onboarded system | [Workflow table](samples/enterprise-project/workflows/README.md) and [change template](samples/enterprise-project/specs/templates/change.md) | Impact analysis and acceptance cases against the target project's approved baseline |
| Evaluate the framework itself | [Design proposal](samples/README.md), [starter guide](samples/enterprise-project/README.md) and [pilot exercises](samples/enterprise-project/onboarding/pilots.md) | Findings from the requested exercise, clearly labeled as sample results |

For onboarding or project creation, read the selected prompt in full. Present the plan and wait for explicit approval before writing files. If the target repositories are unavailable, identify the missing folders and limit the assessment to verified evidence.

## Use the guides and sample folders

- [W201 — Spec writing](W201_spec-writing-guide.md) explains how to specify one outcome, inputs and outputs, rules, test cases and constraints. Use it when drafting or reviewing a requirement.
- [W202 — Skills and persistent context](W202_skills-and-persistent-context-guide.md) helps decide whether guidance belongs in project instructions, a reusable skill or a task-specific spec.
- [Agent and skill catalog](samples/enterprise-project/CATALOG.md) maps tasks to roles and procedures. Select only relevant definitions. Check [model preferences](samples/enterprise-project/governance/model-routing.md) against actual availability and company policy before delegating.
- [Context](samples/enterprise-project/context/project-overview.md), [baseline](samples/enterprise-project/specs/baseline/migration-request/spec.md) and [proposed change](samples/enterprise-project/specs/changes/REQ-001/spec.md) illustrate how to separate current behavior from requested behavior. Cite the real repository, revision, path and symbol for findings.
- [Environment matrix](samples/enterprise-project/environments/environment-matrix.md) and [blocked dependency example](samples/enterprise-project/specs/changes/SEC-001/spec.md) illustrate how to document deployment differences and internal artifact restrictions. Never bypass an approved registry to unblock a fix.

## Coordinate separate repositories

Use the [sample registry](samples/enterprise-project/project-registry.yml) to understand the mapping between workspace aliases and repository responsibilities. Verify each actual Git root and its local instructions before assigning work.

Keep shared agents, skills, policies and specifications in the common development repository. Use one change ID across the affected repositories. Keep application source, tests, runtime settings and pipelines local so each application can build and run independently. Verify agent and skill discovery in the active session before relying on them.

## Example request for Copilot Chat

> Read `docs/README.md` and follow the existing-project onboarding prompt. Use the open workspace folders as the target. Trace one user action across repositories, identify missing evidence and propose the files each repository needs. Stop before making changes.
