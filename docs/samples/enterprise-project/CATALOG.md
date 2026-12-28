# Agent and skill catalog

These are starting preferences for a controlled pilot. [Model selection and escalation](governance/model-routing.md) explains how to bind an approved model. Procedures run in the selected agent's context. A skill name alone never changes the model.

## Agents

| Role | Model | Tools beyond read and search | Assignment |
| --- | --- | --- | --- |
| [orchestrator](.github/agents/orchestrator.agent.md) | Luna | agent | Coordinate a request across approved specialists and stop at developer decisions. |
| [discovery](.github/agents/discovery.agent.md) | Luna | None | Inventory an existing repository or trace the scope of a requested change. |
| [analyst](.github/agents/analyst.agent.md) | Sonnet | None | Recover business rules and convert requests into testable change specifications. |
| [architect](.github/agents/architect.agent.md) | Sonnet | None | Design domain boundaries, service interactions, transaction recovery and compatible API changes. |
| [react-developer](.github/agents/react-developer.agent.md) | Luna | edit execute | Implement approved React changes in the existing UI and its tests. |
| [api-developer](.github/agents/api-developer.agent.md) | Sonnet | edit execute | Implement approved Spring Boot API changes and domain behavior. |
| [batch-developer](.github/agents/batch-developer.agent.md) | Sonnet | edit execute | Implement approved Spring Batch processing and safe recovery. |
| [qa-engineer](.github/agents/qa-engineer.agent.md) | Luna | edit execute | Design independent tests, add approved test files and compare results with the baseline. |
| [security-engineer](.github/agents/security-engineer.agent.md) | Sonnet | None | Assess supplied dependency findings and review defensive controls without making changes. |
| [code-reviewer](.github/agents/code-reviewer.agent.md) | Sonnet | None | Independently review a supplied diff against the approved specification and evidence. |
| [devops-engineer](.github/agents/devops-engineer.agent.md) | Luna | edit | Review and implement approved GitLab CI or deployment configuration changes. |
| [documentation](.github/agents/documentation.agent.md) | Luna | edit | Maintain approved specifications, context, diagrams and merge request drafts. |
| [compliance](.github/agents/compliance.agent.md) | Luna | None | Check a proposed change against company restrictions, environments and approvals. |

## Skills

| Procedure | Preferred model | Trigger |
| --- | --- | --- |
| [workflow-routing](.github/skills/workflow-routing/SKILL.md) | Luna | Use when deciding which roles, approvals and checks a change requires. |
| [repository-discovery](.github/skills/repository-discovery/SKILL.md) | Luna | Use for first-time onboarding or a substantial change in repository structure. |
| [impact-analysis](.github/skills/impact-analysis/SKILL.md) | Sonnet | Use when scoping the consequences of a defect, feature, profile or contract change. |
| [business-rule-recovery](.github/skills/business-rule-recovery/SKILL.md) | Sonnet | Use when recovering requirements from existing code, tests and documentation. |
| [spec-writing](.github/skills/spec-writing/SKILL.md) | Luna | Use to draft or refine one testable specification from a request and verified facts. |
| [domain-driven-design](.github/skills/domain-driven-design/SKILL.md) | Sonnet | Use when changing a business invariant, aggregate, domain event or ownership boundary. |
| [microservices](.github/skills/microservices/SKILL.md) | Sonnet | Use when a change spans independently deployable components or proposes a new service. |
| [api-contracts](.github/skills/api-contracts/SKILL.md) | Sonnet | Use when evolving an endpoint, shared schema, event or its consumers. |
| [spring-api](.github/skills/spring-api/SKILL.md) | Sonnet | Use when implementing a Spring Boot controller, service operation or persistence change. |
| [spring-batch](.github/skills/spring-batch/SKILL.md) | Sonnet | Use when designing or changing a Spring Batch job, step or chunk. |
| [batch-recovery](.github/skills/batch-recovery/SKILL.md) | Sonnet | Use for restart, replay, partial failure or duplicate processing in a batch workflow. |
| [react-development](.github/skills/react-development/SKILL.md) | Luna | Use for a component, hook, form or API-client change within an established React pattern. |
| [test-design](.github/skills/test-design/SKILL.md) | Luna | Use when converting a feature, defect or existing behavior into independent tests. |
| [java-unit-testing](.github/skills/java-unit-testing/SKILL.md) | Luna | Use for isolated Java domain and service tests using the repository's test stack. |
| [react-unit-testing](.github/skills/react-unit-testing/SKILL.md) | Luna | Use for component and hook behavior tests covering UI states and user actions. |
| [integration-testing](.github/skills/integration-testing/SKILL.md) | Sonnet | Use to verify persistence, client contracts or job recovery beyond unit tests. |
| [enterprise-compliance](.github/skills/enterprise-compliance/SKILL.md) | Luna | Use when onboarding a customer or evaluating a change against enterprise rules. |
| [environment-management](.github/skills/environment-management/SKILL.md) | Luna | Use when comparing environment-specific settings or changing an application profile. |
| [cve-triage](.github/skills/cve-triage/SKILL.md) | Sonnet | Use when a supplied advisory or scanner report flags a resolved dependency. |
| [dependency-availability](.github/skills/dependency-availability/SKILL.md) | Luna | Use before selecting a new or patched dependency from restricted artifact registries. |
| [java-cve-remediation](.github/skills/java-cve-remediation/SKILL.md) | Sonnet | Use to plan or apply an approved Java dependency fix after triage. |
| [npm-cve-remediation](.github/skills/npm-cve-remediation/SKILL.md) | Sonnet | Use for an approved frontend dependency fix following registry verification. |
| [authorization-review](.github/skills/authorization-review/SKILL.md) | Sonnet | Use for changes involving identity, permissions, tenancy or environment access. |
| [code-review](.github/skills/code-review/SKILL.md) | Sonnet | Use to independently review a supplied diff against requirements and related callers. |
| [gitlab-ci](.github/skills/gitlab-ci/SKILL.md) | Luna | Use for GitLab pipeline changes, failing jobs or component-specific checks. |
| [context-refresh](.github/skills/context-refresh/SKILL.md) | Luna | Use after an accepted change or when repository context appears stale. |
| [merge-request](.github/skills/merge-request/SKILL.md) | Luna | Use when drafting a GitLab merge request summary for human review. |
