# Measure a maintenance handoff

How much time goes into figuring out where to pick up the next task?
Run the [installed workflows](maintenance-template-setup.md) by hand for
two consecutive maintenance windows, including a quiet window if one
occurs. Use the project's normal time limits, permissions and checks.
Record the following side by side before applying the
[pilot criteria](maintenance-pipeline-extraction.md#when-to-reconsider).

| Record for each window | What to capture |
| --- | --- |
| Scope | Date, operator, repository, base revision, installed version, time budget, publication cutoff and reserve for observation or handoff and cleanup. |
| Inventory | By workflow, list eligible whole units, blocked units with reasons and owners, and units deferred for time. Distinguish a verified empty inventory from held work or an unavailable read. |
| First unit | Record elapsed time for discovery and work, independent review, required checks, publication and observation as applicable. Link the evidence and record operator interventions. |
| Switch | Time the operator reconstructing prior decisions, ownership and outstanding actions. Identify what a saved handoff could replace. Track required fresh reads separately. |
| Second unit | Subtract elapsed wall time through the switch and the remaining reserve from the window budget. Compare that balance with the cost of a whole next unit including its gates. Check the publication cutoff separately. Record what actually ran. |
| Closeout | Record time spent on observation, handoff and cleanup, resources released or retained, outcomes by unit, unresolved effects, next owner and stop reason. Keep partial results visible. |

Use a monotonic clock for elapsed time. Count overlapping intervals once.
For example, with 60 minutes available, 31 elapsed through the switch and
8 reserved, there are 21 minutes for the next unit. A 19-minute unit fits
only if it can also meet its publication deadline. Defer a 23-minute unit
intact. Record missing costs as unknown.

## Tool Library example

These two consecutive local walkthroughs used fictional inventories and
prepared candidates. An assistant acting as the operator read the installed
guides and switched tasks manually. Git checkouts, comparisons, checks and
cleanup ran locally. No harness skill, independent reviewer, live provider,
hosted check or coordinator ran. We used a monotonic clock and included
operator and command latency. These times cannot establish how
long a human would take or whether a real project needs a pilot.

| Observation | First window | Next window |
| --- | --- | --- |
| Eligible merged cohort | PR 40 at baseline `6585eac` | PR 42 at baseline `3ff41ad` |
| Eligible independent chore | 53, document the three required catalog fields | 54, explain the inspection check limitation |
| Blocked bundle | 51 + 52, Pat owns 52 | Same claim still active. Prior 53 already with the operator. |
| Open PR review groups | 0, complete inventory | 0, complete inventory |
| Audit and local report | 3.53 s | 3.78 s |
| Reconstruct prior decisions and outstanding work | 3.54 s | 4.79 s |
| Refresh claims, source and eligibility | 2.80 s | 2.84 s |
| Available for second unit under an illustrative 90 s budget with 15 s reserved | 65.1 s | 63.6 s |
| Candidate and union setup and focused checks | 0.13 s | 0.13 s |
| Release both temporary checkouts | 0.06 s | 0.07 s |
| Final local handoff | 3.99 s | 3.50 s |

Both times the operator refused the whole catalog rename bundle until Pat
releases the claim or confirms coordination. The operator checked the
independent documentation change and retained its branch for review.
There was no group for Cluster Review and Fix to review.

The second handoff included the previous candidate and two outstanding
audit receipts. Reconstructing state took about a second longer. A saved
handoff might help there. The operator would still have to refresh claims
and source. Implementation and independent review costs remain unknown,
so neither balance proves a complete second unit would fit.

### Repeat the comparison

1. At kit revision `32732de`, [create a disposable checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
   Set the profile's workflow list to `surface-bugs`, `bugs-and-chores` and
   `cluster-review-and-fix` in that order. [Preview and copy](guided-setup.md#preview-and-review)
   the nine files. Commit the files and profile as `Install maintenance workflows`.
   Use the fixture identity and set both Git dates to `2026-01-06T12:00:00Z`
   for all new commits. Use the local PR branches as inputs. Override the
   standard scenario with the inventories in the table. The fictional
   provider reports no open PRs in either window.
2. Locate the PR 40 merge at `9e71dd7`. Compare its first parent with
   the merge, then check the current catalog against the inspection record.
   The glasses are available while inspection is pending. The catalog check
   passes. Supply fictional issue 59 covering that exact defect.
3. For the second window merge `fixture/pr-42` into the installation with
   `--no-ff` and message `Merge fictional PR 42`. Audit only that new merge.
   The authorized drill loan changes just its status. Record no new finding.
   Keep the earlier audit's shared receipt pending. Both audits are read-only.
4. In each window, after the audit report, reread the report, local-only
   limits and outstanding work. Time that separately from refreshing
   claims, base and candidate paths. Check that the independent chore
   still applies. The first candidate appends a blank
   line and “Each catalog row must have exactly three fields.” to
   `docs/Focused checks.md`. The second appends a blank line and “The
   catalog check does not verify inspection completion.” to `AGENTS.md`.
   Stage both candidates in advance on their respective baselines. Use
   each sentence as its commit message.
5. Run the [focused procedure](../examples/tool-library/docs/Focused%20checks.md)
   on each candidate and its [one-head union](git-source.md#compose-the-union).
   For the recorded unions, Git 2.43.0 merged the full candidate hash with
   `--no-ff --no-autostash --no-edit` from a detached base with rerere off.
   The whitespace and catalog checks passed on `0b02059` and union `6ddc260`,
   then `68dd815` and union `d0ac47a`. Confirm [owned cleanup](git-source.md#reconcile-and-clean-up)
   and record the handoff. Neither candidate was published.
