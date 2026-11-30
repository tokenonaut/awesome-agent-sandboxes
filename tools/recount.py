"""Print the measurements cited in the five Tokenonaut sandbox articles."""

import csv
from collections import Counter
from math import ceil
from pathlib import Path
from statistics import median


DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def p95(values):
    ordered = sorted(values)
    return ordered[ceil(len(ordered) * 0.95) - 1]


def inventory():
    rows = read("inventory.csv")
    passing = sum(int(row["passing_records"]) > 0 for row in rows)
    only_fail = sum(int(row["failing_records"]) > 0 and int(row["passing_records"]) == 0
                    for row in rows)
    observed = passing + only_fail
    print(f"Inventory: {len(rows)} candidates, {observed} observed, {passing} with a pass, "
          f"{only_fail} failure only, {len(rows) - observed} without a runtime record.")


def startup():
    rows = read("startup.csv")
    for runtime in ("gvisor", "kata"):
        trials = [row for row in rows if row["runtime"] == runtime]
        print(f"{runtime} (n={len(trials)}), cumulative p95:")
        for key in ("create_ms", "exec_ready_ms", "first_code_run_ms"):
            print(f"  {key}: {p95(float(row[key]) for row in trials):,.0f} ms")


def judge0():
    rows = read("judge0.csv")
    serial = [row for row in rows if row["cohort"] == "serial"]
    burst = [row for row in rows if row["cohort"] == "burst"]
    latency = p95(int(row["accepted_ns"]) - int(row["submit_ns"]) for row in serial)
    first_submit = min(int(row["submit_ns"]) for row in burst)
    wall = max(int(row["accepted_ns"]) for row in burst) - first_submit
    spread = max(int(row["submit_ns"]) for row in burst) - first_submit

    events = Counter()
    for row in burst:
        events[int(row["task_begin_ns"])] += 1
        events[int(row["task_end_ns"])] -= 1
    durations = Counter()
    active = 0
    timestamps = sorted(events)
    for start, end in zip(timestamps, timestamps[1:]):
        active += events[start]
        durations[active] += end - start
    peak = max(durations)
    print(f"Judge0: serial n={len(serial)}, p95 {latency / 1e9:.3f} s. Burst n={len(burst)}, "
          f"submission spread {spread / 1e6:.3f} ms, last verdict {wall / 1e9:.3f} s, "
          f"{peak} tasks overlapped for {durations[peak] / 1e6:.0f} ms.")


def rollback():
    for row in read("rollback.csv"):
        print(f"Rollback {row['stage']}: target={row['target']}, added={row['added']}, "
              f"outside={row['outside']}.")


def cli():
    rows = read("cli.csv")
    for cohort in ("serial50", "concurrent5"):
        trials = [row for row in rows if row["cohort"] == cohort]
        ready = median(float(row["ready_ms"]) for row in trials)
        completed = median(float(row["completion_ms"]) for row in trials)
        holds = sorted({float(row["hold_seconds"]) for row in trials})
        print(f"CLI {cohort} (n={len(trials)}): median ready {ready:.1f} ms, "
              f"median completion {completed:.1f} ms, hold in seconds {holds}.")


if __name__ == "__main__":
    inventory()
    startup()
    judge0()
    rollback()
    cli()
