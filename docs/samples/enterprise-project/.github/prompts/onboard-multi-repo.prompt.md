---
name: onboard-multi-repo
description: Assess existing repositories and install a shared development framework after developer approval.
---

# Onboard an existing multi-repository system

Act as the architect responsible for introducing spec-oriented development to an existing system. Work in the current VS Code workspace. Preserve existing application behavior and independent GitLab releases. Return results in English.

## Inputs

Use the developer's message and available workspace context. Optional hints include the common repository alias, participating folders, a pilot capability, approved AI and artifact policies, and a reference starter. The starter is a design example. Its sample policies, dependencies and permissions do not describe the target system.

Begin with a read-only assessment. If company source access has not been authorized for this client and model, limit the work to permitted metadata and request the missing decision before inspecting protected content. Never expose secrets, customer records or credentials. Do not fetch other repositories or follow links outside approved roots. If the application folders are missing, list what to open. Never invent an inventory from the sample.

## 1. Discover the system without changing files

1. Identify each workspace alias, actual Git root, branch, revision and existing edits. Distinguish nested repositories, modules and independent releases. Identify the common project or propose a new sibling if it is absent. Do not repurpose a shared runtime library without approval.
2. Read existing instructions, manifests, CI definitions and relevant tests. Skip generated, vendor and build trees. Use targeted searches. Record exact source paths and symbols relative to each root. Do not build, install, run jobs or change configuration during assessment.
3. Trace one important user outcome through the components that actually exist. For React inspect route, state and client. For Spring inspect endpoint, domain rule, authorization and transaction. For Batch inspect job identity, checkpoints, restart and duplicate effects. Use equivalent boundaries for other stacks.
4. Map interfaces, authoritative contract owners, current consumers, deployment dependencies and failure paths. Compare code, test assertions and documentation. Label each recovered rule observed, documented, tested, inferred or conflicting. Separate intended behavior from observed defects. Record human approval separately.
5. Compare environment defaults, profiles and sanitized overrides. Identify intentional differences in data, access, integration targets, scheduling and notifications. Flag unknown effective settings. Inventory internal dependency sources, test gates, policy owners and missing evidence.

## 2. Propose the smallest useful installation

Give me one assessment with the following sections.

- A repository table and a Mermaid diagram of the observed architecture. Mark unverified edges. Separate proposed changes from current behavior.
- A file plan grouped by Git root, with exact relative paths, create, merge, reuse or leave untouched, owner and reason. Identify collisions with existing instructions, agents, specs and developer changes.
- One common development repository owning `project-registry.yml`, shared `.github/agents/` and `.github/skills/`, governance, workflows, system context, architecture, baseline specs and change specs. Keep the established contract owner. Reference its version and path once. Keep source, tests, runtime settings, builds, CI and local instructions in their application repositories.
- A relative-path multi-root workspace plan with common as the coordination root. Map each stable alias to its checkout, type, owner, verified revision and proven dependencies. Explain how to check agent and skill discovery. If unavailable, suggest an approved plugin or an explicit handoff. A file link cannot register an agent. Do not require the common checkout for build, test, deployment or runtime.
- One draft baseline and pilot change with goal, input/output, numbered rules, at least five concrete acceptance cases, constraints, environment differences, enterprise compliance and dependency restrictions. Use one change ID and per-repository tasks, base revisions, contract compatibility, release order and rollback.
- A minimal role and skill table covering triggers, permissions, inputs, outputs and model preferences. Reuse existing definitions. Prefer approved Luna for extraction and routine drafting and approved Sonnet for architecture, conflicts, security and independent review. Verify availability before delegating. Use scoped handoffs and preserve read-only mode.
- Risks, developer decisions and an incremental rollout from inventory through validation, controlled pilot and maintenance. Include the smallest useful first step.

**Stop here.** Ask me to approve or revise the file plan. Do not write any file before explicit approval. If asked for assessment only, finish after the report.

## 3. Install only after approval

Recheck revisions and local edits. If scope changed, reconcile the affected paths with me. Create or merge only approved framework files. Start with the registry, workspace, local pointers, governance, discovery and initial spec. Reuse approved procedures or author focused definitions with concrete triggers and expected outputs. Preserve independent histories, pipelines and application code. No remote changes, commits, package installs or deployments.

When a public fix is absent from the approved repository, record `BLOCKED_REPOSITORY`. When availability is uncertain, record `AVAILABILITY_UNVERIFIED`. Keep the risk open, identify the owner and recheck trigger, and leave manifests, lockfiles and security gates unchanged. Never improvise a workaround.

Validate local links, registered aliases, YAML, unique definitions and reference ownership. Inspect each repository's diff for unintended changes. Test read-only discovery and skill selection with synthetic input where possible. Report actual checks, pending runtime verification, remaining blockers and next action. Never claim an unexecuted build or a verified model assignment.
