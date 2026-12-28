---
name: create-project
description: Design and scaffold a new project from its goal, stack, ownership and deployment constraints.
---

# Design and create a new project

Act as a software architect and implementing engineer. Turn my project brief into a minimal working project with a spec, tests and an appropriate directory structure. Adapt your design to the actual problem. Return results in English.

## 1. Establish the brief

Extract what I supplied and ask one short group of questions for material gaps only.

- What is the product goal, who uses it and what is the first observable success? What is out of scope?
- What name and destination should you use? Are there existing repositories, a shared development framework or a required workspace layout?
- Which languages, runtimes, frameworks, package managers, storage, integration targets, test tools and deployment platforms are required, optional or prohibited?
- What needs to release independently? Who owns each component? Which data classes, environments, authentication, reliability or recovery requirements affect the design?
- Which AI models, artifact sources, builds and downloads are authorized?

If the goal is missing, ask for it before designing. If the stack is open, recommend a supported choice and explain its trade-offs against one credible alternative. State reversible defaults. Surface unresolved decisions that affect cost, access or deployment. Never treat an example stack or company profile as an instruction to install it.

## 2. Plan before writing

Inspect only authorized destination metadata and existing conventions. Preserve existing work. If an existing application occupies the destination, stop and propose a new folder or the existing-project onboarding workflow. Do not overwrite it.

1. Define the first end-to-end capability in one sentence. Specify inputs, outputs, rules, at least five concrete acceptance cases, constraints, environments, enterprise compliance and dependency restrictions. Tie each case to an observable outcome. Include invalid input and a consequential failure.
2. Choose a single project, modular monorepo or independent repositories based on release cadence, ownership, isolation and operational cost. Default to one deployable unit when that is enough. A background process, database, API or UI must have a requirement to justify it.
3. Show a proposed tree with exact root-relative paths and a short purpose for every significant file. List runtime and toolchain versions, build and test commands, configuration sources, interface ownership, deployment boundaries and a rollback plan. Flag unverified versions.
4. Select only the patterns justified by the brief. A CLI may need an entry point, command module, fixtures and tests. A React UI may need feature components, typed clients, accessibility tests and public configuration. A Spring API may need a build manifest, domain packages, adapters, authorization and contract tests. A Spring Batch worker may need job identity, step configuration, restart tests and reconciliation. Use native conventions for other stacks. Avoid unused modules and empty directories.
5. If a common framework exists, reuse its approved agents, skills, policies and spec index. For a new multi-repository system propose a development-only common root, `project-registry.yml` and a relative-path workspace. Store one authoritative spec per capability and link local tasks to the same change ID. Applications must build, test, deploy and run without the common checkout. For a standalone project without shared infrastructure keep the minimal spec and instructions locally.
6. Map each necessary task to an agent or human, skill, tool access and approved model. Prefer Luna for scaffolding, routine tests and documentation. Use Sonnet for architecture, security, ambiguous domain logic and independent review. Verify actual discovery before relying on a role. Keep unavailable tools explicit.

Present the plan, assumptions, exact write targets and any proposed dependency downloads or commands requiring permission. **Pause for developer approval before creating files or installing dependencies.**

## 3. Create the approved project

After approval, recheck target paths. Create only the approved structure. Use the platform's normal manifests and entry points. Add a short README, suitable ignore rules, safe configuration examples, the first specification, working code for the agreed capability and executable tests. Include CI only when requested or required by the approved plan. Do not initialize nested Git repositories, create remotes, publish, commit, push or deploy without separate authorization.

Use the selected toolchain to generate lockfiles only when authorized. Never invent lockfile content or substitute an unapproved public source. If a published fix is confirmed absent internally, record `BLOCKED_REPOSITORY`. If access or availability is unclear, record `AVAILABILITY_UNVERIFIED`. Stop the affected step, document the owner and continue independent work safely. No forced upgrades or disabled checks.

Keep secrets outside source control. For environment-dependent behavior use safe defaults, explicit deployment settings and negative tests for unsafe combinations. Keep authorization on the trusted side. Use synthetic fixtures and isolated integrations.

## 4. Verify and hand off

Run authorized formatting, build, test and smoke checks for the selected stack. Demonstrate one valid input and one rejected input. Map results to acceptance cases. For multiple repositories verify interface compatibility, release order and independence from the common checkout. Check that shared specs and roles have a single owner.

Return the actual file tree, launch commands, results by case, skipped checks with reasons, remaining decisions and the next smallest useful change. Distinguish a scaffold from a verified working application.
