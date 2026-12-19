---
name: docker-compose
description: "Design or review Docker images, Compose services, persistent volumes, container networking and upgrades. Skip ordinary application code inside a container."
---

# Docker compose

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify Compose and Engine versions, platform, rootless or rootful operation, network mode and intended lifecycle. Resolve supplied fragments, overrides and interpolation precedence using synthetic values. Avoid printing secret-expanded configuration.
2. Map service dependencies, startup readiness, health checks, retries, shutdown grace and restart behaviour. Distinguish an initial dependency gate from ongoing supervision.
3. Check image provenance and update policy, effective user, capabilities, writable paths, host mounts, device access and resource limits. Treat access to a container management socket as highly privileged even when the bind mount is read-only.
4. Trace published ports by address family, bind address, host port, target port and traffic path. Distinguish internal service discovery, host networking and external exposure. Apply networking-firewalls for NAT or filtering decisions.
5. Before replacement, map durable data, ownership, schema migration and recovery. Include rollback of changed data where needed. Never assume an image downgrade can reverse a migration. Avoid commands that implicitly remove volumes.
6. Review supplied configuration statically. Provide manual validation with isolated fixtures and expected results. Do not contact a daemon.

## Sources

Refer to the [Compose specification](https://docs.docker.com/reference/compose-file/) and [Docker Engine networking](https://docs.docker.com/engine/network/). Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
