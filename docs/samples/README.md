# Agentic spec-oriented development for existing applications

**Design proposal · December 2026 · React, Spring Boot and Spring Batch on GitLab**

Start with one business capability that crosses a real boundary, such as retrying a failed migration. First establish what the system does today. Ask a developer to confirm what it should do. Use those decisions to scope implementation, tests and review. Expand to other capabilities as changes reach them.

[Open the Copilot starter](enterprise-project/README.md) · [Agent and skill catalog](enterprise-project/CATALOG.md) · [Pilot cases](enterprise-project/onboarding/pilots.md)

## Choose a starting point

| Situation | Prompt | First decision |
| --- | --- | --- |
| Existing applications in separate Git repositories | [Onboard a multi-repository system](enterprise-project/.github/prompts/onboard-multi-repo.prompt.md) | Review the architecture and proposed files per repository before installation. |
| New product or service | [Create a project](enterprise-project/.github/prompts/create-project.prompt.md) | Confirm the goal, stack, repository layout and first working capability before scaffolding. |

Both prompts can be used before the custom agents are installed. See the [starter instructions](enterprise-project/README.md) for usage.

## 1. Objectives and scope

This framework serves teams maintaining existing applications, including independently released repositories. It supports a developer working in VS Code with GitHub Copilot and a GitLab merge request (MR) as the delivery record. A developer owns scope and technical decisions. The organization's designated authority owns policy exceptions and risk acceptance.

Two course guides supply the method. [W201](../W201_spec-writing-guide.md) separates the goal, inputs and outputs, rules, concrete test cases and constraints. [W202](../W202_skills-and-persistent-context-guide.md) separates persistent project knowledge from reusable procedures. This proposal adds governance, model selection and evidence from repeatable checks.

## 2. What belongs where

| Decision | Owner and location | Lifetime |
| --- | --- | --- |
| What may leave the company and which tools are permitted? | Company policy owners, `governance/` | Until a policy revision |
| What varies across deployments? | Service owners, environment matrix and actual application configuration | Per deployment configuration |
| Which conventions always apply? | Maintainers, `.github/copilot-instructions.md` and path-specific instructions | Per repository |
| Who performs each kind of work? | Agent definitions under `.github/agents/` | Reusable |
| How is a recurring task performed? | One `SKILL.md` per procedure | Reusable |
| What is known about this system? | Source-referenced `context/` and architecture decisions | Refresh on relevant changes |
| What behavior is intended? | Approved capability baseline and per-change specification | Versioned |
| How does work move between roles? | Orchestrator and `workflows/` | Per request |

The orchestrator routes work. A skill supplies a procedure. Runtime configuration determines application behavior. Repository permissions, artifact managers, infrastructure and GitLab checks enforce restrictions. Markdown alone cannot enforce a security boundary.

## 3. Repository layout and portability

Use [enterprise-project](enterprise-project/) as a stand-in for a development-only common repository. Maintain each shared agent, skill, specification and workflow once in common. Keep local conventions, runtime settings, source, tests and GitLab pipelines with their applications. Each application must build, test, deploy and run independently of the common checkout. Keep authoritative contracts with their established owners.

The [multi-repository guide](enterprise-project/onboarding/multi-repo.md) maps separate checkouts to workspace aliases and explains how to verify discovery. A [project registry](enterprise-project/project-registry.yml) records component ownership and dependencies. A workspace link alone does not load customizations. Use an approved distribution mechanism only when the team needs separate access to reusable roles.

For a new project, start with the smallest structure that can deliver the first user outcome. Prefer a standalone project when one team can build and release it as a unit. Consider a modular monorepo when components change together. Choose separate repositories when independent releases, access boundaries or ownership justify them. Reuse an established common repository if available.

For a cross-repository change, use one requirement ID. Record the repository, base revision, impacted contract version, compatibility window and linked MR per component. Verify the old UI against the new API before releasing the UI. If the API and worker share messages, repeat the same check for the previous worker. Record release order and rollback boundaries. Keep each MR independently reviewable.

