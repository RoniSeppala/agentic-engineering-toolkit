---
name: security-review
description: "Review defensive controls for authentication, authorisation, untrusted input, secrets, privilege changes and sensitive data handling. Skip formatting and purely cosmetic edits."
---

# Security review

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the protected asset, caller, expected identity and trust boundary. Follow supplied data from entry to the sensitive action. Locate the component that actually enforces the decision.
2. Check authentication separately from authorisation. Look for ownership and tenant checks on each operation, including background jobs and failure paths. Prefer deny-by-default and least privilege.
3. Check that validation matches downstream interpretation, sensitive fields stay out of logs and errors, and credentials have bounded scope and lifetime. Inspect defaults and recovery behaviour before suggesting new controls.
4. For each supported finding, state evidence, preconditions, impact, narrow remediation and an isolated regression scenario. Separate confirmed defects from open questions. Prioritise realistic exposure over generic lists.
5. Keep verification defensive. Use synthetic identities, local fixtures and denied-action tests. Do not seek real secrets, probe deployments or reproduce attacks against real systems.

## Sources

Use official security guidance such as [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) and framework security documentation. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
