# Tool Library browser capture

A lending desk volunteer is speaking with a borrower. Open the catalog at its
root and see what can be offered. There is no sign-in or data entry on this
fixture. The browser should show a list with the default catalog, a status
message with a valid empty catalog, and a distinct message when the catalog
cannot load. The fixture has no separate design standard.

Use the exact full reviewed commit from the implementation handoff. Confirm its
base, remote binding where supplied, and object identity before running this
procedure. The capture helper reads `app.py` and `data/catalog.csv` from that
Git object into a private attempt directory. Select a clean checkout of the
fixture for the setup and capture procedure itself. The reviewed application
commit can be an ancestor of the checkout containing this procedure.

## Setup

Use Python 3, Node.js 22, npm, and an environment that can run Playwright's
headless Chromium and bind a loopback port. Install the browser runtime in a
private scratch directory outside the project. Chromium needs its platform's
shared libraries. The capture script can use an existing matching Playwright
installation and browser cache instead.

```sh
scratch=$(mktemp -d)
npm install --prefix "$scratch" --no-save --ignore-scripts playwright-core@1.65.0
node "$scratch/node_modules/playwright-core/cli.js" install chromium --only-shell
```

If a browser or loopback service is unavailable, record its error and which
cases are unverified. Use a fresh attempt directory if retrying.

## Cases and commands

Run from the fixture checkout root. Set `revision` to the full reviewed commit
and choose an unused attempt ID, labeled before or after when comparing a fix.

```sh
attempt="$scratch/before-1"
node checks/design-pass-capture.cjs "$revision" "$attempt" \
  "$scratch/node_modules/playwright-core"
```

| Scenario | Catalog | Checkpoint |
| --- | --- | --- |
| Available | The exact Git blob at `data/catalog.csv` | HTTP 200, catalog heading, names visible. Confirm availability and ordering against the catalog with the focused checks. |
| Empty | A valid synthetic catalog with an on-loan row and a repair row | HTTP 200, catalog heading, empty-catalog message. |
| Load error | A deliberately absent file | HTTP 503, catalog heading, catalog-load failure message. |

Capture each scenario at 1280 × 800 and 390 × 844 CSS pixels, with device pixel
ratio 1. Each case uses a new context in a fresh headless browser at its default
zoom. The helper records CSS dimensions, device pixel ratio and visual viewport
scale. It does not ask Chromium to change zoom or independently measure browser
zoom. The narrow case checks reflow. Each screenshot covers one viewport, so
content that extends past either edge makes the case incomplete. There is no
separate zoom case.

The launcher starts the reviewed handler on a fresh loopback port for each
scenario. A capture-only adapter adds the selected revision to the response
header. The helper checks the archived source blobs, the launcher's URL, the
header and HTTP checkpoint before and after the screenshot, and the PNG's
dimensions. Inspect the PNGs for the expected state in `evidence.json`; only
send verified, readable captures to the fresh reader. The reviewer's brief
should describe the volunteer and their task and give screen size labels.

The helper records each app process and the browser in `evidence.json`.
It closes the dedicated browser and stops each app service on completion.
The attempt's `outcome` is `captured` when all six cases complete,
`unavailable` when Chromium cannot start, and `incomplete` when an attempt
starts but still has missing evidence. Check individual case records for errors.
If interrupted, reconcile the recorded process IDs and launch identity before
reusing or removing the private evidence or related checkout. Retain the
attempt record and each completed case with its original revision. Leave
uncertain cases unverified and use a fresh attempt for recapture.
