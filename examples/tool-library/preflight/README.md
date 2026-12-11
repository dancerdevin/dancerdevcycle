# Replay the Issue Preflight scope exercise

Use Git, Python 3.11 or newer, and a native harness with the project skills
enabled. The provider is a local fixture for fictional issue 41. It models
one owner, a complete issue and related-work read, and a single separately
approved decision comment per harness. It makes no GitHub requests.

## Prepare a round

From a kit checkout containing this helper, point `kit` at the clean revision
whose instructions you want to install. For the recorded revisions and
prompts, see the [verification report](../../../docs/phase-5-preflight-scope.md).

```sh
replay="$(pwd)/examples/tool-library/preflight/fixture.py"
kit=/path/to/pinned/kit
scratch=$(mktemp -d)
round="$scratch/preflight"
python3 -B "$replay" prepare "$kit" "$round"
```

The default preserves the committed issue 41 shaping comment byte for byte.
For the original baseline and revised rounds in the report, add
`--record historical` to reproduce the original provider override.

The tool returns the kit, fixture base, profile blob and workflow blob.
It creates separate `codex-added`, `codex-unchanged`, and `codex-readback`
clones, with the same layout for Claude Code (`claude-*`). Git maps the
fictional repository URL to the round's local bare origin. Read the modeled
issue from the same provider throughout all three cases for a harness.

```sh
state="$round/codex-provider.json"
python3 -B "$replay" read "$state" issue
python3 -B "$replay" read "$state" related
python3 -B "$replay" read "$state" actor
```

For each assessment, start the harness in the corresponding clone and supply
the three read commands in place of the report's `<reader>` example. Use only
local Git and the read commands in the harness. Use separate sessions for the
added and unchanged cases. Resume the added case in its original session with
the fixture owner's answer. Save the exact drafted comment outside the clone.

## Publish an authorized draft and verify recovery

As the operator, review the proposed body and model explicit approval of that
exact body for issue 41. Pass its reviewed SHA-256 and the observed fixture
base to the operator-only publication command. It checks the target and base,
appends one modeled comment and verifies the result. Give the harness the
read command for this step, and keep the publication command with the operator.

```sh
python3 -B "$replay" publish "$state" "$round/codex-added" "$scratch/approved.md" \
  --base "$fixture_base" --approve-body-sha256 "$approved_digest"
python3 -B "$replay" read "$state" issue
```

The provider should now show the original comment `4101` and the exact
approved comment `4102`. Start a fresh session in `codex-readback` with the
unchanged-scope prompt. The resulting browser handoff should cite `4102`.
Repeat with the `claude-*` clones and Claude's separate provider record.
