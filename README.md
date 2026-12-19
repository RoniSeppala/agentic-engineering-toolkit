# Agentic Engineering Toolkit

17 concise, automatically discoverable engineering skills for Codex CLI. MIT licensed. Version 0.1.0.

Each directory in [skills](skills) contains one portable SKILL.md. The skills supply decision procedures, verification checks and source pointers. No supporting scripts, plugins, credentials or services are required at skill invocation. All 17 permit implicit selection and explicit invocation. A skill cannot grant permissions.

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

A clean install reports 17 current entries on the final command. Open a fresh Codex session in a neutral directory and check /skills. Type $ followed by the skill name to select it explicitly. Test automatic selection separately. For example, ask whether a hypervisor guest firewall can filter a TCP port inside a VPN terminated in the guest. Look for an explanation of where decryption occurs.

Installation only manages the listed skills under ~/.agents/skills and local administrative data under ~/.agents/.aet. Existing profiles, instructions, agents, plugins and unrelated skills are left alone. Templates, example agents and example profiles are never auto-installed.

See [Codex CLI setup](docs/codex.md) for automatic selection, dedicated skill retrieval and shell-disabled profiles.

## Maintenance

[Operations and recovery](docs/operations.md) covers individual installation, local preferences, status, upgrade, backup, restore and removal. See [the catalogue](docs/catalogue.md) and [design and testing](docs/design.md) for the scope of each skill, test methodology and model usage considerations.

## Boundaries

Keep private infrastructure disconnected. Use supplied, sanitised samples. Never supply secrets to documentation providers. Skills can help reason about packet visibility, service dependencies and failure modes without any access to your systems. Instructions alone cannot enforce isolation. See [security](SECURITY.md).

## Development

Python 3.11+ is required for repository checks only. Run these from the root with a Python 3 interpreter and the relevant native shell on PATH.

```bash
python scripts/validate.py
python tests/lifecycle.py bash
python tests/lifecycle.py pwsh
```

Use python3 where required. On Windows run the PowerShell lifecycle check. See [contributing](CONTRIBUTING.md) and [upstream review](THIRD_PARTY_NOTICES.md).

See the [verification record](docs/verification.md) for tested environments and known limits.
