# Evidence register

Edition: 2026-11-30. Scope: reanalysis of supplied exports.

## Workstation evidence added December 1, 2026

I checked the original October 24 JSONL files and startup driver. All 300 timing values in the existing gVisor and Kata CSV match their original records. The publication adds 450 trials and records the original file hashes. The November review below describes its earlier evidence set. [Workstation results and verification](community/ryzen-9800x3d-wsl2/README.md)

## Atlas coverage

The [atlas coverage extract](docs/atlas-coverage.md) preserves the assigned execution outcome for each of the 185 catalog IDs. Its passing and failing runtime counts match the archived inventory for every candidate.

## What was checked

The five CSV datasets are byte-identical in the supplied research and catalog archives. The recount script reproduces the reported aggregate numbers. No live runtime experiment was performed during this editorial review.

The catalog in `data/resources.csv` is maintained separately from the five archived datasets. The catalog hash tracks the current editable file. The five archived dataset hashes retain their original values.

Evidence classes used here:

| Class | Meaning in this edition |
|---|---|
| Recalculated | Derived from the supplied CSV rows |
| Archive-reported | Described in the supplied methodology or articles |
| Upstream-documented | Described by a project in its official documentation |
| Proposed | A next test or engineering recommendation, not an observed result |

## Claim register

| ID | Claim and class | Available evidence | Missing evidence |
|---|---|---|---|
| INV-01 | 185 candidates; 142 observed; 136 with a pass; six failure-only; 43 with no record. Recalculated. | [inventory.csv](data/inventory.csv) | Per-operation records, versions and criteria |
| INV-02 | gVisor has zero counters but 50 rows in the startup table. Recalculated. | Inventory and [startup.csv](data/startup.csv) | A reconciliation between the two source collections |
| START-01 | Echo p95 is 276 / 6,984 ms, 50 rows per runtime. Recalculated. | Startup CSV and [recount.py](tools/recount.py) | Original JSONL, driver, gVisor/Kata versions, image digest |
| START-02 | Host, Docker and Python versions; local images; cache retained. Archive-reported. | Supplied methodology, retained in [METHODOLOGY.md](METHODOLOGY.md) | Original environment capture |
| FAN-01 | Serial p95 1.075 s; one burst 2.113 s; peak overlap four for 295 ms. Recalculated. | [judge0.csv](data/judge0.csv) | Driver, worker settings, polling interval, CPU model, version and images |
| FAN-02 | All tasks reached Accepted; task duration approximately 500 ms; two-vCPU worker. Archive-reported. | Supplied methodology | Original responses and raw stdout |
| RESTORE-01 | Preview leaves changed labels; restore produces baseline/absent/outside. Recalculated. | [rollback.csv](data/rollback.csv) | Original fixture bytes, hashes and command transcript |
| RESTORE-02 | nono 0.80.0 on WSL2. Archive-reported. | Supplied article and methodology | Binary hash, source commit and fuller environment |
| CLI-01 | Serial medians 30.6 / 34.8 ms; burst 42.6 / 448.1 ms. Recalculated. | [cli.csv](data/cli.csv) | Raw launch traces and original driver |
| CLI-02 | OpenInterpreter Rust 0.0.61; Linux; read-only path; no model call; create_ms means completion. Archive-reported. | Supplied article and methodology | CPU, kernel, binary hash, exact source commit |

## Original source identifiers

These identifiers preserve the source trail. The referenced originals are **not included** in this edition and are not presented as accessible evidence.

| Dataset | Original identifier recorded in the export |
|---|---|
| Inventory | November 29 edition of sandbox-research-closure-20261121.json |
| Startup | October 24 gvisor-fresh.jsonl and kata-fresh.jsonl |
| Judge0 | judge0-ce-warm-submit-50plus5-20261128.stdout |
| Rollback | nono-file-rollback-20261128c.json |
| CLI | oi-performance55.json, dated November 28 |

The wider source workspace was named agentic-sendbox-research. Its full contents were not supplied.

## Upstream references

These sources explain terminology and project identity. They do not validate the archived measurements or fill missing version fields.

| Reference | Used for |
|---|---|
| [gVisor documentation](https://gvisor.dev/docs/) | Application-kernel design and runsc integration |
| [Kata Containers repository](https://github.com/kata-containers/kata-containers) | VM-based runtime design |
| [Judge0 CE API](https://ce.judge0.com/) | In Queue, Processing and Accepted status names |
| [nono repository](https://github.com/nolabs-ai/nono) | Project identity |
| [OpenInterpreter repository](https://github.com/openinterpreter/openinterpreter) | Project identity |
| [Docker run reference](https://docs.docker.com/reference/cli/docker/container/run/) | Options used by the separate measurement protocol |

The first five references were opened during this review on 30 November 2026. Other catalog links retain their inherited check dates; this edition did not recheck all 185 destinations.

## Publication scope

The articles are suitable for publication as analysis of archived data with the limitations intact. They do not establish a current product ranking, a security certification or an independently reproduced benchmark.

For a fresh benchmark release, capture the missing environment fields, run the declared protocol and publish the raw output.
