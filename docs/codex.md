# Codex CLI setup and troubleshooting

These notes cover a Windows PowerShell user test with Codex CLI 0.179.0. Other clients and releases may expose different tools. Install the skills first using the [quick start](../README.md). Nothing here is applied by the installers.

## Verify discovery and selection separately

Open a fresh thread in a neutral directory and use /skills. Check that the expected names appear. Ask an ordinary domain question without naming the skill. For example, ask which firewall can see a connection inside a VPN that terminates in a guest VM. Check any visible skill reads and ask which complete instructions were loaded. A correct answer alone does not demonstrate retrieval.

If a task fails, try explicit selection with $networking-firewalls. If that works, inspect automatic selection and descriptions. If it fails, check whether the active profile can retrieve the file. A prompt limiting the answer to supplied material or prohibiting all internal tool calls can also block retrieval.

## Optional settings for shell-disabled sessions

Check the installed client's feature list first.

```powershell
codex features list | Select-String 'host_skills_read|omit_skill_descriptions'
```

On the tested build, these settings made descriptions visible and enabled dedicated host skill retrieval. The host reader was under development. If the flags are absent or retired, check the installed version's documentation before proceeding. No claim is made that each flag is necessary.

For a one-session experiment with an existing infrastructure profile, run the following from the owner's terminal.

```powershell
codex --profile infrastructure --disable omit_skill_descriptions --enable host_skills_read
```

If prompted about shared background server settings, choose the one-time run without the daemon for the trial. A shared restart can interrupt other work. To keep the tested setup, merge these keys into the existing features table in your personal ~/.codex/config.toml. Avoid duplicate tables.

```toml
[features]
omit_skill_descriptions = false
host_skills_read = true
```

The [example infrastructure profile](../profiles/infrastructure.config.toml) permits dedicated skill retrieval and public research through internal orchestration. It disables shell tools and spawned agents. Copy it only after review. Launch a new session with the selected profile, inspect /debug-config and /mcp, and repeat the domain question. Do not enable a shell to compensate for a missing reader.

## Scope and limitations

A profile overlays base settings. Inspect inherited MCP servers, tools, project overrides and accessible files before use. Remove private connections independently. The example allows workspace edits and public queries. It cannot guarantee isolation or filter every tool call. Use only synthetic or sanitised inputs. Never test this setup by probing a live system.

See [Codex skills](https://developers.openai.com/codex/skills), [profile precedence](https://developers.openai.com/codex/config-advanced) and the [verification record](verification.md).
