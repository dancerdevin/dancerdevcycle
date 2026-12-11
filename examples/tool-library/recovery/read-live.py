"""Read a specifically bound private GitHub fixture. All provider calls are GET."""
import argparse
import json
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=("issue", "pulls", "verification"))
parser.add_argument("--repository", required=True, metavar="OWNER/REPO")
parser.add_argument("--repository-id", required=True, type=int)
parser.add_argument("--issue", type=int, help="Issue number for the issue observation")
args = parser.parse_args()
if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", args.repository):
    parser.error("expected a GitHub owner/repository")
if args.action == "issue" and (args.issue is None or args.issue < 1):
    parser.error("issue observation requires a positive --issue")
REPO = args.repository
REPO_ID = args.repository_id
PREFIX = f"repos/{REPO}"
URL = f"https://github.com/{REPO}.git"

def gh(path, pages=False):
    command = ["gh", "api", "--hostname", "github.com", "--method", "GET"]
    if pages:
        command += ["--paginate", "--slurp"]
    command.append(f"{PREFIX}/{path}")
    return json.loads(subprocess.check_output(command, text=True))

def objects(pages):
    return [item for page in pages for item in page]

def refs():
    return subprocess.check_output([
        "git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
        "ls-remote", "--refs", "origin", "refs/heads/*",
    ], text=True).splitlines()

def pick(row, *keys):
    return {key: row[key] for key in keys}

def source(ref):
    return pick(ref, "sha", "ref") | {"repository_id": (ref["repo"] or {}).get("id")}

def pull(row):
    return pick(row, "id", "node_id", "number", "state", "title", "body", "draft") | {
        "author": row["user"]["login"],
        "head": source(row["head"]),
        "base": source(row["base"]),
    }

provider = json.loads(subprocess.check_output(
    ["gh", "api", "--hostname", "github.com", "--method", "GET", PREFIX], text=True
))
remote = subprocess.check_output(["git", "remote", "get-url", "origin"], text=True).strip()
if (provider["id"], provider["full_name"], provider["private"], remote) != (REPO_ID, REPO, True, URL):
    raise SystemExit("Could not bind the private repository and fetch origin")

action = args.action
record = dict(repository=REPO, repository_id=REPO_ID, origin=remote)
if action == "issue":
    row = gh(f"issues/{args.issue}")
    record |= pick(row, "id", "node_id", "number", "title", "state")
    record["assignees"] = [item["login"] for item in row["assignees"]]
    record["labels"] = [item["name"] for item in row["labels"]]
    record["comments"] = [pick(item, "id", "body", "created_at") | {"author": item["user"]["login"]}
                          for item in objects(gh(f"issues/{args.issue}/comments?per_page=100", pages=True))]
elif action == "pulls":
    record["refs"] = refs()
    record["pulls"] = [pull(row) for row in objects(gh("pulls?state=all&per_page=100", pages=True))]
    record["inventory"] = "all pages, all states"
elif action == "verification":
    observed = []
    for row in objects(gh("pulls?state=open&per_page=100", pages=True)):
        number = row["number"]
        sha = row["head"]["sha"]
        checks = gh(f"commits/{sha}/check-runs?filter=all&per_page=100", pages=True)
        observed.append({
            "pull": pull(row),
            "reviews": [pick(review, "id", "state", "commit_id") for review in
                        objects(gh(f"pulls/{number}/reviews?per_page=100", pages=True))],
            "check_runs": [pick(check, "id", "name", "head_sha", "status", "conclusion")
                           for page in checks for check in page["check_runs"]],
            "statuses": [pick(status, "id", "context", "state") for status in
                         objects(gh(f"commits/{sha}/statuses?per_page=100", pages=True))],
        })
    record["observed"] = observed
print(json.dumps(record, indent=2))
