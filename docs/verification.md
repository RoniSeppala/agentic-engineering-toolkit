# Verification record

## 0.1.0

- Tested in temporary user directories on Debian 13 with Bash and PowerShell 7.6.2. The archive was also exercised from a directory with spaces.
- Both suites cover a non-writing preview, partial and full deployment, second install, unknown and duplicate selections, local overrides, managed conflicts, backup, update, removal, restoration and missing or malformed source.
- Codex CLI 0.172.0-alpha.2 returned all 17 entries enabled through skills/list in an isolated user directory. The tool catalogue and actual invocation are different checks.
- Name plus description strings total 577 tokens with o200k_base, excluding wrappers and personalisation. Instruction bodies range from 252 to 625 tokens. Short skills intentionally omit generic background.
- 84 manual scenarios defined. No full model evaluation, live system access or hardware interaction. Native Windows and macOS installer suites and hosted CI were not independently verified during packaging.

After publication, GitHub Actions passed on Ubuntu, Windows and macOS for both the [initial main push](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/runs/50424901244) and the [v0.1.0 tag](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/runs/50425125627). These runs preceded the expanded maintenance tests.

## User-reported Windows smoke tests

Codex CLI 0.179.0 discovered the installed skills. A Home Assistant design question selected the Home Assistant and BLE skills. A basic JavaScript question reported no skills. Some early prompts restricted retrieval, so the first networking and maintenance runs were inconclusive.

A shell-disabled profile subsequently reported dedicated retrieval of the Ansible instructions. The response identified the canary, rollback and check-mode guidance. A maintenance question reported five relevant skills. After saving the [optional feature settings](codex.md), a fresh infrastructure session reported loading networking-firewalls, docker-compose and proxmox for a guest VPN scenario.

These results rely on user-provided transcripts and model reports. Prompt wording and flags changed between runs. They establish neither individual flag necessity nor a technical guarantee of isolation. The tested personal profile allowed subagents. The distributed example disables them.

## 0.1.1

Released on 19 December 2026.

- [Main branch verification](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/runs/50442419050) passed on Ubuntu, Windows and macOS.
- [Release tag verification](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/runs/50442625450) passed on Ubuntu, Windows and macOS.
- Gitleaks history scanning passed on both workflows.

The 17 skill files and their descriptions remain unchanged, so the recorded token counts still apply. The expanded automated tests exercise strict metadata, UTF-8 and line endings, backup and recovery conflicts, repeated operations, simulated interruption and private-data heuristics. Local guarded runs passed on native Windows PowerShell, with supplemental Git Bash on Windows, using both normal and optimised Python. The workflow runs each native suite in both modes on its supported runner platforms and separately scans Git history. Consult the current [workflow runs](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/workflows/check.yml) for observed results. Recovery interruption is simulated at a completed state-file boundary; abrupt power loss, hostile concurrent local users and physical infrastructure are outside the test coverage.

Independent review after the [successful maintenance PR run](https://github.com/RoniSeppala/agentic-engineering-toolkit/actions/runs/50428129016) found that glibc 2.41's UTF-8 identity conversion accepted invalid out-of-range and five-byte encodings. The defect was reproduced in a confirmed disposable Linux root with glibc 2.39, including installation of invalid bytes. Bash now validates Unicode scalar encodings directly. Shared regression fixtures cover malformed sequences, valid encoding boundaries, invalid local preferences, failed batches and invalid matching recovery backups. The expanded Bash suite on glibc 2.39 and the native Windows PowerShell suite passed in both normal and optimised Python modes.
