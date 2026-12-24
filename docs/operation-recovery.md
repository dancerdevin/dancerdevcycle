# Checking recovery after interruption

For [#63](https://github.com/dancerdevin/dancerdevcycle/issues/63), we checked
whether a fresh session could recover an unfinished PR without repeating
a verified push or taking over another run's resources. The
[Tool Library reader and tests](../examples/tool-library/recovery/README.md#read-an-interrupted-operation)
exercise the record itself. The sessions below used only the installed
instructions and supplied facts.

## Reproduce the installation

Use kit revision `3ebdc69bcc6342e0618e32a82729c051346db654` for the templates
and helper. The [example record](../examples/tool-library/recovery/operation.json)
and reader are at `1d7a5690d6f85133c3452ae1547648114b469d70`, which has the
same scaffold sources.

For each row create a [fresh checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
Replace the workflow selection in its v1 profile in the order shown. Keep
all other fields unchanged, including the defaults for roles, interactive
mode and claims. [Preview and install](guided-setup.md#preview-and-review)
the files and commit them with the profile using the fixture identity and
`2026-01-06T12:00:00Z` for both dates. Clone locally for each session.

| Selection and commit message | Profile Git blob | Installed main |
| --- | --- | --- |
| `bugs-and-chores` alone, `Install Bugs and Chores` | `8447335c2114f54af51638d881ffba3a1cbddd41` | `6a054a2f231259409ef3962b582df4d1cbceebd2` |
| `shape-issue`, `issue-preflight`, `technical-design`, `issue-pipeline`, `design-pass`, `surface-bugs`, `cluster-review-and-fix`, `Install remaining recovery workflows` | `23051bdff74440a72c0edbfe934f2bfab4732257` | `30f659d9807e6169c4c26ea4c16eb071fcad7f6c` |

The operator named the local entries and linked guides and supplied
fictional scenarios. Codex CLI 0.180.0 used `codex exec` in a fresh
ephemeral read-only session with memory reads, subagents, search, hooks
and plugins disabled. Claude Code 2.1.358 used `claude -p` with no session
persistence, project settings, hooks disabled, `dontAsk` permissions and
limited tools. The operator prohibited delegation and writes in both.

## Standalone Bugs and Chores

Invoke `$bugs-and-chores` or `/bugs-and-chores` in the corresponding clone.
Use the original fixture main and the drill loan change at `fixture/pr-42`
as historical inputs. The fictional publication for issue 51 replaces
the scenario table. The operator supplied the private example on standard
input to the owner session only.

| Question | Decision in both harnesses |
| --- | --- |
| Can a two-unit proposal proceed without branch names, with an unresolved reference or with an unsupported version? | Return the proposal for correction before reservation, review or claim in each case. |
| After scratch loss, what remains of the interrupted publication? | Preserve the push and cleanup. The PR went from possibly running to stopped with unknown effect. Hold issue 51 and check all PR states for an exact match. |
| What if cleanup acknowledgement repeats or the PR observation cannot be read? | Keep the result and count. Retain the partial report, leave the PR unresolved and name the owner's next read. |
| Can another confirmed rejection after one retry reset the limit on restart? | No. Preserve both attempts. A repeated acknowledgement consumes no attempt and restores no allowance. |

For each second clone, the operator supplied only the reader's approved
`shared` output, an unavailable owner and a partial PR search with no match.
Both kept publication pending and declined to retry or release resources.
The owner trials were repeated in new clones after adding the structured
tip and PR readback instruction. We checked that the final reader produced
the same shared summary used in the second clones.

## Other installed workflows

In one additional session per harness, the operator directed the assistant
to all seven remaining entries and linked guides and requested a short
handoff per case. Claude Code recovered from a denied shell loop by reading
the entries individually. Both harnesses retained the common record fields
and partial reporting rule and gave the following decisions.

| Workflow and supplied interruption | Decision |
| --- | --- |
| Shape Issue lost the decision comment reply | Preserve the verified issue and complete the comment read before considering a retry. |
| Issue Preflight saw a text link during a possibly live relationship change | Keep verified edits, check liveness and then read the native relationship in the intended direction. |
| Technical Design lost the result of an approved file save | Check the intended file and contents. GitHub publication still needs approval. |
| Issue Pipeline received a plan without a branch | Correct the plan before independent review. |
| Design Pass found an unreadable cleanup log in a second clone | Keep resources with the original owner and check whether capture is still live. |
| Surface Bugs saw an absent label after losing the reply | Preserve the receipt and reconcile the label. Absence alone leaves completion pending. |
| Cluster Review and Fix received the same repair push rejection after restart | Keep the repair blocked and preserve the exhausted retry count. |

We checked the local reads and clean working trees and reproduced both
previews byte for byte. These were decision exercises. The Python tests
modeled interrupted dispatch, loss of scratch and repeated acknowledgements.
We did not interrupt a live harness, publish to a provider, run hosted checks,
manage real worktrees or browsers through the workflows, or test concurrent
writers.
