# Model selection for the pilot

Use [the catalog](../CATALOG.md) for each agent and skill. Luna means GPT-6 Luna. Sonnet means Claude Sonnet 5.6. These are workload preferences subject to company approval and actual availability. Do not paste proprietary material into a consumer account.

## Binding in VS Code

1. Before sending code, confirm the model, provider, client and data class with the enterprise owner. The example policy covers synthetic exercises only.
2. In the Copilot session select the approved model explicitly. This portable starter omits machine-specific model IDs. To bind an agent in a project copy, insert the runtime ID offered by editor completion in the agent's YAML header. For a restricted selection, use the following pattern after replacing the placeholder.

```yaml
model: ["<approved runtime ID from this Copilot session>"]
model-policy: required
```

3. Verify a direct invocation and a delegation using synthetic data. Inspect the actual model and tools in the session. If selection cannot be confirmed, use explicit separate sessions or pause restricted work. Do not assume automatic routing, skill-based switching or a silent fallback.
4. Delegate only when isolation or a different capability is useful. Send the task ID, relevant paths, uncertainty, evidence and expected output. Keep the rest of the transcript out of the brief.

## Select by task

Luna handles inventories, drafts, routine UI and unit tests. For an approved mechanical API edit a developer may select Luna after checking the task scope. Use Sonnet for cross-service effects, ambiguous rules, domain and transaction decisions, concurrency, authorization, production data, CVE compatibility and independent technical review. A conflicting policy goes to a person. A missing artifact goes to its owner. Neither warrants more model retries.

If the first correction fails, classify the blocker before continuing. Reuse deterministic build output and diffs. An 80% Luna token share is an experiment for inventory-heavy work, never a quota. Measure credits per accepted change, latency, missed rules, rework and policy compliance.

## Cost example

At the December 2026 Copilot reference rates per million standard uncached tokens, Luna costs $0.10 input and $0.50 output. Sonnet costs $2 input and $10 output. A million input and 100,000 output tokens cost $3.00 on Sonnet, or $0.72 at an 80/20 Luna/Sonnet split of each token type. This illustration excludes cache charges, retries, extra delegation, plan terms and longer contexts. Recalculate before budgeting.

[Copilot pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) · [Agent fields and runtime selection](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [Skill locations](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
