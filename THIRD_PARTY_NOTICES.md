# Source and reuse review

The skills and installers are original. No third-party skill, library source, binary, copied manual or model is bundled. External references remain subject to their own terms.

The [Home Assistant Core integration skill](https://github.com/home-assistant/core/blob/dev/.claude/skills/ha-integration-knowledge/SKILL.md) was considered as an upstream reference. Its Core source tree assumptions are too specific for a general custom-integration workflow. The local skill covers both. Existing Codex system and plugin skills remain separate. The security assessment focus of some public Bluetooth skills does not match the offline protocol and parser tasks here.

The packet-path guidance refers to Docker firewall behaviour, WireGuard encapsulation and the distinction between native nftables and iptables compatibility. See the [networking skill](skills/networking-firewalls/SKILL.md) for source links. Python validation optionally uses the separately installed tiktoken package.
