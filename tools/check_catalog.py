"""Validate catalog entries and local Markdown links using the standard library."""

import csv
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


def anchors(text):
    headings = re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)
    return {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}


def main():
    with (ROOT / "data/resources.csv").open(encoding="utf-8", newline="") as source:
        resources = list(csv.DictReader(source))
    catalog = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
    problems = []
    for key in ("id", "name"):
        if len({row[key] for row in resources}) != len(resources):
            problems.append(f"Duplicate resource {key}")
    for row in resources:
        entry = f"- [{row['name']}]({row['url']}) — {row['description']}"
        if catalog.count(entry) != 1:
            problems.append(f"Catalog entry differs from CSV: {row['id']}")
        if urlsplit(row["url"]).scheme != "https":
            problems.append(f"Expected HTTPS source: {row['id']}")
        if row["category"] not in re.findall(r"^## (.+)$", catalog, re.MULTILINE):
            problems.append(f"Missing category: {row['id']}")

    documents = [ROOT / name for name in (
        "README.md", "CATALOG.md", "CONTRIBUTING.md", "METHODOLOGY.md", "LICENSE.md", "EVIDENCE.md",
        "docs/choosing.md", "benchmarks/startup/README.md",
    )]
    documents.extend((ROOT / "articles").glob("*.md"))
    for document in documents:
        text = document.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            parsed = urlsplit(link)
            if parsed.scheme:
                continue
            target = (document.parent / unquote(parsed.path)).resolve() if parsed.path else document
            if not target.is_relative_to(ROOT) or not target.is_file():
                problems.append(f"Missing or external local target in {document.name}: {link}")
            elif parsed.fragment and parsed.fragment not in anchors(target.read_text(encoding="utf-8")):
                problems.append(f"Missing section in {document.name}: {link}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"OK: {len(resources)} resources, matching catalog entries and local document links.")


if __name__ == "__main__":
    main()
