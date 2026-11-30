"""Recount the October 24 workstation trials using Python's standard library."""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "community" / "ryzen-9800x3d-wsl2"
METRICS = ("create_ms", "exec_ready_ms", "first_code_run_ms", "tool_exec_ms")
FIELDS = ("profile", "index", "success", *METRICS)


def percentile(rows, field, percent):
    values = sorted(float(row[field]) for row in rows if row["success"] == "true")
    return f"{values[math.ceil(len(values) * percent / 100) - 1]:,.1f}"


def project(profile, record):
    return dict(profile=profile, index=str(record["index"]),
                success=json.dumps(record["success"]),
                **{field: str(record.get(field, "")) for field in METRICS})


def recount(originals=None):
    sources = json.loads((REPORT / "sources.json").read_text(encoding="utf-8"))
    with (REPORT / "trials.csv").open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames) != FIELDS:
            raise ValueError("Unexpected trial columns")
        trials = list(reader)
    if {r["profile"] for r in trials} != set(sources):
        raise ValueError("Trial and manifest profiles differ")
    report = (REPORT / "README.md").read_text(encoding="utf-8")
    for profile, source in sources.items():
        rows = [r for r in trials if r["profile"] == profile]
        if [int(r["index"]) for r in rows] != list(range(source["count"])):
            raise ValueError(f"{profile}: trial indices differ from the manifest")
        if originals:
            raw = (originals / source["file"]).read_bytes()
            if hashlib.sha256(raw).hexdigest() != source["sha256"]:
                raise ValueError(f"{profile}: original checksum differs")
            if rows != [project(profile, json.loads(line)) for line in raw.splitlines()]:
                raise ValueError(f"{profile}: timing projection differs")
        fields = METRICS[-1:] if profile == "ironclaw" else METRICS[:3]
        for row in rows:
            if row["success"] not in ("true", "false"):
                raise ValueError(f"{profile}: invalid trial outcome")
            times = [float(row[k]) for k in fields if row[k]]
            if (any(not math.isfinite(t) or t < 0 for t in times)
                    or times != sorted(times)
                    or (row["success"] == "true" and len(times) != len(fields))
                    or any(row[k] for k in METRICS if k not in fields)):
                raise ValueError(f"{profile}: invalid clock boundaries")
        successful = sum(r["success"] == "true" for r in rows)
        columns = [f"`{profile}`", f"{successful}/{len(rows)}"]
        if profile == "ironclaw":
            columns.extend(percentile(rows, "tool_exec_ms", p) for p in (50, 95))
        else:
            columns.extend([percentile(rows, "create_ms", 95),
                            percentile(rows, "exec_ready_ms", 50),
                            percentile(rows, "exec_ready_ms", 95),
                            percentile(rows, "first_code_run_ms", 95)])
        line = "| " + " | ".join(columns) + " |"
        if line not in report.splitlines():
            raise ValueError(f"Report differs from trials: {line}")
        print(line)
    with (ROOT / "data" / "startup.csv").open(encoding="utf-8", newline="") as file:
        legacy = list(csv.DictReader(file))
    archived = {(r["runtime"], r["index"]): tuple(r[k] for k in METRICS[:3]) for r in legacy}
    recovered = {(r["profile"], r["index"]): tuple(r[k] for k in METRICS[:3])
                 for r in trials if r["profile"] in ("gvisor", "kata")}
    if len(legacy) != 100 or archived != recovered:
        raise ValueError("The published gVisor/Kata extract differs from the original timing fields")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--originals", type=Path, help="directory containing the original JSONL files")
    recount(parser.parse_args().originals)
