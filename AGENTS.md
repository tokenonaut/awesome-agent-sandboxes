# Agent instructions

## Tokenonaut language, identity and development rules

Write repository-owned prose in English, including documentation, comments, captions, templates, commit messages and reports. Preserve original evidence, third-party data, identifiers and protocol values.

Tokenonaut is an independent traveler through AI infrastructure. Use “I” for the traveler and keep the tagline “Exploring the limits of AI infrastructure.” The route covers GPUs, inference engines, Kubernetes and agents. This repository is a stop in Research. The other editorial categories are Lab, Radar, Benchmarks and Logs. Read the [canonical lore](https://github.com/tokenonaut/tokenonaut/blob/main/docs/brand/LORE.md) before changing brand-facing copy. Use ordinary engineering terms for methods, code and metrics.

This catalog helps engineers shortlist execution environments for a workload. Start with the [workload guide](docs/choosing.md). Follow the [measurement notes](METHODOLOGY.md) and [evidence register](EVIDENCE.md) when describing results. Recounting archived CSVs verifies arithmetic. Catalog entries document candidates, and heterogeneous pass counts describe coverage. A security assessment or cross-runtime comparison requires its own supporting evidence.

Identify primary-source facts, third-party measurements, Tokenonaut measurements and hypotheses. For a new measurement, record hardware, versions, workload, clock boundaries, units, failures and accessible per-trial data. Retain missing metadata and conflicting observations. Distinguish planned work, implementation, testing, merge and release.

Check the Git root, remote and existing edits before writing. Preserve unrelated work and use separate worktrees for parallel writers. Keep private paths, credentials and orchestration files outside public changes. Use existing tools and keep technical identifiers literal.

Follow [Contributing](CONTRIBUTING.md) for catalog edits, experiment reports and checks. For substantive changes, report the question, scope, revision, files, checks run, observations, limits and next verification. For presentation changes, inspect rendering, links, anchors, image descriptions, narrow layouts and themes. Review the profile and website listings when introducing a public project.

## Catalog and Pages

Edit `data/resources.csv` and the optional `data/resource-metadata.json`. Follow the [schema](docs/catalog-data.md). Cite official sources and review dates for documented capabilities. Use unknown for missing evidence and leave new historical counters empty. Keep stable IDs, resource anchors and category links.

Update README and the Pages introduction together. Keep navigation labels literal and article navigation consistent. Treat the article files as the source for prose. Reuse approved Tokenonaut design-kit artwork and colors.

Build the Pages artifact with `python tools/build_pages.py _site`. Include all local HTML, stylesheet, script, data and image dependencies in the artifact. Verify the site under `/awesome-agent-sandboxes/`.

Use Python 3.11 or later. Run `python tools/build_catalog.py --check`, `python tools/check_catalog.py`, `python tools/recount.py` and `python -m unittest discover -s tests -v`. Run `node --test tests/test_catalog_filters.cjs` for the web filters. Report source review, browser inspection, unit tests and live runtime experiments as separate checks.
