---
name: dependency-evaluation
description: "Compare, introduce, replace or upgrade software dependencies where compatibility, support, cost, licensing or supply-chain risk affects the decision. Skip ordinary API usage."
---

# Dependency evaluation

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the required capability and supported runtimes. Check whether an existing package or standard library already covers it. Compare alternatives on the same workload.
2. Check the precise release, package identity, upstream ownership, maintenance, security advisories, declared licence, platform builds and transitive additions. Flag licensing uncertainty for human review.
3. Separate build, development and runtime dependencies. Consider installation scripts, optional extras, dependency resolution, deployment size and upgrade burden. Avoid treating downloads or star counts as proof of fitness.
4. For upgrades, identify behaviour changes and data format migrations. Propose a focused test, lockfile review and a reversible adoption sequence. Distinguish reverting code from restoring converted data.
5. Recommend one option and name the requirement that could change the choice. Avoid adding dependencies solely for convenience.

## Sources

Prefer upstream manifests, registries, release notes, [OSV](https://osv.dev/) and licence texts. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
