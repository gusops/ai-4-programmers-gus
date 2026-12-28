# Developer-supervised workflows

Read the policy, mode and approved scope first. Only assign workers needed for this request. A developer may perform any step manually. Route decisions and checks independently of model selection.

| Request | Sequence | Finish or pause |
| --- | --- | --- |
| [Onboard existing repositories](../.github/prompts/onboard-multi-repo.prompt.md) | Compliance → Discovery → Architect → Analyst → QA | Review file ownership and scope before installation. Verify one capability against the [pilot plan](../onboarding/pilots.md). |
| [Start a project](../.github/prompts/create-project.prompt.md) | Developer brief → Analyst → Architect → developer approval → applicable implementers → QA | Select the smallest justified structure. Verify one end-to-end capability. |
| Feature | Discovery → Analyst → Architect → applicable developers → QA → Reviewer | Approve behavior and design before edits. Test old and new consumers. |
| Defect | Reproduce → locate cause → owning developer → QA → Reviewer | Show failing and passing evidence for the same case, or state what prevented reproduction. |
| Refactor | Discovery → characterization tests → scoped edit → compare outcomes | Pause on any changed public behavior. |
| Dependency finding | Security → Compliance → owner if permitted → QA → Security | Follow the [status table](../governance/policies/dependencies.md). No edit while blocked. |
| Environment | Discovery → Compliance → service owner → QA | Compare effective settings and negative startup cases for all deployments. |
| CI failure | DevOps → affected owner → Reviewer | Reproduce with sanitized logs. Preserve protected checks. |
| Documentation | Discovery → Documentation → owner | Verify source references and stale claims. |
| MR review | Reviewer → Security or Compliance when relevant | Return findings only. No approval or publication. |

After acceptance, refresh only affected baselines and context. Never mark a proposal as deployed. A new repository, contract change or security-sensitive path requires another impact assessment.

## Handoff format

```yaml
change: REQ-001
specOwner: common
specRevision: null
affectedRepositories: [react, api, batch]
mode: plan
status: needs-decision
scope: [retry]
evidence: [specs/changes/REQ-001/spec.md]
openQuestions: [Who owns the durable enqueue operation?]
nextRole: architect
allowedWrites: []
```

Use one task brief per owner. If delegation is unavailable, paste the scoped brief into the chosen approved agent session. Do not forward secrets or the entire chat.
