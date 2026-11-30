# Contributing

A correction, a missing resource or a different result on your machine can make this guide more useful. Open a GitHub issue and include whatever evidence you have. You can suggest a change without running the project or writing code.

## Choose a contribution

| Contribution | What helps the reviewer |
|---|---|
| [Report a correction](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=correction.md) | The location, proposed correction and primary source |
| [Suggest a resource](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=resource.md) | Official URL, its purpose and a fitting category |
| [Share an experiment](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=experiment.md) | Workload, environment, command, results and failures |

Include any affiliation with the project being described. Discuss the observation and test conditions respectfully. If an experiment differs from an earlier result, record both environments so readers can investigate.

## Update the catalog

Edit `data/resources.csv`, then regenerate both catalogs. Reviewed selection metadata is optional. See the [schema and evidence rules](docs/catalog-data.md).

```sh
python tools/build_catalog.py
python tools/check_catalog.py
```

Use a stable unique ID, an official HTTPS source and a short description. Reuse a category when it fits. Fill in the source check date and observed HTTP status, or use `unverified`.

Leave passing and failing record counts empty for a newly suggested project. The existing counts come from a dated research snapshot. A new experiment belongs in its own report with a link to its data.

The generated CATALOG.md is committed so readers can browse it on GitHub. You can submit a CSV-only change and ask a maintainer to regenerate it.

## Share measurements

Start with the [Docker startup protocol](benchmarks/startup/README.md), or describe the protocol you used. Include runtime version, image digest, host, cache state, timing boundaries, sample count and per-trial failures. State which parts were observed and which remain open.

For a pull request, place a new report and its data in a named directory under `community/`. Link it from your issue or PR. Run reports can be short, and incomplete or failing runs are welcome. For an issue-only contribution, attach the data directly or link to a public artifact.

Include only the fields needed to reproduce the experiment. Inspect logs for credentials and private endpoint details before attaching them.

## Review and credit

Maintainers check source identity, description accuracy and relevance to agent execution. Measurement reviews also check units, trial counts and the aggregation command. An uncertain observation can be published with its scope and open questions.

Corrected measurements receive a dated explanation in the affected article and a link to the replacement data. Keep the earlier observation identifiable so readers can follow the correction.

Tell us how you want to be credited in an experiment report. Git records attribution for code and catalog contributions. Contributions use the terms in [LICENSE.md](LICENSE.md).

## Local checks

Python 3.11 or later is sufficient for catalog validation, recounting and runner tests.

```sh
python tools/build_catalog.py --check
python tools/check_catalog.py
python tools/recount.py
python -m unittest discover -s tests
node --test tests/test_catalog_filters.cjs
```

The runner tests simulate Docker responses. To redraw the startup figure, install `matplotlib` and run `python tools/plot_startup.py`.
