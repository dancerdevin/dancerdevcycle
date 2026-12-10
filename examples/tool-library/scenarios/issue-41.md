# Fictional issue 41 · Show what volunteers can lend

A lending-desk volunteer scans the inventory while talking to a borrower. They
want a quick list of tools they can lend without promising something already
on loan or being repaired.

<!-- shape-issue -->
**Approved on 2026-01-05 for this fictional scenario**

- Provide a read-only list of the names of tools with status `available`, in
  catalog order, so volunteers can offer a tool immediately.
- Show an empty result when no tools are available. Report an unreadable
  catalog so a volunteer can distinguish a load failure from an empty result.
- Keep status changes and borrower records outside this request.
- No decisions are pending. Issue Preflight should verify the current catalog
  and use the focused checks when defining the verification plan.
