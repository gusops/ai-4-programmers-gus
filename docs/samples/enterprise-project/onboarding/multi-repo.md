# One common repository, independent application releases

A single change may span multiple GitLab projects. Use one shared specification and link each implementation MR to it. A common checkout helps developers coordinate. An application must still build, test, deploy and run when the common checkout is absent.

## Set up a workspace

1. Decide which approved repository owns the framework. In the example, `migration-common` sits beside `migration-react`, `migration-api` and `migration-batch`. These are fictional names. This starter represents the common root only.
2. Put the [workspace template](../migration.code-workspace.example) in the common checkout as `migration.code-workspace`. Keep `common` mapped to `.` and adjust sibling paths relative to the workspace file. Use only approved working directories. Remove unused entries. Avoid machine-specific absolute paths.
3. Match the aliases in the [project registry](../project-registry.yml). Replace the example owners, roles and edges after inspecting the applications. In `dependsOn` list confirmed application dependencies. Keep unverified interfaces under open questions. Record actual Git revisions per change. The registry guides the orchestrator and does not configure Copilot or the build.
4. Open the workspace in VS Code. Start the coordination session from common. Confirm all intended folders are in scope and inspect active instructions, agent names and skills. Read each affected root's instructions explicitly. Do not assume another root's path rules were loaded. Confirm tool access and selected models using synthetic data first.
5. If a developer opens an application alone, add the approved common folder to the session or open the shared workspace. For reusable agents and skills, a reviewed [agent plugin](https://code.visualstudio.com/docs/agent-customization/agent-plugins) is another option when allowed. A plugin would require separate packaging and verification. It does not provide the latest specs or grant access to the common project. Without access, request the missing approved evidence before affected edits.

## Ownership

| Authoritative location | Owns | What other roots keep |
| --- | --- | --- |
| Common | Shared roles, skills, workflow definitions, governance references, architecture and environment matrix | Local instructions naming the workspace alias and approved reference |
| Common | `specs/baseline/<capability>/spec.md` and `specs/changes/<id>/` | Issue or MR reference, change ID and relevant case IDs |
| Contract producer or established owner | Versioned schema and compatibility history | Stable contract coordinates, version and consumer tests |
| Each application | Source, local rules, toolchain, tests, runtime configuration, deployment and CI | Common records verified references and affected revisions |

Keep the application's existing local rules. For example, the API repository can add the following paragraph to its instructions after review.

> This repository has workspace alias `api`. Locate the shared framework through the `common` workspace folder and its `project-registry.yml`. For a change, read the approved common spec at `specs/changes/<id>/spec.md` and record its revision. Read this repository's build instructions and security rules. If the shared spec is inaccessible, report the missing reference before implementing the change. Never add a dependency on the common checkout.

A workspace alias is a lookup hint. Use an authorized GitLab permalink pinned to a revision for durable cross-repository references. A relative link between sibling checkouts may fail in the GitLab web interface.

## Worked example for REQ-001

The proposed [retry spec](../specs/changes/REQ-001/spec.md) has one owner. Use the [change template](../specs/templates/change.md) to track each affected repository. These rows illustrate scope only. No MR or revision exists yet.

| Alias | Responsibility | Cases | Release condition |
| --- | --- | --- | --- |
| batch | Reconcile acknowledged items after restart | T8, T10 | Confirm compatibility with old dispatch records |
| api | Check tenant, permission and idempotent transition | T1–T7, T9 | Verify dispatch durability and previous-client compatibility |
| react | Prevent duplicate submissions and handle conflict | T11 | Enable action only when the API supports it |

Resolve dispatch ownership first. Review compatible storage and worker support before the API and UI. If the rollout stops, disable new retries and reconcile queued attempts before rolling a worker back. Keep each application's tests and rollback independent.

## Verify the setup

- Ask Discovery to resolve one alias to a Git root and revision, then trace a named case to its owning test. Mark missing evidence explicitly.
- Verify one skill activates on a matching task and stays out of an unrelated request. Check for duplicate role names and conflicting instructions.
- In an isolated checkout or CI job without common mounted, run each approved application build and tests. Review deployment manifests for sibling paths or required includes from common. Do not move or remove a developer's checkout to test isolation.
- Verify review links at the pinned revisions. Record the actual check results separately from workspace discovery.
