# Security

Treat instructions and deployment scripts as trusted code. Review changes and pin a reviewed revision. Use a normal account, trusted local filesystem and an isolated checkout. The installer assumes a trusted source, backup store and parent directories. It does not defend against a malicious concurrent local user. Local preference files and backups may contain sensitive text. Keep them private.

The tools refuse common unmanaged conflicts and direct links. Secret pattern checks are heuristic. Before publishing, review all staged files, Git history and author metadata. Never commit personal settings or a live Codex directory. If a secret leaks, revoke it first.

Report issues privately to the maintainer using GitHub private vulnerability reporting if enabled or a private contact channel. Do not disclose sensitive details in public issues. Maintainers should enable private reporting before publication.