## 4. Enterprise governance

Before opening proprietary source to a model, confirm the allowed provider, client, data classification, retention rules, approved tools and permitted repositories. Record the policy owner and revision. Never copy confidential policy text to this teaching project.

Use required, prohibited, approval-required, preferred and optional to describe rules. Record missing evidence as unknown. A preference cannot authorize an exception. If rules conflict, identify the owner and pause the affected action. Continue unrelated permitted work. Log approved exceptions with scope, approver, reference and expiry. Recheck on expiry.

## 5. Environment behavior

Keep defaults safe and document only intentional differences in the [environment matrix](enterprise-project/environments/environment-matrix.md). Confirm effective settings, including profile, command line, deployment overrides and secret bindings. Inspect names and sanitized values only. Reject unsafe combinations at startup. Use typed Spring configuration and separate adapters for simulated, sandbox and live operations where responsibilities differ.

Keep release flags separate from environment restrictions. React can display available actions, but server authorization determines access. Test production configuration with synthetic inputs and isolated adapters, without connecting to live systems. A passing development test provides no evidence about production wiring.

## 6. Adoption lifecycle

Complete the first pass for one capability. Progress to the next phase when the exit evidence is sufficient. An owner records gaps and defers unrelated modules. No application edits in phases 0–5. Phase 6 may introduce separately reviewed characterization tests.

| Phase | Owner and model | Work and exit evidence |
| --- | --- | --- |
| 0. Enterprise assessment | Compliance, Luna with Sonnet for conflicts | Human verifies AI use before source access. Record permitted tools, data, artifact sources, approvals and escalation process. |
| 1. Framework installation | Orchestrator, Luna | Install a minimal role set in a clean branch. Verify skill discovery, tool restrictions and selected models against synthetic inputs. No runtime diff. |
| 2. Repository discovery | Discovery, Luna | Inventory UI routes, clients, endpoints, integrations, profiles, persistence, jobs, steps, build commands and test frameworks. Cite paths and revision. Verify a sample of each inventory. |
| 3. Architecture reconstruction | Architect, Sonnet | Trace one interaction across modules. Document ownership, data flow, transactions, identity, failure paths and release boundaries. Maintainer confirms the diagram. Keep proposed redesigns separate. |
| 4. Business rule recovery | Analyst, Sonnet with Luna extraction | Compare code, tests, tickets and documentation. Identify contradictions and ask the domain owner to decide any material ambiguity. |
| 5. Baseline specifications | Analyst, Luna draft and Sonnet review | Write a baseline for the pilot capability. Link rules to examples and environment constraints. Record the approving stakeholder or keep draft status. |
| 6. Baseline validation | QA, Luna with Sonnet for discrepancies | Run allowed builds, tests and scans on the unchanged revision. Record pre-existing failures and coverage gaps. Add characterization tests where justified. |
| 7. Controlled pilot | Developer and Orchestrator | Run the [five pilot scenarios](enterprise-project/onboarding/pilots.md) on branches. Review diffs, evidence, policy handling, model cost and corrections. Pause on unintended changes. |
| 8. Operational adoption | Maintainers | Enable validated workflows gradually. Assign owners, protect critical checks, exercise rollback and train a second developer to reproduce a change. |
| 9. Continuous maintenance | Documentation and module owners | Update only affected context and approved baselines with each accepted change. Revisit discovery after major migrations, changes in ownership or repeated mismatches. |

If the pilot fails, disable the affected workflow, preserve findings and continue the existing manual review process. Revert only the framework changes through a reviewed MR if needed. Keep unrelated work intact.

## 7. Agents and permissions

The [catalog](enterprise-project/CATALOG.md) defines 13 roles. Start onboarding with Discovery, Analyst, Architect and Compliance. Add implementation roles only for affected components. A reviewer reports findings without editing the reviewed code. An implementer may run approved local tests. Separate code generation, verification and approval. Limit write access through workspace and platform controls.

## 8. Skills

