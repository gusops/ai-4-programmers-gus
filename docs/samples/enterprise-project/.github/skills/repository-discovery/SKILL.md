---
name: repository-discovery
description: Use for first-time onboarding or a substantial change in repository structure.
---

# Repository discovery

Use for first-time onboarding or a substantial change in repository structure.

## Steps

1. Map workspace aliases to Git roots and revisions. Check the shared registry when present. Read local instructions, tracked manifests, entry points and CI definitions. Exclude generated code, caches, secret files and vendor trees.
2. Follow one capability through the components that exist. Record interfaces, contract owners and source paths relative to each root. Capture build and test commands without running them in read-only mode.
3. Cross-check the inventory with one real caller and one test. Mark components discovered only in docs as unverified.

## Return

A revision-stamped inventory of module paths, responsibilities, commands, integration boundaries and gaps.
