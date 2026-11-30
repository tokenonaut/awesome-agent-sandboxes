# Agent sandboxes: measure the operation your agent needs

**Tokenonaut Research · Edition 2026-11-30**

Choose an execution environment by its workload, isolation requirements and recovery contract. This repository pairs a directory of 185 candidates with five studies of archived experiment data.

[Read the Agent Sandboxes overview](https://tokenonaut.github.io/awesome-agent-sandboxes/). Start with [the five articles](#five-engineering-questions), [the workload guide](docs/choosing.md), or [the catalog](CATALOG.md).

## Evidence you can inspect

The data are field-level exports from October–November 2026 research. This edition checks the exported arithmetic and improves the interpretation. It contains no new runtime benchmark or security assessment.

Original raw logs, some component versions and several environment fields are missing. [The evidence register](EVIDENCE.md) identifies each gap. The catalog's recorded outcomes are heterogeneous coverage counters.

## Five engineering questions

| Article | Decision it supports |
|---|---|
| [185 sandbox candidates: what a passing run actually tells you](articles/01-inventory.md) | Which evidence belongs in your shortlist |
| [Sandbox startup latency: stop the clock at the result your agent needs](articles/02-startup.md) | Which endpoint belongs in a latency budget |
| [Agent fan-out latency: measure the last result](articles/03-fanout.md) | How to measure a group of tool calls |
| [File rollback is only one part of agent recovery](articles/04-rollback.md) | Which state must be checked after recovery |
| [A field named create_ms can include the whole job](articles/05-readiness.md) | How to distinguish readiness from completion |

## One result, with its conditions

![Historical Docker timing data. Three cumulative p95 endpoints, 50 trials per runtime. Images local; OS page cache retained.](assets/startup.png)

In the exported WSL2 series, p95 time to a completed echo is 276 ms for Docker + gVisor and 6,984 ms for Docker + Kata. These are two historical profiles with incomplete version metadata. [Conditions and limitations](articles/02-startup.md) · [100 trial rows](data/startup.csv)

The separate inventory has zero runtime counters for gVisor. Its relationship to the startup series is unresolved. Neither table has been changed to conceal that discrepancy.

## Check the arithmetic

Use Python 3.11 or later from this directory:

```sh
python tools/recount.py
python tools/check_catalog.py
python -m unittest discover -s tests -v
```

On Windows, replace `python` with `py -3`.

The first command recalculates published statistics. The second checks catalog structure and local document links. The tests simulate Docker's command interface; they do not run a sandbox.

[Measurement definitions](METHODOLOGY.md) · [Recount output](evidence/recount.txt) · [Data hashes](evidence/data-sha256.json)

## Collect new evidence

The [Docker startup protocol](benchmarks/startup/README.md) records fresh instances, echo completion and Python completion. It produces a new series, not an exact replay of the historical driver.

The [contribution guide](CONTRIBUTING.md) and [experiment template](.github/ISSUE_TEMPLATE/experiment.md) describe how to submit a correction or a run. Include configuration, versions, failures and the event your caller waits for.

## License

Code in tools and tests retains the supplied MIT license. Articles, documentation, tables and original figures retain the supplied CC BY 4.0 license. [Details](LICENSE.md)
