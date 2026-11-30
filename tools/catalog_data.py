"""Load and validate the canonical catalog and its reviewed metadata."""

import csv
import json
import math
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
HEADERS = ("id", "name", "category", "url", "description", "passing_records",
           "failing_records", "link_checked_on", "link_status")
CATEGORIES = {
    "Agent development tools": "Frameworks and tools used to build or run agents.",
    "Container runtimes": "Runtimes that launch and isolate container workloads.",
    "Execution services and orchestration": "Services and controllers that coordinate execution environments.",
    "Historical projects": "Projects retained for historical context.",
    "Language runtimes and WebAssembly": "Embedded language engines and WebAssembly runtimes.",
    "Linux isolation primitives": "Kernel mechanisms and interfaces for Linux isolation.",
    "macOS and desktop environments": "Desktop and macOS execution environments.",
    "Managed execution services": "Hosted services that provide execution environments.",
    "MicroVM tools": "Tools for creating or operating small virtual machines.",
    "Process sandbox tools": "Tools that constrain individual processes or commands.",
    "Unikernels and confidential computing": "Specialized guest systems and protected computation.",
    "Virtualization libraries and building blocks": "Components for embedding or assembling virtualization.",
    "Windows isolation": "Windows execution and isolation mechanisms.",
}
FACETS = {
    "deployment": ("Embedded", "Local tool", "Managed service", "Self-hosted"),
    "interface": ("CLI", "HTTP API", "Kubernetes API", "Library", "OCI runtime"),
    "host": ("Docker", "Hardware virtualization", "Kubernetes", "Linux", "Linux user namespaces", "macOS"),
    "workloads": ("Code submissions", "Container commands", "Kubernetes sandboxes", "Local commands", "Wasm extensions"),
}
METADATA_FIELDS = {*FACETS, "isolation", "host_notes", "getting_started", "sources", "verified_on"}


def https_url(value):
    if not isinstance(value, str) or any(char.isspace() for char in value):
        return False
    try:
        parts = urlsplit(value)
        return parts.scheme == "https" and bool(parts.hostname) and parts.username is None
    except ValueError:
        return False


def iso_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(rows, inventory, metadata):
    ids, names = set(), set()
    for row in rows:
        key = row["id"]
        require(None not in row and all(value is not None for value in row.values()), "Malformed CSV row")
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key), f"Invalid ID: {key}")
        require(key not in ids, f"Duplicate ID: {key}")
        name = row["name"].strip().casefold()
        require(name and name not in names and row["description"].strip(), f"Missing or duplicate entry: {key}")
        require(row["category"] in CATEGORIES and https_url(row["url"]), f"Invalid category or URL: {key}")
        status = row["link_status"]
        checked = row["link_checked_on"]
        require(status in ("", "unverified") or re.fullmatch(r"[1-5][0-9]{2}", status), f"Invalid status: {key}")
        require(iso_date(checked) if checked or status not in ("", "unverified") else True, f"Invalid date: {key}")
        counts = (row["passing_records"], row["failing_records"])
        require(all(not value or re.fullmatch(r"[0-9]+", value) for value in counts), f"Invalid counters: {key}")
        archived = inventory.get(name, inventory.get(key))
        require(counts == (archived or ("", "")), f"Historical counters must match the inventory; new entries must leave them blank: {key}")
        ids.add(key)
        names.add(name)
    require(isinstance(metadata, dict) and metadata.keys() <= ids, "Unknown metadata resource ID")
    for key, entry in metadata.items():
        require(isinstance(entry, dict) and entry.keys() <= METADATA_FIELDS, f"Unknown metadata fields: {key}")
        require(iso_date(entry.get("verified_on")), f"Missing verification date: {key}")
        sources = entry.get("sources")
        require(isinstance(sources, list) and sources and all(https_url(url) for url in sources), f"Missing valid sources: {key}")
        if "getting_started" in entry:
            require(https_url(entry["getting_started"]), f"Invalid setup URL: {key}")
        for field in ("isolation", "host_notes"):
            if field in entry:
                require(isinstance(entry[field], str) and entry[field].strip(), f"Invalid {field} note: {key}")
        for field, options in FACETS.items():
            if field in entry:
                values = entry[field]
                require(isinstance(values, list) and bool(values)
                        and all(value in options for value in values)
                        and len(set(values)) == len(values), f"Invalid {field}: {key}")


