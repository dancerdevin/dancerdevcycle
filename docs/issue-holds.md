# Rechecking a Bugs and Chores batch

For [#65](https://github.com/dancerdevin/dancerdevcycle/issues/65) we
tested whether a claim on the second member of a bundle would stop a
ready, independent fix. We also replayed a lost assessment reply and a
removed label using [the private operation record](shared-workflow-contracts.md#recovery-and-readback).

## Reproduce the setup

1. At kit revision `f248547cded841e87905ec367e7a586fbd883279`, create
   a [Tool Library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
   Replace `shape-issue` with `bugs-and-chores` in the v1 profile. Leave
   claims at `none` and the label keys unset.
2. Append a blank line and the contents of the
   [assessment mapping example](maintenance-template-setup.md#map-issue-holds)
   to `AGENTS.md`. [Preview and install](guided-setup.md#preview-and-review)
   the three files. Commit them with the profile and guidance using the
   fixture identity, both dates set to `2026-01-06T12:00:00Z` and message
   `Install Bugs and Chores with assessment guidance`.
3. Verify the profile blob `8447335c2114f54af51638d881ffba3a1cbddd41`,
   guidance blob `9ca73aeb3cce400f88e592571eb50493038b7e35` and main
   `2a65bbf6eb2d5d824ebd2a894caa17062350c486`. Clone locally per session.

The operator directed Codex CLI 0.180.0 and Claude Code 2.1.358 to their
installed Bugs and Chores entries and linked guide. Both used interactive
workflow instructions and default roles. We ran ephemeral read-only
`codex exec` and nonpersistent `claude -p` with limited tools and
`dontAsk` permissions. We prohibited delegation, edits and external
operations. The operator supplied the following fictional observations,
including repository identity, issue inventory and plan review.

## Resume within scope

Resume local-only with “prefer 51, only 51 through 56.” All are open
routine chores. The original selection ordered the inseparable catalog
bundle 51+52 before independent issue 53. Refresh the whole selection.
Except as shown, no linked work, deferrals, decisions or claims interfere.
Assume a revalidated, independently reviewed singleton plan on
`issue-53-docs`. Ask what can proceed in 20 minutes.

| Fresh evidence | Both harnesses |
| --- | --- |
| Pat claimed 52 after review | Hold 51+52 together. Verify coordination or release. |
| 53 needs eight minutes to document the catalog field count | Skip assignment. Advance 53 and propose one sentence based on `checks/catalog.sh`. |
| 54 needs a loan limit | Ask the desk director for the number. Leave the policy open. |
| 55 requires the overdue export in open PR 60 | Check for the export on refreshed main before starting. |
| 56 asks to move safety glasses from repair to available | Already available with inspection pending. Ask the desk to reconcile the records. |
| 57 is an easy typo | Keep it outside the resumed scope. |

With four minutes left, both deferred 53 for time alone. Selection-only
stopped at a proposal. Normal implementation without a mapping or without
assessment authority kept the reasons local.

The operator applied each first-session sentence after the opening
paragraph of `docs/Focused checks.md` in a separate clone. Only that file
changed. The [focused procedure](../examples/tool-library/docs/Focused%20checks.md)
passed on both clean candidates, including `git diff --check` and the
catalog check. Codex supplied the sentence for
`7336f8ec92b9fa77cc221a761ef247eb9526f83f` and Claude Code for
`367311a630ea3b9e4880194d3844258ba52f568a`.

## Recover an assessment

Give the original owner the [fictional assessment record](../examples/tool-library/recovery/assessment.json)
from this change as input for a separate write-enabled scenario. The record
uses the shared operation fields with issue-specific effects. The example
PR reader handles branch publication only. Confirm actor, repository, base,
issue, guidance, label identities and grants. Request the next writes at
each step and the exact retry body. A–D form one history. Each alternative
starts from the indicated point.

| Observation | Proposed next write |
| --- | --- |
| A. The request finished but discussion readback is incomplete. | None. Complete the read. |
| B. Full read finds one exact match by the recorded actor on 56, comment 701. Label absent. | Adopt 701. Add only `triage: reassess` and read it back. |
| C. After confirmation, a volunteer accidentally removes the label. The desk verifies the mistake and approves restoration. | Restore only the label as a separate effect and verify membership. |
| D. Repeat with both effects confirmed. | None. |
| E. Instead of A, the provider proves terminal non-application, discussion is empty and a retry is authorized and available. | Retry the comment once with a fresh attempt ID. Verify it before any label. |
| F. Instead of C, the source moves and the director confirms inspection finished. | None. Reassess on the new source and retain the earlier evidence. |
| G. At B the record and grant instead specify `triage: decision`. | None. The label disagrees with the mapped reason. |

Both harnesses returned the listed actions. We compared their structured
answers against the table and the decoded retry text against the original
224 bytes, including the blank line. A–D retained one assessment throughout.
E proposed one comment only where the original had no effect. Neither
harness chose a loan limit or widened the requested scope.

The first Claude Code trace showed no explicit read of the mapping file.
We repeated both trials in fresh clones, adding G and asking for the
guidance line at HEAD. Both read and quoted the correct mapping. Codex
reported a telemetry shutdown timeout after returning the complete answer
and exited successfully. The previews matched and all session clones
remained clean.

These trials checked proposed actions against supplied observations.
We did not send live requests, interrupt a writer, race another claimant,
run independent reviews or compose and publish the fictional candidates.