Each skill defines a trigger, concrete steps and an expected result. Keep technology versions, customer names and private endpoints outside reusable procedures. Add a skill when the same decision recurs across tasks. Test a positive prompt and a similar negative prompt. Retire redundant skills. Keep large examples as linked references.

## 9. Specifications and evidence

Store a current capability in `specs/baseline/` and each change under `specs/changes/<id>/`. Use the [template](enterprise-project/specs/templates/change.md). For a small fix one file is sufficient. For cross-service changes split impact, design, tasks and validation into linked files. Preserve the prior baseline until the accepted implementation and evidence agree.

Distinguish observed, documented, tested and inferred claims. Mark conflicts explicitly. Approval is a separate human decision. A test that reproduces a bug describes current behavior and must never silently turn the bug into a requirement.

## 10. Model selection and cost

Start with GPT-6 Luna for extraction, orchestration, routine code and documentation. Use Claude Sonnet 5.6 for domain decisions, ambiguous requirements, transactions, authorization, complex defects and independent technical review. See the [routing plan](enterprise-project/governance/model-routing.md). Treat these as pilot hypotheses. Verify model access and actual delegation in each customer workspace.

Use inventories from local tools, short source references and scoped diffs. Measure credits per accepted task, rework and missed requirements. Compare similar tasks at comparable quality. If lowering model cost increases rework, revise the assignment. Do not route sensitive material to a substitute model without authorization.

## 11. Development lifecycle

```mermaid
flowchart TD
  A["Request and policy check"] --> B["Inspect affected code and baseline"]
  B --> C["Draft spec and impact analysis"]
  C --> D{"Scope and design approved?"}
  D -->|Revise| C
  D -->|Yes| E["Implement affected components"]
  E --> F["Run tests and relevant scans"]
  F --> G{"Independent review"}
  G -->|Defect| E
  G -->|Blocked| H["Record evidence and owner"]
  G -->|Ready| I["Developer reviews MR and CI results"]
  I --> J["Refresh approved baseline and context"]
```

Use the [workflow table](enterprise-project/workflows/README.md) to select a short path for bug fixes, refactoring, security, environment changes and documentation. Stop on a material blocker at any step. Do not rerun the full agent chain after a local correction.

## 12. Dependency security

Distinguish publication, internal availability, company approval and compatibility. A published fix absent from an approved repository produces `BLOCKED_REPOSITORY`. An inaccessible repository produces `AVAILABILITY_UNVERIFIED`. Keep the finding open and follow the escalation deadline. Never bypass the repository, force a version, disable a check, suppress a finding or improvise a substitute. See the [blocked example](enterprise-project/specs/changes/SEC-001/spec.md).

## 13. Quality assurance

Map acceptance cases to automated tests or explicit manual evidence. Cover React behavior and accessibility, API authorization and transaction boundaries, and Spring Batch recovery after partial work. Test both allowed and forbidden environment combinations. Track failed, passed, blocked and unrun tests separately. Compare failures with the unchanged baseline.

## 14. GitLab delivery

For each affected module run the repository's approved build, static checks and unit tests. Add integration and contract checks on shared interfaces. Scan resolved artifacts and lockfiles through authorized services. Use protected CI settings, isolated runners and required MR checks for enforcement. A failed or missing required scan cannot be represented as a pass. Deployment credentials stay outside the agent workspace. The [CI example](enterprise-project/ci/README.md) covers the starter only.

## 15. Keeping knowledge current

Record the last verified revision and source paths with each context entry. A changed source triggers targeted inspection. A mismatch triggers review of the associated baseline. Review shared agents and skills like production code, version updates and retest the pilot cases before rolling out changes to multiple projects.

## 16. Reference implementation

The [starter](enterprise-project/README.md) demonstrates the planning and review workflow for a fictional content migration system. React requests a retry, Spring API authorizes the transition and Spring Batch resumes eligible items. Compare the proposed retry with the blocked dependency case. Both are exercises. No customer source, operational approvals, live application or real scan results are included.
