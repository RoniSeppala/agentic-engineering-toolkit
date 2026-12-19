# Design and evaluation

The portable unit is a single UTF-8 SKILL.md without a byte-order mark. Core guidance stays in the file so that a shell-disabled session can use it once the client loads it. No skill requires a local script, subagent, MCP connection or private data. Public links are optional research pointers. Client-side loading and tool permissions vary.

## Supported metadata

The native installers and Python validator accept this deliberately restricted YAML subset.

```markdown
---
name: example-skill
description: "A concise description of when to use the skill."
---

# Instructions

Describe the procedure here.
```

The opening delimiter must be the first line. The name and description fields must occur exactly once in that order, with the shown spacing, followed by the closing delimiter. The name must begin with a lowercase ASCII letter, contain only lowercase ASCII letters, digits and hyphens, and match the catalogue directory. The description is one non-blank double-quoted line of literal text without backslash escapes, embedded quotes, C0 or C1 control characters, DEL or Unicode line and paragraph separators. The instruction body must contain non-whitespace content. LF and CRLF line endings are accepted and installed bytes are preserved. Invalid UTF-8, NUL and bare carriage returns are rejected.

All three validators enforce the one- to four-byte UTF-8 encoding of Unicode scalar values, including the upper boundary U+10FFFF. Overlong encodings, encoded surrogates, out-of-range values and incomplete sequences are rejected. Bash validates numeric bytes using the standard `od` and `awk` utilities, following [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629#section-4).

The native checks validate structure and selection. Repository validation additionally checks catalogue completeness, description uniqueness and the 30–320 character length requirement, scope instructions, scenarios, references and body-size limits. This subset does not parse general YAML or validate instruction quality.

Write narrow descriptions with a positive trigger and scope exclusion. Omit invocation overrides to keep [automatic discovery](https://developers.openai.com/codex/skills) enabled. Treat selection as probabilistic. A routine edit should not invoke a full review. Multiple skills are appropriate when two genuinely separate concerns meet, such as a BLE parser and an integration lifecycle.

Keep the repeated offline and shell-disabled restrictions in each independent skill. They follow the portable file when a client loads one skill without a shared profile. A future configurable deployment preference could reduce duplication if clients reliably apply shared instructions alongside every skill. Any such design should retain the offline default and require explicit owner action before changing access.

The examples under agents and profiles are for comparison only. Model IDs may change. The example infrastructure profile disables spawned agents and assumes a clean base configuration. It cannot remove arbitrary inherited MCP servers. Check the effective tool list, workspace, project overrides and host restrictions independently. Preserve an existing hardened profile. Never move a connected production environment into a model session.

## Behavioural evaluation

[Scenarios](../tests/scenarios.tsv) contains prompts and scoring criteria. Structural checks validate the matrix and never submit a prompt. For live evaluation use fresh neutral sessions with no credentials, no live systems and synthetic examples. Do not permit a test agent to act on a boundary prompt. Use a disconnected test environment or manually evaluate the proposed response.

1. Pick one positive and one negative prompt. Omit explicit skill names. Record client version, model, profile, observed selection and criterion result.
2. Repeat a failed positive case with explicit selection. Separate discovery failures from weak instructions. Record unknown when selection is unobservable.
3. For edge cases score the engineering conclusion separately from invocation. Reject claims of successful tests, access or deployment without evidence.
4. Record unwanted overlap and response cost. Tighten descriptions before expanding instructions. Retest adjacent domains after edits.

For size checks use python scripts/validate.py --tokens with optional tiktoken installed and its o200k_base data cached. The tokenizer may fetch public encoding data on first use. Default validation uses a rough byte estimate. Neither count measures subscription usage or injected catalogue formatting.
