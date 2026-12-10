const assert = require("node:assert/strict");
const { execFileSync, spawn } = require("node:child_process");
const { once } = require("node:events");
const fs = require("node:fs");
const path = require("node:path");
const readline = require("node:readline");

const [revision, destination, playwrightModule] = process.argv.slice(2);
if (process.argv.length !== 5 || !/^(?:[a-f0-9]{40}|[a-f0-9]{64})$/.test(revision)) {
  throw new Error("Usage: node capture.cjs FULL_GIT_COMMIT NEW_PRIVATE_DIRECTORY PLAYWRIGHT_CORE_MODULE");
}

const git = (...args) => execFileSync("git", args);
const checkout = fs.realpathSync(git("rev-parse", "--show-toplevel").toString().trim());
const output = path.join(fs.realpathSync(path.dirname(destination)), path.basename(destination));
const relative = path.relative(checkout, output);
assert(relative.startsWith(".." + path.sep), "Store evidence outside the project checkout");
assert.equal(git("rev-parse", "--verify", revision + "^{commit}").toString().trim(), revision);
fs.mkdirSync(output, { mode: 0o700 });

const widths = [
  { id: "desktop", width: 1280, height: 800 },
  { id: "phone", width: 390, height: 844 },
];
const states = [
  { id: "available", catalog: "catalog.csv", status: 200 },
  { id: "empty", catalog: "empty.csv", status: 200 },
  { id: "load-error", catalog: "missing.csv", status: 503 },
];
const evidence = {
  attempt: path.basename(output),
  revision,
  outcome: "incomplete",
  checkout,
  commonGitDir: git("rev-parse", "--path-format=absolute", "--git-common-dir").toString().trim(),
  persona: "Lending desk volunteer",
  fixtures: {},
  cases: states.flatMap(state => widths.map(viewport => ({
    id: state.id + "-" + viewport.id,
    catalog: state.catalog,
    expectedStatus: state.status,
    viewport,
    browserZoom: "Chromium default with a fresh profile; no zoom change requested",
    outcome: "incomplete",
  }))),
  resources: {},
};
const save = () => fs.writeFileSync(path.join(output, "evidence.json"), JSON.stringify(evidence, null, 2) + "\n");
save();

// The review uses committed bytes, never the tooling checkout's working copy.
const sourceFiles = { "app.py": "app.py", "data/catalog.csv": "catalog.csv" };
for (const [gitPath, localPath] of Object.entries(sourceFiles)) {
  const object = revision + ":" + gitPath;
  fs.writeFileSync(path.join(output, localPath), git("show", object), { mode: 0o400 });
  evidence.fixtures[localPath] = git("rev-parse", object).toString().trim();
}
const emptyCatalog = "id,name,status\nT001,Unavailable sample,on-loan\nT002,Inspection sample,repair\n";
fs.writeFileSync(path.join(output, "empty.csv"), emptyCatalog, { mode: 0o400 });
evidence.fixtures["empty.csv"] = emptyCatalog;
evidence.fixtures["missing.csv"] = "intentionally absent";
const verifyFiles = () => {
  for (const localPath of Object.values(sourceFiles)) {
    assert.equal(git("hash-object", "--no-filters", path.join(output, localPath)).toString().trim(),
      evidence.fixtures[localPath]);
  }
  assert.equal(fs.readFileSync(path.join(output, "empty.csv"), "utf8"), emptyCatalog);
  assert(!fs.existsSync(path.join(output, "missing.csv")));
};
verifyFiles();
save();

// This adapter adds only a revision header. Routing and response content come from
// the original app handler, imported from the verified copy above.
const server = `
from functools import partial
from http.server import HTTPServer
from pathlib import Path
import sys

from app import LendableToolsHandler

class BoundHandler(LendableToolsHandler):
    def end_headers(self):
        self.send_header("X-Tool-Library-Revision", sys.argv[1])
        super().end_headers()

with HTTPServer(("127.0.0.1", 0), partial(BoundHandler, catalog_path=Path(sys.argv[2]))) as httpd:
    print(f"http://127.0.0.1:{httpd.server_port}/", flush=True)
    httpd.serve_forever()
`;

