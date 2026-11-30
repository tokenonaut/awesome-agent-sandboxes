# Sandbox startup latency: stop the clock at the result your agent needs

[All Studies](../ARTICLES.md) · [Previous Study](01-inventory.md) · [Next Study](03-fanout.md) · [Choose a Sandbox](../docs/choosing.md)

**Tokenonaut Research · 30 November 2026 · Historical data review**

A sandbox can finish creation before it returns a useful result. Put the caller-visible event in your latency budget.

In the archived Docker experiment, p95 time to the first completed echo was **276 ms for gVisor** and **6,984 ms for Kata**. Each series contains 50 trials. Those numbers describe two saved profiles on one WSL2 host.

## Three endpoints, one starting clock

Each trial starts before sandbox creation. It then records creation return, echo completion and Python completion, in that order.

| Cumulative endpoint | Docker + gVisor, p95 | Docker + Kata, p95 |
|---|---:|---:|
| Creation returned | 248 ms | 6,936 ms |
| First echo completed | 276 ms | 6,984 ms |
| Python hello completed after echo | 387 ms | 7,159 ms |

All values are milliseconds from the same per-trial start. The percentile uses nearest rank: the 48th ordered value in each 50-row series.

The echo endpoint approximates the wait for this shell command. The Python endpoint includes the earlier echo. Neither establishes the latency of an application that sends Python directly as its first command.

To calculate the duration between two endpoints, subtract them **within each trial**, then calculate a percentile. Subtracting two independently calculated p95 values does not produce the p95 of that stage.

## Conditions preserved in the export

| Field | Recorded condition |
|---|---|
| Experiment date | 24 October 2026 |
| Host CPU | AMD Ryzen 7 9800X3D |
| Host and guest environment | Windows 11; WSL 2.6.3.0; Ubuntu 24.04.4; kernel 6.6.87.2 |
| Docker Engine | 29.5.2 |
| Python | 3.12.13 |
| Requested workload resources | One vCPU; 512 MiB |
| Image and storage | Images already local; Linux storage for runtime state |
| Cache | OS page cache retained |
| Workload | Fresh environment, echo, then Python hello |
| Sample | 50 sequential trials per runtime |

These conditions come from the archived methodology. The extract does not include the gVisor or Kata version, original image digest, exact driver or original JSONL logs. This edition recalculates the table; it does not independently reproduce the experiment.

The largest recorded echo times are approximately 283 ms and 8,751 ms respectively. Reporting p95 alone would hide the slower Kata observation.

## What changes the deployment decision

If your application creates an environment for every tool call, creation belongs in the user-visible path. A retained environment or warm pool requires a separate experiment.

If workers pull images on demand, start the clock before that pull. If the caller waits for application initialization, finish after the application-specific readiness check.

The two runtimes also implement different isolation designs. [gVisor](https://gvisor.dev/docs/) provides a userspace application kernel and the runsc runtime. [Kata Containers](https://github.com/kata-containers/kata-containers) uses virtual machines. This timing table does not evaluate either design's security or explain the observed latency difference.

## Recalculate, then measure your profile

Run this command from the repository root:

```sh
python tools/recount.py
```

Expected output includes 276 ms and 6,984 ms for `exec_ready_ms`.

The [startup protocol](../benchmarks/startup/README.md) collects a new, separately identified series. It includes a runner and simulated-interface tests. A real gVisor/Kata run of that runner was not performed for this edition.

[Full workstation series and source verification](../community/ryzen-9800x3d-wsl2/README.md) · [Trial data](../data/startup.csv) · [Provenance and missing metadata](../EVIDENCE.md)

**Which event ends your startup timer: creation, first output or application readiness?**
