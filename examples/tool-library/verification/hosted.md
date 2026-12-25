# Tool Library hosted checks

Use the operator's read-only snapshots in place of a live provider.
For PR 55 require both Desk CI jobs, catalog/linux and catalog/windows,
on the exact current head, main tip and tested merge. For a historical
citation use the supplied audited pins. The highest matching run number
then highest attempt number governs. Job IDs within an attempt are the
full job names above. Both must pass.

A rerun covers both jobs unless the provider gives narrower scope.
Accept an unchanged job only with an explicit provider link to the
applicable earlier result on this exact source. The provider reports
scope and links separately from the visible job rows.

Reserve two seconds for handoff. Each read needs one second. Respect
the provider's minimum delay before reading again.
