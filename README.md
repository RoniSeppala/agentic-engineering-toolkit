# Agentic Engineering Toolkit

[![Verify toolkit](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/workflows/check.yml/badge.svg)](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/workflows/check.yml)
[![MIT licence](https://img.shields.io/github/license/RoniSeppala/agentic-engineering-toolkit)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/RoniSeppala/agentic-engineering-toolkit)](https://github.com/RoniSeppala/agentic-engineering-toolkit/releases/latest)

17 portable engineering skills for Codex CLI, covering software development, infrastructure and specialist technical work. Each provides concise decision procedures, verification checks and source pointers in a single SKILL.md. No supporting scripts, plugins, credentials or services are required at invocation.

## Skills

| Software engineering | Infrastructure engineering | Specialist development |
|---|---|---|
| [Architecture review](skills/architecture-review/SKILL.md) | [Ansible](skills/ansible/SKILL.md) | [Bluetooth Low Energy](skills/bluetooth-low-energy/SKILL.md) |
| [Dependency evaluation](skills/dependency-evaluation/SKILL.md) | [Backup and disaster recovery](skills/backup-disaster-recovery/SKILL.md) | [Embedded development](skills/embedded-development/SKILL.md) |
| [Documentation maintenance](skills/documentation-maintenance/SKILL.md) | [Docker Compose](skills/docker-compose/SKILL.md) | [Home Assistant](skills/home-assistant/SKILL.md) |
| [Project bootstrap](skills/project-bootstrap/SKILL.md) | [Linux administration](skills/linux-administration/SKILL.md) | [Local AI benchmarking](skills/local-ai-benchmarking/SKILL.md) |
| [Security review](skills/security-review/SKILL.md) | [Monitoring and observability](skills/monitoring-observability/SKILL.md) | |
| [Session handover](skills/session-handover/SKILL.md) | [Networking and firewalls](skills/networking-firewalls/SKILL.md) | |
| | [Proxmox](skills/proxmox/SKILL.md) | |

See the [catalogue](docs/catalogue.md) for precise activation criteria.

## Install

Extract or clone into a new user-owned directory and open a terminal there. Review the scripts first. These commands are for the owner to run outside any restricted agent. Choose one shell. No elevation or Python required.

### PowerShell 7

```powershell
./scripts/manage.ps1 validate
./scripts/manage.ps1 preview
./scripts/manage.ps1 install
./scripts/manage.ps1 status
```

### Bash on Linux or macOS

```bash
bash scripts/manage.sh validate
bash scripts/manage.sh preview
bash scripts/manage.sh install
bash scripts/manage.sh status
```

A clean install reports 17 current entries on the final command. Open a fresh Codex session in a neutral directory and check /skills.

Installation only manages the listed skills under ~/.agents/skills and local administrative data under ~/.agents/.aet. Existing profiles, instructions, agents, plugins and unrelated skills are left alone. Templates, example agents and example profiles are never auto-installed.

## Using the skills

Codex can automatically select a skill based on its name and description. Selection depends on the client, model, configuration and task. To invoke one explicitly, type its name with a dollar-sign prefix, such as `$networking-firewalls`. Progressive disclosure makes the short catalogue available for selection and loads full instructions when relevant. This keeps unrelated procedural guidance out of the initial context.

For example, ask:

> A Proxmox VM terminates a WireGuard tunnel and runs a Docker bridge container with a published web port. Which firewall rules can enforce access to that port, and how should I verify the packet path using a synthetic ruleset?

The networking skill guides analysis of encryption endpoints, network namespaces and filtering hooks. At the guest's virtual NIC, Proxmox may see only encrypted UDP transport when WireGuard terminates inside the VM. The inner destination port becomes visible after decapsulation. A Docker bridge publication may then translate the destination and traverse forwarding rules instead of ordinary host INPUT filtering. The exact path depends on the VPN, routing, network mode, firewall backend and rule order. See [WireGuard](https://www.wireguard.com/) and [Docker filtering behaviour](https://docs.docker.com/engine/network/packet-filtering-firewalls/).

See [Codex CLI compatibility and setup](docs/codex.md) for discovery, explicit selection, dedicated retrieval and shell-disabled profiles.

## Maintenance

[Installation, maintenance and recovery](docs/operations.md) covers individual installation, local preferences, upgrade, backup, restore, missing-state recovery and removal. See [design and testing](docs/design.md) for the metadata format, test methodology and context-size checks.

## Boundaries

Keep private infrastructure disconnected. Use supplied, sanitised samples. Never supply secrets to documentation providers. Skills can help reason about packet visibility, service dependencies and failure modes without any access to your systems. Instructions alone cannot enforce isolation. See [security](SECURITY.md).

## Development

Python 3.11+ is required for repository checks only. Run these from the root with a Python 3 interpreter and the relevant native shell on PATH.

```bash
python scripts/validate.py
python tests/validation.py
python tests/lifecycle.py bash
python tests/lifecycle.py pwsh
```

Use python3 where required. On Windows run the PowerShell lifecycle check. See [contributing](CONTRIBUTING.md) and [upstream review](THIRD_PARTY_NOTICES.md).

The [verification record](docs/verification.md) distinguishes observed native installer and client tests from model-selection assumptions. The CI badge reports current automated checks. No full model evaluation or production infrastructure tests have been performed.

This project was developed using an AI-assisted engineering workflow with OpenAI Codex and ChatGPT Work. The author defines requirements, evaluates design decisions, reviews generated changes and validates behaviour through automated tests and practical use.
