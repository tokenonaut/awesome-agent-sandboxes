"""Generate the Markdown and web catalogs from the same public sources."""

import argparse
import json
from collections import Counter

from catalog_data import ATLAS_OUTCOMES, CATEGORIES, CHECK_KINDS, FACETS, ROOT, load

GUIDE = "https://github.com/tokenonaut/awesome-agent-sandboxes/blob/main"
FIELD_LABELS = {"deployment": "Deployment", "interface": "Interface", "host": "Host requirements",
                "workloads": "Workloads"}


def availability(row):
    status = row["link_status"]
    if status in ("", "unverified"):
        return "Availability unverified"
    return f"HTTP {status} on {row['link_checked_on']}"


def coverage(row):
    if not row["passing_records"] and not row["failing_records"]:
        return "Outside the archived inventory"
    return f"{row['passing_records']} passing, {row['failing_records']} failing records"


def measurement_text(series):
    counts = f"n={series['n']}"
    if "succeeded" in series:
        counts += f", {series['succeeded']} succeeded"
    values = []
    for field in ("p50", "p95", "min", "max"):
        value = series.get(field + "_ms")
        if value is not None:
            number = f"{value:,.3f}".rstrip("0").rstrip(".")
            values.append(f"{field} {number} ms")
    return " · ".join([series["series"], counts, *values])


def atlas_card(row):
    result = row.get("atlas_result")
    if result is None:
        return None
    checks = []
    for kind, label in CHECK_KINDS.items():
        counts = result["checks"].get(kind)
        if counts:
            outcomes = ", ".join(f"{counts[status]} {status}"
                                 for status in ("pass", "fail", "blocked", "partial") if status in counts)
            checks.append(f"{label} ({outcomes})")
    return {"checked": result["checked"], "issue": result.get("issue"),
            "checks": checks, "measurements": [measurement_text(s) for s in result["measurements"]]}


def render_markdown(rows, metadata):
    counts = Counter(row["category"] for row in rows)
    groups = sorted(counts, key=str.casefold)
    lines = [
        "# Sandbox resource directory", "",
        f"{len(rows)} catalog entries. [Choose a Sandbox](docs/choosing.md) · "
        "[Atlas coverage](docs/atlas-coverage.md) · [Evidence](EVIDENCE.md) · [Contribute](CONTRIBUTING.md)", "",
        "Inclusion does not certify security. Historical records describe specific profiles. "
        "The separate startup table has 50 gVisor trials despite its zero inventory counters.", "",
        "Source availability describes an HTTP response on its recorded date. "
        "Setup and verified capabilities come from project documentation.", "", "## Contents", "",
    ]
    for group in groups:
        anchor = group.lower().replace(" ", "-")
        lines.append(f"- [{group}](#{anchor}) ({counts[group]})")
    for group in groups:
        lines.extend(["", f"## {group}", "", f"{counts[group]} entries. {CATEGORIES[group]}", ""])
        for row in rows:
            if row["category"] != group:
                continue
            key = row["id"]
            entry = metadata.get(key, {})
            lines.extend([f'<a name="resource-{key}"></a>', "", f"### {row['name']}", "",
                          f"{row['description']} [Project source]({row['url']})", "",
                          f"- Source availability: {availability(row)}.",
                          f"- Archived coverage: {coverage(row)}."])
            if row.get("atlas_status"):
                lines.append(f"- Atlas outcome: {ATLAS_OUTCOMES[row['atlas_status']]}.")
            result = atlas_card(row)
            if result:
                lines.extend(["", "**Atlas test results**", "", result["checked"]])
                if result["issue"]:
                    lines.extend(["", "Failure or limitation: " + result["issue"]])
                if result["checks"]:
                    lines.extend(["", " · ".join(result["checks"])])
                if result["measurements"]:
                    lines.extend(["", "<details><summary>Measurement records</summary>", ""])
                    lines.extend("- " + line for line in result["measurements"])
                    lines.extend(["", "</details>"])
                else:
                    lines.extend(["", "No additional structured timing series in this atlas extract."])
                lines.append("")
            if entry:
                for field, label in FIELD_LABELS.items():
                    value = ", ".join(entry.get(field, ())) or "Unknown"
                    lines.append(f"- {label}: {value}.")
                if entry.get("host_notes"):
                    lines.append(f"- Host details: {entry['host_notes']}")
                lines.append(f"- Isolation: {entry.get('isolation', 'Unknown')}.")
                setup = entry.get("getting_started")
                sources = ", ".join(f"[Source {i}]({url})" for i, url in enumerate(entry["sources"], 1))
                lines.append(f"- Documentation reviewed {entry['verified_on']}. {sources}.")
                lines.append(f"- [Official setup]({setup})." if setup else "- Official setup: Unknown.")
            else:
                lines.append("- Selection metadata and official setup: Unknown.")
            lines.append("")
    lines.extend(["## Source availability", "", "Recorded response totals: "
                  + ", ".join(f"{count} × {status}" for status, count in
                              sorted(Counter(row["link_status"] or "unverified" for row in rows).items()))
                  + ".", "", "[Measurement notes](METHODOLOGY.md) · [License](LICENSE.md)", ""])
    return "\n".join(lines)


def render_web(rows, metadata):
    resources = []
    for row in rows:
        key = row["id"]
        resources.append({
            **{field: row[field] for field in ("id", "name", "category", "description", "url")},
            "availability": availability(row),
            "coverage": coverage(row),
            "atlas_status": row.get("atlas_status"),
            "atlas_result": atlas_card(row),
            "metadata": metadata.get(key, {}),
            "catalog_url": f"{GUIDE}/CATALOG.md#resource-{key}",
        })
    payload = {"atlas_outcomes": ATLAS_OUTCOMES, "categories": CATEGORIES, "labels": FIELD_LABELS, "facets": FACETS, "resources": resources}
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def outputs(rows, metadata):
    ordered = sorted(rows, key=lambda row: (row["name"].casefold(), row["id"]))
    return {"CATALOG.md": render_markdown(ordered, metadata),
            "pages/catalog.json": render_web(ordered, metadata)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, result in outputs(*load()).items():
        target = ROOT / name
        encoded = result.encode("utf-8")
        if args.check:
            if not target.is_file() or target.read_bytes() != encoded:
                raise SystemExit(f"{name} is stale. Run python tools/build_catalog.py.")
        else:
            target.write_bytes(encoded)
    print("Markdown and web catalogs match the canonical data.")


if __name__ == "__main__":
    main()
