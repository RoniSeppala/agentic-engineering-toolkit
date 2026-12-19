# Changelog

## Unreleased

## 0.1.1

- Enforce the documented SKILL.md metadata, UTF-8 encoding and non-blank instruction body in both native installers before deployment.
- Add explicit missing-state recovery from trusted, byte-matching backups, with conservative conflict handling and retry support.
- Expand isolated lifecycle and privacy regression tests using standard-library unittest, including optimised Python runs.
- Extend privacy checks and ignore rules, and add redacted Gitleaks history scanning to CI.
- Modernise GitHub Actions runtime versions, pin action revisions and add dependency update automation.
- Improve the README, metadata documentation, maintenance procedures and verification guidance.

## 0.1.0

Initial release with 17 automatically invocable skills, native deployment scripts, local preference examples, cross-platform CI, recovery support and 84 behavioural evaluation scenarios. Includes shell-disabled retrieval guidance and Windows smoke test observations.
