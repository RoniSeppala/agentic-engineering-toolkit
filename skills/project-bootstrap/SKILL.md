---
name: project-bootstrap
description: "Establish a new software repository or prepare an existing project for agent-assisted development. Skip adding ordinary features to an established repository."
---

# Project bootstrap

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify users, minimum useful outcome, supported platforms, distribution model and ownership. Inspect existing conventions before choosing a stack. Preserve existing work.
2. Propose the smallest runnable vertical slice. Keep runtime dependencies local, pin reproducible tooling where appropriate and choose one canonical command each for setup, checks and tests.
3. Document the purpose, quick start, configuration and limitations. Keep contributor workflow in CONTRIBUTING and repository-specific agent expectations in AGENTS.md. Reference shared commands instead of duplicating them.
4. Check ignore rules, secret handling, example configuration and CI permissions. Ask the owner about licensing and publication when unresolved. Do not independently publish.
5. Verify the clean-checkout path with a minimal success case and a meaningful failure case when permitted. Otherwise provide the exact checks to reproduce and distinguish scaffolding from working functionality.

## Sources

Consult upstream build-tool and CI documentation for the selected versions. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
