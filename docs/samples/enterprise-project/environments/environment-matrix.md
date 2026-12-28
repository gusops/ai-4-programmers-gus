# Environment matrix

These are requirements for a fictional deployment. All exercises in this starter use synthetic data offline. No row authorizes an agent to access an environment.

| Capability | dev | test | prod |
| --- | --- | --- | --- |
| Records | Synthetic | Masked or synthetic | Authorized production only |
| Identity | Development issuer | Test SSO | Production SSO |
| Migration adapter | Simulated | Sandbox | Live with deployment authorization |
| Notifications | Captured locally | Allowlist only | Authorized recipients |
| Batch schedule | Manual | Controlled test schedule | Protected scheduler |
| Diagnostics | Sanitized debug | Sanitized info | Restricted, sanitized |
| Retry authorization | Required | Required | Required |

## Spring profile example

The [profile fixtures](profiles/) show the shared defaults and intentional overrides for API and worker. Copy only relevant settings into a service after implementing typed binding, validation and adapter selection. These files are examples outside the runtime classpath.

Require exactly one deployment profile. Other orthogonal profiles may coexist. Fail startup if deployment identity is missing or inconsistent with effective mode. Reject live targets outside prod and unapproved identities everywhere. Check effective values after all external overrides. Even a valid prod profile needs protected credentials, network controls and server authorization.

For React, expose only a public API base path and display capabilities through the deployment's approved runtime configuration. A disabled button does not prevent a direct request. A rollout flag cannot grant permission to migrate.

## Negative checks

- Neither deployment profile nor explicit enablement may default to live execution.
- A test deployment overriding the mode to live must fail validation before opening a connection.
- A test notification outside the allowlist must never leave the service.
- A prod-shaped test uses fake adapters. Verify the server rejects an unauthorized retry even when the UI flag is enabled.
