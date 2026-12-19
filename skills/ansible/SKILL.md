---
name: ansible
description: "Design, diagnose or review Ansible inventories, plays, roles, collections, handlers and maintenance workflows. Skip ordinary YAML and unrelated automation."
---

# Ansible

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the control environment, ansible-core and collection versions, target families, connection and privilege model using supplied information. Trace inventory grouping and effective variable precedence without requesting resolved secrets.
2. Prefer fully qualified, idempotent modules. For commands identify a reliable state predicate and explicit change and failure conditions. Preserve meaningful failure reporting and protect secrets from logging and diff output.
3. Trace task order, handler notification and flush points, delegation, run_once scope, serial batches and conditional skips. Determine what a second run should change. Avoid depending on facts that a skipped task would have produced.
4. For maintenance, separate security-only and full upgrades. Account for package locks, prompts, service restarts, retained kernels, reboot signals, reconnection, application health and interruption. Keep management access and recovery available before changing SSH or firewall policy. Define a canary, stop condition and rollback per failure domain.
5. Propose isolated syntax, lint, fixture and repeat-run tests. Check mode can still load inventory plugins, contact hosts or execute explicitly exempt tasks. Never treat it as offline isolation. Do not load real inventories or contact a controller.

## Sources

Use [Ansible documentation](https://docs.ansible.com/) and the matching collection's module documentation. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
