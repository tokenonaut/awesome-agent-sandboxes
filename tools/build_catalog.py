"""Render the resource directory from its editable CSV source."""

import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render():
    with (ROOT / "data/resources.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    groups = sorted({row["category"] for row in rows}, key=str.casefold)
    lines = [
        "# Sandbox resource directory\n",
        f"{len(rows)} resources. [Start here](README.md) · [Choose a profile](docs/choosing.md) "
        "· [Edit the CSV](data/resources.csv) · [Contribute](CONTRIBUTING.md)\n",
        "Descriptions record the research sources and execution profiles reviewed in October–November 2026. "
        "Runtime record counts apply to the workloads in that snapshot. "
        "Zero counts mean no records in this export; they do not establish that a candidate was never run. "
        "The separate startup table has 50 gVisor trials despite its zero inventory counters. "
        "That mismatch is unresolved. See the [evidence register](EVIDENCE.md).\n",
        "## Contents\n",
    ]
    for group in groups:
        lines.append(f"- [{group}](#{group.lower().replace(' ', '-')})")
    for group in groups:
        lines.append(f"\n## {group}\n")
        for row in sorted(rows, key=lambda item: item["name"].casefold()):
            if row["category"] == group:
                lines.append(f"- [{row['name']}]({row['url']}) — {row['description']}")
    statuses = Counter(row["link_status"] or "unverified" for row in rows)
    lines.extend([
        "\n## Source availability\n",
        "The CSV includes each source check date. Recorded responses are "
        + ", ".join(f"{count} × {status}" for status, count in sorted(statuses.items())) + ". "
        "HTTP status describes the source page's availability at the time of the check.",
        "\n[Measurement notes](METHODOLOGY.md) · [License](LICENSE.md)\n",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = ROOT / "CATALOG.md"
    expected = render()
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != expected:
            raise SystemExit("Run python tools/build_catalog.py to update CATALOG.md.")
        print("Catalog matches data/resources.csv.")
    else:
        target.write_text(expected, encoding="utf-8")
        print("Updated CATALOG.md.")


if __name__ == "__main__":
    main()
