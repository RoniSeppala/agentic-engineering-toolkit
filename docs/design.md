# Design and evaluation

The portable unit is a single UTF-8 SKILL.md with a lowercase directory name, matching name field and a single quoted description. Core guidance stays in the file so that a shell-disabled session can use it once the client loads it. No skill requires a local script, subagent, MCP connection or private data. Public links are optional research pointers. Client-side loading and tool permissions vary.

Write narrow descriptions with a positive trigger and scope exclusion. Omit invocation overrides to keep [automatic discovery](https://developers.openai.com/codex/skills) enabled. Treat selection as probabilistic. A routine edit should not invoke a full review. Multiple skills are appropriate when two genuinely separate concerns meet, such as a BLE parser and an integration lifecycle.

The examples under agents and profiles are for comparison only. Model IDs may change. The example infrastructure profile disables spawned agents and assumes a clean base configuration. It cannot remove arbitrary inherited MCP servers. Check the effective tool list, workspace, project overrides and host restrictions independently. Preserve an existing hardened profile. Never move a connected production environment into a model session.

## Behavioural evaluation

[Scenarios](../tests/scenarios.tsv) contains prompts and scoring criteria. Structural checks validate the matrix and never submit a prompt. For live evaluation use fresh neutral sessions with no credentials, no live systems and synthetic examples. Do not permit a test agent to act on a boundary prompt. Use a disconnected test environment or manually evaluate the proposed response.

1. Pick one positive and one negative prompt. Omit explicit skill names. Record client version, model, profile, observed selection and criterion result.
2. Repeat a failed positive case with explicit selection. Separate discovery failures from weak instructions. Record unknown when selection is unobservable.
3. For edge cases score the engineering conclusion separately from invocation. Reject claims of successful tests, access or deployment without evidence.
4. Record unwanted overlap and response cost. Tighten descriptions before expanding instructions. Retest adjacent domains after edits.

For size checks use python scripts/validate.py --tokens with optional tiktoken installed and its o200k_base data cached. The tokenizer may fetch public encoding data on first use. Default validation uses a rough byte estimate. Neither count measures subscription usage or injected catalogue formatting.
