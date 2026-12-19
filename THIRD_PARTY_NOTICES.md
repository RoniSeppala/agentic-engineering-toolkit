# Source and reuse review

The skills and installers are original. No third-party skill, library source, binary, copied manual or model is bundled. External references remain subject to their own terms.

The [Home Assistant Core integration skill](https://github.com/home-assistant/core/blob/dev/.claude/skills/ha-integration-knowledge/SKILL.md) was considered as an upstream reference. Its Core source tree assumptions are too specific for a general custom-integration workflow. The local skill covers both. Existing Codex system and plugin skills remain separate. The security assessment focus of some public Bluetooth skills does not match the offline protocol and parser tasks here.

The packet-path guidance refers to Docker firewall behaviour, WireGuard encapsulation and the distinction between native nftables and iptables compatibility. See the [networking skill](skills/networking-firewalls/SKILL.md) for source links. Python validation optionally uses the separately installed tiktoken package.

CI uses [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) and [actions/setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0), both MIT licensed and using Node.js 24. It downloads the separately licensed [Gitleaks CLI v8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) under the [MIT licence](https://github.com/gitleaks/gitleaks/blob/v8.30.1/LICENSE). No scanner binary or third-party source is bundled. The CI-only download is versioned and digest checked, with no external scanner account required.
