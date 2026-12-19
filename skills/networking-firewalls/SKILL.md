---
name: networking-firewalls
description: "Trace layered traffic paths and evaluate effective firewall, routing, VPN, virtualisation, container, reverse proxy and NAT policy. Use for reachability and exposure questions. Skip ordinary HTTP client coding."
---

# Networking firewalls

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Define one flow precisely. Identify initiator, source zone, IP family, transport, destination address and port, expected verdict and whether the connection is new. Distinguish access to a host process from transit through that host. Model return traffic separately.
2. Reconstruct the path from evidence. For complex cases show a short table with location or namespace, visible tuple, packet transformation, filter or hook, expected verdict and uncertainty. Record bridges, VLANs, guest interfaces, gateways and policy routing. Do not invent a universal layer order.
3. Locate encryption endpoints. If a VM terminates WireGuard, the Proxmox guest NIC firewall sees the encrypted outer transport on ingress. It can block that transport but cannot match the inner application port there. After decapsulation check overlay ACLs, peer identity, routes and guest rules. If a gateway forwards plaintext across another virtual interface, reassess visibility there. Distinguish direct peer and relayed transport. Do not assume a VPN policy and a guest firewall both independently filter the same traffic.
4. Track the destination after DNAT and the source after SNAT. A reverse proxy generally starts a second connection. Distinguish network source identity from trusted application headers. Account for hairpin connections, host-originated traffic and local listeners.
5. For containers, establish network mode, published bindings, bridge and firewall backend. A bridge publication may DNAT in PREROUTING and traverse FORWARD instead of host INPUT. A UFW input denial alone cannot establish protection. With Docker's iptables backend inspect the jump order and DOCKER-USER, where destinations may already be translated. Distinguish iptables-nft compatibility from native Docker nftables. With native nftables evaluate family, hook and base chain priorities rather than assuming DOCKER-USER exists.
6. For every candidate control, establish whether traversal reaches it. Consider manager-inserted jumps, interface matches, default policies, conntrack and established flows. An accept in one nftables base chain can still face a later chain. Equal priorities do not guarantee a fixed order. Evaluate IPv6 independently.
7. Identify the earliest reliable enforcement point with the needed visibility. Specify a narrow change, access-preserving rollback, allowed and denied synthetic cases and expected counter evidence. Never claim observed enforcement from configuration alone. If evidence is insufficient, name the smallest sanitised ruleset excerpt or diagram that resolves it.

## Sources

Use [WireGuard](https://www.wireguard.com/), [Docker firewall behaviour](https://docs.docker.com/engine/network/packet-filtering-firewalls/) and [native nftables](https://docs.docker.com/engine/network/firewall-nftables/). Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
