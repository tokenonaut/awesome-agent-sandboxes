# Catalog data

Edit [resources.csv](../data/resources.csv) for a candidate's stable ID, display name, category, project URL and description. Keep IDs after renames. Use lowercase letters, digits and hyphens. The Markdown and web catalogs publish a `resource-<id>` anchor. Keep existing category headings so inbound links continue to work.

Leave historical counters empty for newly listed projects. Existing counters come from the separate 185-candidate [archived inventory](../data/inventory.csv). A zero means the archive contains no records for that counter. An empty field means the listing has no archived inventory row. A source HTTP status and check date record page availability. An HTTP response establishes neither a technical capability nor project maintenance status.

[resource-metadata.json](../data/resource-metadata.json) holds optional selection profiles for reviewed candidates. Each key is a catalog ID. Each record has a `verified_on` date in YYYY-MM-DD format and a nonempty `sources` array of official HTTPS URLs supporting its fields.

| Field | Optional value |
|---|---|
| `deployment` | Embedded, Local tool, Managed service, Self-hosted |
| `interface` | CLI, HTTP API, Kubernetes API, Library, OCI runtime |
| `host` | Docker, Hardware virtualization, Kubernetes, Linux, Linux user namespaces, macOS |
| `workloads` | Code submissions, Container commands, Kubernetes sandboxes, Local commands, Wasm extensions |
| `host_notes` | Documented versions, prerequisites or profile caveats |
| `isolation` | Short text describing the mechanism and relevant profile |
| `getting_started` | Official HTTPS setup URL |

The four filter fields are arrays of distinct values. Multiple host values can represent requirements or supported profiles. Check the linked setup guide for exact combinations, versions, and prerequisites. An omitted field appears as **Unknown**, meaning the catalog has no verified value for it. Treat unsupported as a documented exclusion. Inclusion does not certify security. Documented mechanisms, historic runtime coverage and fresh measurements have different evidence in the [evidence register](../EVIDENCE.md).

The dated [atlas extract](../data/atlas-coverage.csv) joins by stable ID. Its coverage is described in the [atlas notes](atlas-coverage.md). New listings outside the archived inventory have no atlas outcome.

The builder renders both catalogs. Commit the outputs along with source edits. Run these commands from the repository root with Python 3.11 or later.

```sh
python tools/build_catalog.py
python tools/build_catalog.py --check
python tools/check_catalog.py
python tools/build_pages.py _site
```
