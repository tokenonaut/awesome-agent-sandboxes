# Awesome Agent Sandboxes

**A Tokenonaut field guide to agent execution environments.**

[Tokenonaut](https://tokenonaut.com) · Research · Exploring the limits of AI infrastructure.

I follow the work an agent needs to finish, from running a command to recovering a workspace. Start with the workload, compare requirements and evidence, then open the project’s setup guide.

[Choose a Sandbox](docs/choosing.md) · [Browse the Catalog](CATALOG.md) · [Read the Research](#five-engineering-questions) · [Open the interactive field guide](https://tokenonaut.com/awesome-agent-sandboxes/)

Catalog inclusion does not certify security. Historical measurements describe specific recorded profiles.

The catalog covers all 185 solutions in the November 29 Sandbox Atlas. Search by project, category or workload. Select **Compare** on up to three cards to see their documented requirements and atlas results side by side. The atlas has runtime observations for 142 candidates. [Atlas outcomes and data](docs/atlas-coverage.md)

![Atlas outcomes for 185 candidates: 125 scoped runtime passes, 20 host blocks, 17 scoped runtime failures, 10 source reviews, 7 unattempted, 4 component-only and 2 setup failures.](assets/atlas-outcomes.png)

[Browse by atlas outcome](https://tokenonaut.com/awesome-agent-sandboxes/#catalog) · [Download the outcome counts by candidate](data/atlas-coverage.csv)

## Evidence you can inspect

I published 550 trials recorded on my Ryzen 7 9800X3D workstation under WSL2. Ten profiles measure startup through the first Python result. IronClaw measures a full one-shot tool call. The report includes per-trial timings, hardware, driver boundaries and a reproducible recount. [Read the workstation benchmark](community/ryzen-9800x3d-wsl2/README.md)

The other research extracts have varying levels of provenance. [The evidence register](EVIDENCE.md) identifies each gap. The catalog's recorded outcomes are heterogeneous coverage counters.

## Five engineering questions

| Article | Decision it supports |
|---|---|
| [185 sandbox candidates: what a passing run actually tells you](articles/01-inventory.md) | Which evidence belongs in your shortlist |
| [Sandbox startup latency: stop the clock at the result your agent needs](articles/02-startup.md) | Which endpoint belongs in a latency budget |
| [Agent fan-out latency: measure the last result](articles/03-fanout.md) | How to measure a group of tool calls |
| [File rollback is only one part of agent recovery](articles/04-rollback.md) | Which state must be checked after recovery |
| [A field named create_ms can include the whole job](articles/05-readiness.md) | How to distinguish readiness from completion |

## How long until the first Python result?

![Cumulative p95 from create to verified Python output, 50 fresh instances per profile. Local Docker 354 ms, Kubernetes agent-sandbox 1,701 ms and Docker with Kata 7,159 ms on one Ryzen 7 9800X3D WSL2 host.](assets/workstation-python-p95.png)

The clock starts before creation and stops after the Python process returns its first verified output. All ten profiles used local images or root filesystems. IronClaw timed a full tool call including teardown and has its own table in the report. [Trial rows and conditions](community/ryzen-9800x3d-wsl2/README.md) · [Render the two figures](tools/plot_readme.py)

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

The [contribution guide](CONTRIBUTING.md) and [Share an experiment](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=experiment.md) describe how to submit a correction or a run. Include configuration, versions, failures and the event your caller waits for.

## Contribute

[Suggest a resource](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=resource.md) · [Report a correction](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=correction.md) · [Share an experiment](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=experiment.md)

## License

Code in tools and tests retains the supplied MIT license. Articles, documentation, tables and original figures retain the supplied CC BY 4.0 license. [Details](LICENSE.md)
