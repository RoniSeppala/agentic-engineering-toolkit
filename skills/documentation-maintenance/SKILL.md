---
name: documentation-maintenance
description: "Write, reconcile or audit technical documentation, runbooks and setup instructions against implementation. Activate for material behaviour changes affecting users. Skip unrelated wording edits."
---

# Documentation maintenance

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the intended reader, task, supported version and authoritative artefact. Keep observed state, desired state and past decisions distinct.
2. Map each changed behaviour to the relevant instructions, examples and troubleshooting sections. Check paths, defaults, required privileges, command order and expected results against supplied evidence. Keep one canonical explanation and link to it.
3. For operational steps, explain prerequisites, the observable result, when to stop and recovery. Use the reader's shell and actual supported command names. Mark unexecuted examples as such.
4. Preserve existing terminology and structure. Replace environment-specific identifiers with consistent placeholders and remove sensitive sample data. Use British English unless local conventions differ.
5. Review the resulting document as a first-time user would. Flag contradictory or unverifiable claims with the smallest evidence needed. Avoid expanding the scope into a general rewrite.

## Sources

Prefer the matching implementation, versioned help and published specifications. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
