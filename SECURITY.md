# Security

Treat instructions and deployment scripts as trusted code. Review changes and pin a reviewed revision. Use a normal account, trusted local filesystem and an isolated checkout. The installer assumes a trusted source, backup store and parent directories. It does not defend against a malicious concurrent local user. Local preference files and backups may contain sensitive text. Keep them private.

The installers refuse unmanaged conflicts, direct symbolic links and Windows reparse points. Explicit missing-state recovery requires an owner-trusted backup and identical installed bytes. The backup has no signature or ownership certificate. See [recovery](docs/operations.md#recover-missing-administrative-state).

## Repository checks

The standard-library Python validator flags recognised credential formats, private key headers, personal home paths, RFC 1918 IPv4 and IPv6 unique local addresses, and common private or generated file paths. It checks tracked files even if ignored, plus new non-ignored files in a Git checkout. Private-file paths are flagged without reading their contents. An exported archive can be checked without Git. Use documentation-reserved addresses and synthetic fixtures for examples.

CI additionally runs the MIT-licensed [Gitleaks CLI](https://github.com/gitleaks/gitleaks) over fetched Git history using upstream rules and full secret redaction. The workflow verifies the downloaded release archive against its pinned SHA-256 digest and scans on the GitHub-hosted runner. No scanner service, account, licence key, repository-write permission or secret-report upload is needed. Gitleaks is maintained for security fixes. Review its upstream status and the pinned version during maintenance.

Both checks are heuristic. They can miss credentials with unfamiliar formats, encoded material and information that is sensitive only in context. Redaction protects matched secret values in scanner output, while paths and commit metadata may still be reported. An ignored file may already be tracked or exist in history. Before publishing, review all staged files, Git history and author metadata. Never commit personal settings or a live Codex directory. If a secret leaks, revoke it first.

Report issues privately to the maintainer using GitHub private vulnerability reporting if enabled or a private contact channel. Do not disclose sensitive details in public issues. Maintainers should enable private reporting before publication.
