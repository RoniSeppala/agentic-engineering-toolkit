# Contributing

Start with a reproducible synthetic example. Explain what decision the agent missed and how the change addresses it. Follow the [design](docs/design.md). Update the catalogue, size expectations, scenario matrix and validator count together when adding a skill. Keep frontmatter in the [supported two-field subset](docs/design.md#supported-metadata). Avoid executable content inside skills.

Run the checks in the README and repeat the Python test suites with `python -O`. Use the platform's native shell and only disposable roots. Review the complete diff including untracked files. Document licensing for any reused material. Do not include production inventories, screenshots of real dashboards, raw captures or agent session exports. Keep pull requests focused and state skipped checks.

CI pins GitHub Actions by commit SHA and Dependabot proposes monthly updates. Review action release notes, runtime changes and permissions before accepting updates. Review the Gitleaks release and archive digest manually when upgrading the scanner. See [security](SECURITY.md) for scanning coverage.
