---
name: backup-disaster-recovery
description: "Design backup policies, recovery exercises, retention and restore plans involving files, databases, snapshots, ZFS or Proxmox Backup Server. Skip simple file copies."
---

# Backup disaster recovery

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Start with a failure scenario and acceptable data loss and downtime. Identify dependencies including identity, encryption keys, networking, DNS, storage and documentation needed during loss of the primary environment.
2. Map each dataset to independent copies and failure domains. Distinguish local snapshots, mirrors, replication and recoverable backups. Ask whether accidental deletion, credential compromise or pool failure affects every copy.
3. Choose a consistency mechanism per application. Coordinate database and file state. Check retention, pruning, garbage collection, verification, capacity, replication delay and off-site recovery assumptions.
4. Design an isolated restore exercise with no production overwrite, duplicate identity or outbound side effects. Include boot sequence, data integrity, application-level consistency and representative reads. Record actual restore time and newest usable recovery point only when supplied.
5. List failback requirements, divergence risks, abort conditions and who authorises cutover. Report backup completion, integrity checks and demonstrated recovery separately. Never access backup repositories or request keys.

## Sources

Use [PBS documentation](https://pbs.proxmox.com/docs/), [OpenZFS](https://openzfs.github.io/openzfs-docs/) and database-specific backup guides. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