ATLAS_OUTCOMES = {
    "executed_bounded_pass": "Scoped runtime test passed",
    "executed_bounded_failure": "Scoped runtime test failed",
    "blocked_current_pc_capability": "Blocked by host capabilities",
    "source_review_only": "Source review only",
    "not_attempted": "Execution not attempted",
    "component_only": "Component only",
    "setup_failure": "Setup failed",
}


CHECK_KINDS = {
    "preflight": "Prerequisites", "runtime_lifecycle": "Runtime lifecycle",
    "runtime_security": "Scoped policy checks", "performance": "Performance",
    "component": "Components", "runtime_component": "Runtime components",
    "snapshot": "Snapshots", "harness_validation": "Test fixture",
    "source_review": "Source review", "setup_failure": "Setup attempts",
}


def validate_result(key, result, expected_count):
    require(isinstance(result, dict) and isinstance(result.get("checked"), str)
            and result["checked"].strip(), f"Missing atlas result: {key}")
    require("issue" not in result or isinstance(result["issue"], str)
            and result["issue"].strip(), f"Invalid atlas issue: {key}")
    checks = result.get("checks")
    require(isinstance(checks, dict) and checks.keys() <= CHECK_KINDS.keys(),
            f"Invalid atlas checks: {key}")
    total = 0
    for counts in checks.values():
        require(isinstance(counts, dict) and counts
                and counts.keys() <= {"pass", "fail", "partial", "blocked"}
                and all(type(n) is int and n > 0 for n in counts.values()),
                f"Invalid check outcomes: {key}")
        total += sum(counts.values())
    require(total == expected_count, f"Atlas check count differs: {key}")
    require(isinstance(result.get("measurements"), list), f"Invalid measurement list: {key}")
    for series in result["measurements"]:
        require(isinstance(series, dict) and {"source", "series", "n"} <= series.keys()
                and series.keys() <= {"source", "series", "n", "succeeded", "min_ms",
                                      "max_ms", "p50_ms", "p95_ms"},
                f"Invalid measurement fields: {key}")
        require(all(isinstance(series[k], str) and series[k] for k in ("source", "series"))
                and type(series["n"]) is int and series["n"] >= 0,
                f"Invalid measurement identity or sample size: {key}")
        if "succeeded" in series:
            require(type(series["succeeded"]) is int and 0 <= series["succeeded"] <= series["n"],
                    f"Invalid success count: {key}")
        times = [series[k] for k in ("min_ms", "p50_ms", "p95_ms", "max_ms") if k in series]
        require(all(type(v) in (float, int) and math.isfinite(v) and v >= 0 for v in times)
                and times == sorted(times), f"Invalid timing: {key}")


def attach_atlas(rows, records, details):
    catalog = {row["id"]: row for row in rows}
    expected = {key for key, row in catalog.items() if row["passing_records"] != ""}
    require(isinstance(details, dict) and details.keys() == expected, "Atlas result IDs differ")
    seen = set()
    for record in records:
        key = record["id"]
        require(key in expected and key not in seen, f"Unexpected or duplicate atlas ID: {key}")
        status = record["execution_status"]
        require(status in ATLAS_OUTCOMES, f"Unknown atlas status: {key}")
        row = catalog[key]
        for field in ("passing_records", "failing_records"):
            require(row[field] == record[field], f"Atlas and inventory counts differ: {key}")
        for field in ("test_records", "component_records"):
            require(re.fullmatch(r"[0-9]+", record[field]), f"Invalid atlas count: {key}")
        validate_result(key, details[key], int(record["test_records"]))
        row["atlas_result"] = details[key]
        row["atlas_status"] = status
        seen.add(key)
    require(expected == seen, "Archived inventory and atlas IDs differ")


def load(root=ROOT):
    with (root / "data/resources.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        require(tuple(reader.fieldnames or ()) == HEADERS, "Invalid resources.csv headers")
        rows = list(reader)
    with (root / "data/inventory.csv").open(encoding="utf-8", newline="") as stream:
        inventory = {row["candidate"].casefold(): (row["passing_records"], row["failing_records"])
                     for row in csv.DictReader(stream)}
    metadata = json.loads((root / "data/resource-metadata.json").read_text(encoding="utf-8"))
    validate(rows, inventory, metadata)
    details = json.loads((root / "data/atlas-results.json").read_text(encoding="utf-8"))
    with (root / "data/atlas-coverage.csv").open(encoding="utf-8", newline="") as stream:
        attach_atlas(rows, csv.DictReader(stream), details)
    return rows, metadata
