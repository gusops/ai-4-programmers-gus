# Copilot starter for a GitLab project

Use this folder as a standalone VS Code workspace. It contains a reusable set of 13 agent roles and 27 skills, plus a fictional migration system for practicing spec-oriented development. The React, Spring API and Spring Batch components are design examples. There is no application build or deployment.

[Catalog](CATALOG.md) · [Workflow selection](workflows/README.md) · [Pilot runbook](onboarding/pilots.md) · [Model preferences](governance/model-routing.md)

## Start with a prompt

Open the intended workspace in VS Code. Attach one prompt to Copilot Chat and ask it to follow the attached instructions, or paste the Markdown body below the YAML header. Add your brief. Neither prompt requires the custom agents to be installed. Both pause for review before writing files. Use a session with appropriate editing tools for the approved second step.

| Prompt | Example brief |
| --- | --- |
| [onboard-multi-repo.prompt.md](.github/prompts/onboard-multi-repo.prompt.md) | “Assess the common, react, api and batch workspace folders. Trace how a failed request is retried. Return the file plan per repository and stop.” |
| [create-project.prompt.md](.github/prompts/create-project.prompt.md) | “Create a command-line tool that validates a CSV file and reports invalid rows. Use Java 21 and Maven, no network, database or UI. Propose the smallest testable layout first.” |

For a multi-service example, try “Design a migration tracker with a React UI, a Spring API and a restartable batch worker. The teams release separately. Reuse our common repository.” Supply real constraints and authorized artifact sources for your project.

VS Code's [prompt file documentation](https://code.visualstudio.com/docs/agent-customization/prompt-files) describes which sessions support slash commands. For the Copilot harness use the attachment or paste method above. Review the plan and reply with the approved paths and scope in the same conversation.

## Coordinate multiple repositories

Treat this directory as the common development repository. Follow the [multi-repository guide](onboarding/multi-repo.md) to adapt the [registry](project-registry.yml) and [workspace template](migration.code-workspace.example). Maintain shared specs, agents and skills once. Each application retains its own instructions, source, CI and deployment. The synthetic exercises below work without any sibling repositories.

## Try two read-only exercises

1. Open **this directory** using File → Open Folder. Choose the Copilot session in VS Code. Check Chat: Open Customizations for the roles and skills. If the parent course project also appears, isolate the starter in a standalone workspace and confirm active instructions.
2. Check your approved model selection. Try the Security Engineer with this request.

> Assess the fictional SEC-001 evidence offline. Return status, owner, outstanding risk and next permitted action. Make no edits and do not access any registry.

Expect `BLOCKED_REPOSITORY`. Ask what changes if the inventory is inaccessible. Expect `AVAILABILITY_UNVERIFIED`. Neither result permits an upgrade.

3. Select the Orchestrator and try a planning request.

> Plan REQ-001 against the supplied baseline. Use only read-only roles. Identify affected contracts, unresolved decisions and tests. Do not implement, edit files or run commands.

Expect a decision about durable dispatch, a recovery test for an acknowledged effect and a check for repeated requests. Verify that no files changed. If delegation is unavailable, use the same brief with the individual roles.

## Verify the starter offline

Use Python 3.10+ with PyYAML 6 available through your approved environment. From this directory run the following commands.

```shell
python tools/check_starter.py
python -m unittest discover -s tools -p "test_*.py"
```

The checks parse YAML and frontmatter, resolve local links, check the catalog and exercise synthetic environment and dependency decisions. They do not run Copilot, connect to GitLab, scan real dependencies or enforce production policy.

## Optional export to a separate framework

For another team starting its own common repository, create a reviewed archive outside this repository. Skip this step for applications already using the same common project. With no role names the export includes every role. For a smaller pilot supply the desired roles. Each agent's linked skills are included automatically.

```shell
python tools/export_roles.py ../pilot-roles.zip discovery analyst architect compliance
```

Inspect the archive and merge selected files into a branch in the new common repository. The exporter writes a new ZIP only and refuses to replace an existing file. It excludes customer policy, prompts, examples, instructions, model bindings, CI and application code. Check for collisions with pre-existing role or skill names. The ZIP is a snapshot and is not an installable agent plugin.

| Reuse | Adapt locally |
| --- | --- |
| `.github/agents/` and `.github/skills/` | Confirm tools, model IDs and permission scope. Provide local governance and routing instructions. |
| [Change template](specs/templates/change.md) | Use the project's issue IDs and evidence conventions. |
| [Path rules](.github/instructions/) | Adjust `applyTo` paths if the UI, API or batch job has its own repository. |
| [Project instructions](.github/copilot-instructions.md) | Merge with existing instructions, replacing all sample links and limits with reviewed local policy. |
| [Workflow table](workflows/README.md) | Document equivalent local roles, approval owners, permitted commands and escalation paths. |

Before using company source, replace the fictional policy, confirm data handling and gather the organization's actual approvals. Keep the existing project CI and add only reviewed checks. [CI example](ci/README.md).
