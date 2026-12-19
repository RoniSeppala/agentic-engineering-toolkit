---
name: proxmox
description: "Evaluate Proxmox VE virtualisation, clustering, guest resources, storage, bridges, hardware passthrough and maintenance decisions. Skip unrelated Linux process questions."
---

# Proxmox

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify PVE version, cluster membership, intended availability, VM or LXC, guest OS and storage dependencies. Separate hypervisor controls from guest configuration and physical hardware.
2. For compute changes, distinguish topology exposed to the guest from host scheduling. Compare CPU affinity, sibling threads, NUMA locality, memory placement, ballooning and contention. Avoid inferring reserved CPU capacity from virtual CPU count.
3. For passthrough, consider isolation groups, reset behaviour, driver ownership, fallback display or console and migration limits. For networking map guest NIC, VLAN, bridge and routing. Apply networking-firewalls when tunnel or filter visibility matters.
4. For storage and availability, trace backing devices, shared versus local storage, quorum, replication lag and spare capacity. Check version-specific live migration constraints and whether maintenance leaves a viable recovery path.
5. Provide a staged manual plan with an observable checkpoint and reversal for each disruptive step. Keep host modifications minimal. Do not assume a snapshot protects against host loss or that a cluster implies redundant data.

## Sources

Prefer [Proxmox VE administration guide](https://pve.proxmox.com/pve-docs/pve-admin-guide.html) and release-specific upgrade notes. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
