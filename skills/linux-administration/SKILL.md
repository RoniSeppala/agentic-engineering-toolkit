---
name: linux-administration
description: "Diagnose Linux services, boot, permissions, packages, filesystems and resource issues. Use for OS administration. Skip generic shell syntax, application logic and appliance-specific changes."
---

# Linux administration

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify distribution, release, init system, package manager, kernel and whether the environment is a host, guest, container or appliance. Respect immutable and vendor-managed boundaries.
2. Build a timeline from supplied symptoms. Compare expected unit configuration with drop-ins, service identity, environment, dependencies and actual exit cause. Distinguish start order from readiness. For intermittent faults compare current and previous boots.
3. Trace path components, ownership, ACLs, mount flags, capabilities and mandatory access controls before recommending permission changes. Avoid blanket permission changes and disabling protections.
4. Distinguish CPU contention, memory pressure, I/O waits, filesystem blocks, exhausted inodes and cgroup limits. For packages consider repository origin, holds, dependency transitions, service restarts and reboot implications.
5. Rank hypotheses by evidence. Request a narrow, sanitised excerpt before suggesting broad changes. Provide distro-specific manual checks and a reversible fix with an observable success criterion. Preserve remote recovery and keep appliances clean.

## Sources

Use distribution release notes and [systemd manuals](https://www.freedesktop.org/software/systemd/man/latest/). Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
