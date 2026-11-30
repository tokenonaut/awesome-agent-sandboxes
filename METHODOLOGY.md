# Measurement notes

**Edition 2026-11-30: review of archived exports.** Environment and success descriptions below are inherited source reports. This edition verified the arithmetic in the supplied tables. Original raw logs and several runtime versions are absent. No new runtime experiment was performed. See the [evidence register](EVIDENCE.md). The [December workstation report](community/ryzen-9800x3d-wsl2/README.md) verifies the October startup extract against the original JSONL files and documents the driver clock boundaries.

The gVisor inventory row has zero counters while the separate startup table contains 50 gVisor trials. This unresolved difference limits the inventory to its own exported counters.

The public tables are field-level extracts from saved lab observations. The recount script uses only these tables. Recounting a result reproduces its arithmetic. Measuring another machine requires fresh trials with the clock boundaries and workload described below.

For a new Docker measurement, use the [startup protocol and runner](benchmarks/startup/README.md). It records its own protocol identifier and environment. Use the [Share an experiment](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=experiment.md) to submit a repeat or a differing outcome.

| Table | Source record in the research archive | Selection and units |
|---|---|---|
| [inventory.csv](data/inventory.csv) | November 29 edition of `sandbox-research-closure-20261121.json`, candidate rows | One row per candidate. The two integers count passing and failing runtime records. Count a candidate once if either is positive. Component coverage, security checks and individual workloads are outside this table. |
| [startup.csv](data/startup.csv) | October 24 `gvisor-fresh.jsonl` and `kata-fresh.jsonl` | All 50 recorded trials per runtime succeeded. Each time is cumulative milliseconds from the driver's monotonic start before create. Columns end at create return, echo completion and Python completion. |
| [judge0.csv](data/judge0.csv) | November 28 `judge0-ce-warm-submit-50plus5-20261128.stdout`, warm series | 50 serial trials and one five-submission burst on the same warmed stack, excluding one warm-up. All reached Accepted. Times are nanoseconds. Each cohort has a client clock starting at its first submission and a task clock starting at its first task entry. Compare timestamps within one clock and cohort. |
| [rollback.csv](data/rollback.csv) | November 28 `nono-file-rollback-20261128c.json` | Three observed states. Original fixture byte strings are mapped to stable labels: baseline, changed and outside. An absent file is marked explicitly. |
| [cli.csv](data/cli.csv) | November 28 `oi-performance55.json` | All 55 recorded executions completed successfully. Times are milliseconds from process launch. The source field `create_ms` maps to `completion_ms`. The payload hold is in seconds. |

## Startup conditions

The host ran Windows 11 and WSL 2.6.3.0, with Ubuntu 24.04.4, kernel 6.6.87.2 and a Ryzen 7 9800X3D. Both runtimes used Docker Engine 29.5.2 inside Ubuntu. Linux storage held their runtime state. Images were already local, and the host kept its page cache. Each new instance ran one echo followed by Python 3.12.13. The requested workload limits were one vCPU and 512 MiB. Guest and host memory overhead can differ between implementations.

## Calculations

- For p95 use the nearest rank, the 48th ordered value in a set of 50. For CLI medians average the two middle times when the sample size is even.
- Judge0 client latency is the interval from submission to first observation of the Accepted verdict. Polling frequency contributes to the measured wait. A burst's wall time spans the earliest submission through the last observed verdict.
- For task overlap, walk the sorted task begin and end events. Count each interval as active up to its end. Sum the durations at the peak count. The task clock has its own origin.
- For rollback, compare every file at each stage. The outside control tracks the contents of one named fixture throughout the sequence.

The five studies use different workloads and clocks. A useful cross-runtime comparison is the paired gVisor/Kata experiment where both systems ran the same command sequence.