async function capture(browser, url, record) {
  const { width, height } = record.viewport;
  const context = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1 });
  try {
    await context.route("**/*", route => route.request().url() === url ? route.continue() : route.abort());
    const page = await context.newPage();
    const response = await page.goto(url, { timeout: 10000 });
    const confirm = result => {
      assert.equal(result.url(), url);
      assert.equal(result.status(), record.expectedStatus);
      assert.equal(result.headers()["x-tool-library-revision"], revision);
    };
    confirm(response);
    record.observed = await page.evaluate(() => ({
      width: innerWidth,
      height: innerHeight,
      devicePixelRatio,
      visualViewportScale: visualViewport.scale,
      heading: document.querySelector("h1")?.textContent,
      names: Array.from(document.querySelectorAll("li"), item => item.textContent),
      message: document.querySelector("main p")?.textContent ?? null,
      horizontalOverflow: document.documentElement.scrollWidth > innerWidth,
      bodyHeight: document.documentElement.scrollHeight,
    }));
    assert.equal(record.observed.width, width);
    assert.equal(record.observed.height, height);
    assert.equal(record.observed.devicePixelRatio, 1);
    assert.equal(record.observed.visualViewportScale, 1);
    assert(!record.observed.horizontalOverflow, "Page extends beyond the viewport width");
    assert(record.observed.bodyHeight <= height, "Page extends below the viewport");
    assert(record.observed.heading?.trim(), "Missing catalog heading");
    if (record.catalog === "catalog.csv") {
      assert(record.observed.names.length > 0 && !record.observed.message, "Missing populated list");
    } else {
      assert(record.observed.names.length === 0 && record.observed.message?.trim(), "Missing status message");
    }

    const screenshot = await page.screenshot({ timeout: 10000 });
    confirm(await page.reload({ timeout: 10000 }));
    verifyFiles();
    assert.equal(screenshot.toString("hex", 0, 8), "89504e470d0a1a0a");
    assert.equal(screenshot.readUInt32BE(16), width);
    assert.equal(screenshot.readUInt32BE(20), height);
    record.artifact = record.id + ".png";
    fs.writeFileSync(path.join(output, record.artifact), screenshot);
    record.status = response.status();
    record.servedRevision = response.headers()["x-tool-library-revision"];
  } finally {
    await context.close();
  }
}

async function main() {
  let browser;
  try {
    evidence.resources.browser = "starting";
    save();
    const { chromium } = require(path.resolve(playwrightModule));
    browser = await chromium.launch({ args: ["--no-proxy-server"] });
    evidence.resources.browser = "running";
    evidence.chromium = browser.version();

    for (const state of states) {
      const resource = { status: "starting" };
      evidence.resources[state.id] = resource;
      save();
      const child = spawn("python3", ["-I", "-B", "-c", "import sys; sys.path.insert(0, '.')\n" + server,
        revision, state.catalog], { cwd: output, stdio: ["ignore", "pipe", "pipe"] });
      const stopped = once(child, "close");
      // A launch error also reaches the readiness wait below.
      stopped.catch(() => {});
      child.stderr.on("data", chunk => fs.appendFileSync(path.join(output, state.id + "-server.log"), chunk));
      const lines = readline.createInterface({ input: child.stdout });
      try {
        resource.pid = child.pid;
        resource.status = "running";
        save();
        const [url] = await Promise.race([
          once(lines, "line", { signal: AbortSignal.timeout(10000) }),
          stopped.then(() => { throw new Error("App exited before readiness"); }),
        ]);
        assert.match(url, /^http:\/\/127\.0\.0\.1:[0-9]+\/$/);
        for (const record of evidence.cases.filter(item => item.catalog === state.catalog)) {
          try {
            await capture(browser, url, record);
            record.outcome = "captured";
          } catch (error) {
            record.reason = error.message;
            process.exitCode = 1;
          }
          save();
        }
      } finally {
        lines.close();
        child.kill();
        try {
          await stopped;
          resource.status = "stopped";
        } catch {
          resource.status = "launch failed";
        }
        save();
      }
    }
  } finally {
    if (browser) {
      await browser.close();
      evidence.resources.browser = "stopped";
      save();
    }
  }
  if (evidence.cases.every(record => record.outcome === "captured")) {
    evidence.outcome = "captured";
    save();
  }
}

main().catch(error => {
  evidence.error = error.message;
  evidence.outcome = evidence.chromium ? "incomplete" : "unavailable";
  save();
  console.error(error.message);
  process.exitCode = 1;
});
