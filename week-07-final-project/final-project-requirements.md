# Week 7 — Final project requirements

[Project overview](https://springboardedu.instructure.com/courses/333/modules/items/32256) · [Week 7 module](module.md) · [Submit in Canvas](https://springboardedu.instructure.com/courses/333/modules/items/32260)

**Due December 28, 2026 at 12:59 a.m.** · 100 points

Choose **one** option. Focus on one real engineering problem or workflow. Show who benefits, what AI contributes, and how users can tell whether to trust the result.

| Option | What you demonstrate | What you submit |
| --- | --- | --- |
| 2. Proposal (current plan) | Architecture, product design, and implementation planning | Public GitHub or Bitbucket repository with the proposal in `README.md` |
| 1. Working application | Implementation and testing | GitHub or Bitbucket repository with the full application and README, plus a separate hosted demo link |

## Requirements comparison

### Shared tasks

- Define one real problem, who faces it, and which workflow would improve.
- Choose at least one course AI capability and explain its value.
- Show how users provide inputs, interpret outputs, and act on results.
- Address reliability, failure cases, and limitations. Identify where human review can help.
- Explain the solution in a clear README, verify reviewer access, and submit the GitHub or Bitbucket repository link through Canvas.

### Tasks specific to each option

| Area | Option 1 only — Working application | Option 2 only — Technical proposal |
| --- | --- | --- |
| Scope | Deliver a functional application and its complete source code. | Design a web application. No working prototype is required. |
| Development | Use Cursor or an equivalent coding assistant and review the generated code. | Document the proposed architecture, data flow, tools, models, services, and integrations. Justify each AI feature. |
| Evidence | Demonstrate the AI features in action in a hosted video under three minutes. | Include one or two sample prompts with expected responses and any formatting rules in the memo. |
| Evaluation | Run reliability tests and add checks or monitoring as needed. | Specify how to measure success, incorporate feedback, and track performance, errors, and usage over time. |
| Documentation | Provide setup and usage instructions so reviewers can run the app. | Write a structured technical memo covering privacy, security, trade-offs, mitigations, and future work. |
| Submission | Include a separate demo link. | Publish the proposal as `README.md` in an explicitly **public** repository. Submit the repository link alone. |

The table highlights what each option explicitly asks you to deliver. For example, a working app can include an architecture diagram, but Option 1 does not require a separate architecture plan. Only Option 2 explicitly requires a public repository.

## [Option 2 — Comprehensive AI project proposal](https://springboardedu.instructure.com/courses/333/modules/items/32258)

Write a technical memo in `README.md` that gives another engineer enough detail to implement the proposed web application. No prototype or demo is required.

### Step 1 — Project overview

- [ ] Describe the proposed web application, its purpose, and the scope of the first version.
- [ ] Identify the target users and explain why the problem or opportunity matters to them.

### Step 2 — Use case and workflow

- [ ] Describe the current user or business workflow and identify the step AI would improve or automate.
- [ ] **Features and user flow.** Walk through a realistic task from the user’s first input to how they interpret and act on the result.

### Step 3 — AI features

- [ ] Choose at least one course capability. Briefly describe each selected feature and explain why it fits the use case.

Options include prompt engineering, structured outputs, retrieval-augmented generation (RAG) with vector databases, evaluation frameworks, and observability tools.

### Step 4 — Technical approach

- [ ] **Data and integrations.** Identify the data sources, inputs, models, tools, frameworks, and external services the application needs.
- [ ] **Architecture and implementation.** Explain how components exchange data and how you would build the workflow.

### Step 5 — Example prompts and expected outputs

- [ ] **Expected behavior.** Pair one or two example prompts with expected responses. Include any schema or formatting rules.

### Step 6 — Evaluation strategy

- [ ] Explain how you would measure effectiveness. Identify test cases, evaluation methods, and success metrics.
- [ ] Describe how user feedback or expert review would guide improvements.

### Step 7 — Observability plan

- [ ] **Observability.** Describe how you would track performance, failures, and usage over time.

### Additional README criteria from the project overview

- [ ] **Risks and mitigations.** Address reliability, security, privacy, and trade-offs. Explain what happens when inputs are incomplete or AI output is wrong, including when a human should intervene.
- [ ] **Limitations and future work.** Explain what the first version leaves out and how you could expand it.

### Step 8 — Publish and submit

- [ ] Publish the completed memo as `README.md` in a **public GitHub or Bitbucket repository**. Verify that the README is readable without signing in.
- [ ] Open the [Week 7 Final Project Submission page](https://springboardedu.instructure.com/courses/333/modules/items/32260), click **Submit Assignment**, and provide the direct repository link and any required supporting materials.

## [Option 1 — Working AI-powered application](https://springboardedu.instructure.com/courses/333/modules/items/32257)

### Step 1 — Define the scope

- [ ] Choose one real-world problem and identify the specific workflow AI will improve.
- [ ] Make the purpose, required inputs, and meaning of the output clear to users.

### Step 2 — Select AI features

- [ ] Choose at least one course capability. Combine features only if the scope stays manageable.

Options include prompt engineering, structured outputs, retrieval-augmented generation (RAG) with vector databases, evaluation techniques, and observability and monitoring.

### Step 3 — Build with Cursor and AI Composer or an equivalent assistant

- [ ] Use the assistant to generate boilerplate and iterate on features until the application works end to end.
- [ ] Review and refine generated code for correctness and alignment with the project goals.

### Step 4 — Test and validate

- [ ] Test each AI feature for reliability, including failure cases. Add evaluations or monitoring as needed to track performance and debug problems.
- [ ] Add validation, guardrails, fallbacks, or human review where appropriate.

### Step 5 — Prepare the repository and demo

- [ ] Publish the full codebase on GitHub or Bitbucket. Document the problem, solution, AI behavior, setup, usage, limitations, and possible improvements in the README.
- [ ] Record a demo **under three minutes** showing the purpose, AI features in action, and what makes the app distinctive. Host it on YouTube, Vimeo, Loom, or a similar service.

### Step 6 — Submit both links

- [ ] Submit the repository and hosted demo links together in Canvas.

## Final submission checklist — AI for Programmers

Choose one option and verify its deliverables before submitting.

| Option | What the reviewer should find | Links to submit |
| --- | --- | --- |
| 1. Working application | A functional app, complete codebase, and README covering the problem, solution, AI features, setup, and limitations. The demo shows the app’s purpose, AI in action, and distinctive features. | GitHub or Bitbucket repository **and** hosted demo |
| 2. Project proposal | A structured `README.md` covering the problem, users, solution, features, technical approach, AI capabilities, sample prompts and expected outputs, evaluation, observability, risks, and limitations. | Public GitHub or Bitbucket repository only |

**Option 1 demo length.** The submission page allows up to three minutes. The detailed Option 1 instructions say under three minutes, so aim for less than 3:00 to meet both.

- [ ] Review the repository and README from a new reader’s perspective. Can they explain what you built or planned, why it matters, and how it applies course skills?
- [ ] Verify that the reviewer can open the repository and any demo link.
- [ ] On the [Final Project Submission page](https://springboardedu.instructure.com/courses/333/modules/items/32260), click **Submit Assignment** and provide the direct GitHub or Bitbucket repository URL. Include the hosted demo URL for Option 1.
