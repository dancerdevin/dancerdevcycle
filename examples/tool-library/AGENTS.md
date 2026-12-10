# Tool Library contributor guidance

This fictional lending desk uses `data/catalog.csv` as its sample inventory.
Each row is one tool. Keep its ID stable when changing the name or status.
A tool awaiting inspection stays in `repair` until a volunteer records a
completed inspection. The lending desk records inspection status by tool ID
in `data/inspections.csv`.

Use `main` as the base for issue work. Read the [focused check procedure](docs/Focused%20checks.md)
before editing. Read [the sample scenarios](scenarios/README.md) for the
fictional issue and local Git refs. Keep this checkout local and use the
scenario files as the source for fictional issue and PR metadata.
