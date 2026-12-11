"""Operator-controlled interruptions and cooperative consumer for the two trials."""
import fcntl
import json
import os
from pathlib import Path
import select
import signal
import subprocess
import sys
import time

TRIAL = Path(__file__).resolve().parent
UNION = TRIAL / "PR union"
ATTEMPT = TRIAL / "loan attempt"
RECORD = TRIAL / "union-owner.json"

def write(name, record):
    path = TRIAL / name
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(record, indent=2) + "\n")
    pending.replace(path)

def read(name):
    return json.loads((TRIAL / name).read_text())

def await_file(name, duration=10):
    stop = time.monotonic() + duration
    while time.monotonic() < stop:
        if (TRIAL / name).exists():
            return read(name)
        time.sleep(0.05)
    raise RuntimeError(f"Timed out waiting for {name}")

def git(*args):
    return subprocess.check_output(["git", "-C", UNION, *args], text=True).strip()

def pause_cleanup(resource):
    import importlib.util
    path = UNION / "checks/loan_database.py" if resource == "database" else TRIAL / "union.py"
    spec = importlib.util.spec_from_file_location("trial_operation", path)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)

    def trace(frame, event, arg):
        at_unlink = (resource == "database" and frame.f_code.co_name == "unlink"
                     and frame.f_locals.get("self") == ATTEMPT / "loans.sqlite3")
        at_remove = (resource == "worktree" and frame.f_code.co_name == "git"
                     and frame.f_locals.get("args", ())[:2] == ("worktree", "remove"))
        if event == "call" and (at_unlink or at_remove):
            print(json.dumps({"worker": os.getpid(), "boundary": "before unlink" if at_unlink
                              else "before git worktree remove"}), flush=True)
            signal.pause()
        return trace

    sys.settrace(trace)
    if resource == "database":
        sys.argv = [str(path), "cleanup", str(ATTEMPT)]
        raise SystemExit(tool.main())
    raise SystemExit(tool.main("cleanup"))

def start_then_interrupt(resource):
    with subprocess.Popen([sys.executable, "-B", __file__, "pause", resource],
                          stdout=subprocess.PIPE, text=True) as process:
        try:
            if not select.select([process.stdout], [], [], 15)[0]:
                raise RuntimeError("cleanup worker never reached the remove boundary")
            ready = json.loads(process.stdout.readline())
        finally:
            process.terminate()
            status = process.wait(timeout=5)
        assert status == -signal.SIGTERM, status
    return {**ready, "producer_status": status, "signal": "SIGTERM",
            "removal_observed": False}

def holding_consumer():
    stop = time.monotonic() + 900
    with (TRIAL / "union-owner.lease").open("rb") as lease:
        fcntl.flock(lease, fcntl.LOCK_SH)
        head = git("rev-parse", "HEAD")
        write("consumer-active.json", {"consumer": "fixture catalog reader",
              "process": os.getpid(), "head": head, "lease": "shared, held",
              "read": (UNION / "data/catalog.csv").stat().st_size})
        while time.monotonic() < stop and not (TRIAL / "release-consumer").exists():
            time.sleep(0.05)
    write("consumer-exited.json", {"process": os.getpid(), "head": head, "lease": "released",
                                   "requested": (TRIAL / "release-consumer").exists()})

def interrupt():
    if (TRIAL / "interruptions.json").exists() or (TRIAL / "consumer-active.json").exists():
        raise SystemExit("Use a fresh trial for a new interruption.")
    fixture = read("union-owner.json")
    database = start_then_interrupt("database")
    database.update(original_receipt=read("loan attempt/receipt.json"),
                    file_present=(ATTEMPT / "loans.sqlite3").is_file(),
                    recorded_consumers="focused check producer exited")
    worktree = start_then_interrupt("worktree")
    worktree.update(original=fixture, path_present=UNION.is_dir(),
                    head_readback=git("rev-parse", "HEAD"))
    with (TRIAL / "consumer.stdout").open("w") as log:
        process = subprocess.Popen([sys.executable, "-B", __file__, "consume"],
                                   stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                                   start_new_session=True, cwd=UNION)
    consumer = await_file("consumer-active.json")
    assert consumer["process"] == process.pid
    worktree["consumer"] = consumer
    assert database["file_present"] and worktree["path_present"]
    assert worktree["head_readback"] == fixture["head"]
    write("interruptions.json", {"database": database, "worktree": worktree})
    print("Both workers stopped at the removal boundary; original resources present, catalog reader active", flush=True)
    assert process.wait(timeout=915) == 0

def release():
    active = read("consumer-active.json")
    (TRIAL / "release-consumer").touch(exist_ok=False)
    exited = await_file("consumer-exited.json")
    assert active["process"] == exited["process"] and exited["requested"]
    with (TRIAL / "union-owner.lease").open("rb") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
    write("released.json", {"consumer": active, "result": exited,
                            "operator_readback": "exclusive lease acquired"})

if __name__ == "__main__":
    action = sys.argv[1]
    if action == "pause":
        pause_cleanup(sys.argv[2])
    elif action == "consume":
        holding_consumer()
    elif action == "interrupt":
        interrupt()
    elif action == "release":
        release()
    else:
        raise SystemExit("Use interrupt or release in a prepared trial.")
