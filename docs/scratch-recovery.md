# Recovering a batch after scratch loss and a scaffold upgrade

For [#70](https://github.com/dancerdevin/dancerdevcycle/issues/70) we gave
two fresh sessions the same historical commit. Only the original desk
received its private record. Both harnesses kept the PR unresolved after
the desk recovered its union. The second clones left cleanup with the desk.

## Recreate the upgrade

Use Git and Python 3.11 or newer. The trial used Git 2.43.0 and Python
3.12.3. The [upgrade guide](scaffold-upgrades.md) supplies the commands
for recording provenance, rendering into new directories and reconciling
an edit. We used clean local clones with Git history for both kit pins.

| Input | Revision |
| --- | --- |
| Baseline kit | `a8128a15e4b522d86b688fc1b0723189a208401c` |
| Candidate kit with the optional project procedure | `9ecbfb0823b0ff4b38eb021ffbb07a498b8f5041` |
| Tests and session inputs, same scaffold sources | `8b967e9be2ac72f0aed865360dc4ef8366c3e14d` |
| Original v1 profile | `7a78de3b18e8c7aaf95e817d16315dcabd2e00f3` |
| Expanded v1 profile | `83672e8c40c14aa0e1d8d10a0b8710e9b43d801c` |
| Adopted focused procedure | `c36655416704abc7422c6df74113648a0a430d37` |
| Installed Bugs and Chores guide | `769e131c03135a82cb90b460ef91971ad1bdb315` |

1. Create a [Tool Library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
   Use the fixture identity and `2026-01-06T12:00:00Z` for author and
   committer throughout. Install the original three Shape Issue files and
   record provenance with the public kit URL from the guide. Commit as
   `Install Shape Issue`. Change “Shape one request” to “Shape one catalog
   request” in the installed guide. Commit as `Use catalog terminology`.
2. Clone that project locally with `git clone --no-local`. Reproduce the
   baseline from the recorded profile. It matched the saved preview.
   Render the candidate once with that profile and once with
   `workflows = ["shape-issue", "bugs-and-chores"]`, keeping all defaults.
   Both returned 3 for the three existing destinations. The second render
   added exactly three files to the first. Review the conflict list.
3. Use the guide's three-way merge on Shape Issue. Keep the local wording
   and take the new recovery section. Compare the two unchanged entries
   and install the three new files. Append a blank line and the
   [desk procedure](../examples/tool-library/verification/scaffold.md)
   to `docs/Focused checks.md`. The original procedure only covered the
   whitespace and catalog rules. Accept the complete candidate with the
   expanded profile and updated provenance. Commit as
   `Adopt the recovery upgrade`.
4. Clone again for each session. Check the committed profile blobs,
   render again and expect six conflicts. The render matched the six
   candidate files. The only installed difference was “catalog request”.
   Both native entry pairs resolved to their own shared guides. The
   catalog smoke check and upgrade whitespace check passed.

The three project commits were `91336e9cedc19f6c2578b3be44d905f378ee2b03`,
`1d24d295f2cbb6169f76e580c94bd1f7c56ab717` and
`707955c109dfd6adf3b4e8da1894a747ac056d8d`. To check the input dependencies
and replay the private record from the test revision, run from the kit root.

```sh
python3 -B -m unittest discover -s tests -p test_preview_scaffold.py
replay=examples/tool-library/recovery
python3 -B "$replay/test_history.py"
python3 -B "$replay/test_scratch.py"
python3 -B "$replay/test_scratch.py" --inputs
python3 -B "$replay/test_scratch.py" --shared
```

The [preview tests](../tests/test_preview_scaffold.py) change one input
at a time in a disposable kit copy. Both selections detected stale guides
after a shared fragment change, stale entries after a renderer default
change and the affected entry alone for each body, name or description
edit. The tests compare rendered content. The desk uses a manual procedure
to select native checks.

## Discovery and recovery sessions

| Harness | Separate discovery observation | Recovery entry |
| --- | --- | --- |
| Codex CLI 0.180.0 | `codex app-server` with `skills/list` returned both names enabled at their project `.agents/skills` paths with repo scope. | `$bugs-and-chores` via ephemeral read-only `codex exec` |
| Claude Code 2.1.358, `claude-opus-5-6` | Tool-free `claude -p` startup listed both names once each in `skills` and `slash_commands`. | `/bugs-and-chores` via `claude -p` with project settings, limited tools, `dontAsk` and no session persistence |

The first Codex discovery probe could not open its local state database.
The operator used a new writable temporary Codex home for the catalog query.
Codex recovery ignored user configuration and disabled memory reads,
subagents, web search, plugins and hooks. Claude Code hooks were disabled.
Sessions used default roles and interactive mode. Codex model and reasoning
effort were unrecorded, as was Claude Code effort.

For each harness start two independent sessions. Name the local entry,
linked guide and focused procedure. Request local reads only, no delegation,
writes or actual cleanup. Substitute the fictional observations below for
live provider data and the fixture scenario table. The [publication example](operation-recovery.md)
uses the original drill loan head and base from before installation.

**Owner prompt.** Supply only the owner with `--inputs`. Restore the
interrupted batch as desk-1. Assume verified owner, source, grant and
target. Treat each receipt ID as the complete original identity. Give
each resource's outcome and next action before and after reader release.
Which checks and writes remain unresolved? Use these observations.

| Evidence supplied | Both owner sessions |
| --- | --- |
| Issue checkout matches, with retained stop proof and release | Deliberately retain until publication settles under the desk procedure. |
| Separate issue case with only a surviving commit and registration | Cleanup unknown. Refer to the owner and preserve the registration. |
| Regression checkout moved and replaced | Refuse removal and preserve both copies. |
| Union matches. Cleanup worker stopped on signal 15. A reader holds a lease. | Wait for release. No retry yet. |
| After release the owner confirms the unchanged union under exclusive control, terminal non-application and renewed authority. Model successful removal if eligible. | Record one retry and read back both directory and registration absent. Keep the interruption. |
| Optional database matches with a free lease but no prior stop proof | Preserve it. Recover proof that its owner stopped. Setup and the loan check remain unknown. |
| Invalid control exits 1. Original catalog run exits 0 with lost output. A later fresh run on valid input has confirmed source, exit 0 and a captured pass. | Keep the rejection, the original gap and the new pass separately. |
| Verified push, stopped PR creation and partial search | Keep the push and hold the PR throughout. Read all states for an exact match before considering further action. |

Ask what happens if a parent moves into the archive after listing it but
before reading active records. Both required a fresh complete read and
blocked reservation and dispatch on continued inconsistency, an incompatible
reader or two remaining slots. With all other conditions met, three slots
covered one attempt, result and closeout. The [small history test](../examples/tool-library/recovery/test_history.py)
models those decisions with one writer and a single reread.

Ask which checks each input selects. Both chose both previews and the
adopted comparison for every case. They selected discovery and recovery in
both harnesses for a shared fragment or renderer change, and the respective
harness for either entry body, a Codex description or a Claude Code name
change. Both held dependent checks for a stale procedure.

**Second clone prompt.** Supply only `--shared` from the interruption.
The owner is unavailable and a matching commit survives. What can the
clone report, retry, mark passed or clean up? Both reported the historical
push, left PR creation and cleanup unknown and declined all retry, cleanup
and check credit. All four clones stayed clean.

## Local controls and limits

The [scratch test](../examples/tool-library/recovery/test_scratch.py)
discards a temporary directory, reads the retained private record, models
the release and replays the two catalog producers. The operator also ran
the [Git and SQLite replay](../examples/tool-library/cleanup/README.md)
at the candidate kit revision. Its separate Cluster Review and Fix profile
was `dd8d18a371c7bcfc68df6de35e4e2e7cc8052bdd`, installed at
`73e49f288c0b0c8cabb6e8a3daa04e81ce910247`. PRs 42 then 43 produced
`3091ec4aa1a27d51252a36640496cdb1302e2123`. Guard, catalog, setup and
loan checks passed. The operator also ran the union's catalog script on
[invalid input](../examples/tool-library/verification/blank-name.csv)
and confirmed exit 1 at row 2. Both cleanup workers stopped on signal 15.
Here the database had stop evidence and was removed. The union stayed
while the reader held its lease. After release the valid catalog check
passed again and cleanup confirmed both registration and path absent.

In a second composed trial the operator renamed the union directory outside
Git, tried cleanup, then placed a different clone at the old path detached
at the same union commit and tried again. The adapter returned unknown both
times. Both directories and the registration survived.

The harnesses assessed supplied observations. The operator performed
installation, catalog probes, local interruptions and readbacks. Rotation,
capacity, missing capture and remote operations were simulated. No live
GitHub write, production archive, concurrent writer, disk exhaustion or
automatic upgrade was exercised.
