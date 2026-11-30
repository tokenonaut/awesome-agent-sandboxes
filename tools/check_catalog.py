"""Validate catalog sources, generated outputs and local Markdown links."""

import re
from urllib.parse import unquote, urlsplit

from build_catalog import outputs
from catalog_data import ROOT, load


def anchors(text):
    headings = re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)
    slugs = {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}
    return slugs | set(re.findall(r'<a (?:id|name)="([^"]+)"', text))


def main():
    resources, metadata = load()
    for name, contents in outputs(resources, metadata).items():
        if (ROOT / name).read_bytes() != contents.encode("utf-8"):
            raise SystemExit(f"Generated file is stale: {name}")
    documents = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"),
                 *(ROOT / "articles").glob("*.md"), *(ROOT / "benchmarks").rglob("*.md"),
                 *(ROOT / ".github/ISSUE_TEMPLATE").glob("*.md")]
    problems = []
    cached_anchors = {}
    for document in documents:
        for link in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            target = (document.parent / unquote(parsed.path)).resolve() if parsed.path else document
            if not target.is_relative_to(ROOT) or not target.is_file():
                problems.append(f"Missing local target in {document.name}: {link}")
            elif parsed.fragment:
                if target not in cached_anchors:
                    cached_anchors[target] = anchors(target.read_text(encoding="utf-8"))
                if unquote(parsed.fragment) not in cached_anchors[target]:
                    problems.append(f"Missing section in {document.name}: {link}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"OK: {len(resources)} resources, both catalogs current, local document links valid.")


if __name__ == "__main__":
    main()
