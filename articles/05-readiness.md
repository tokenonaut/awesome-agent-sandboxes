# A field named create_ms can include the whole job

[All Studies](../ARTICLES.md) · [Previous Study](04-rollback.md) · [Choose a Sandbox](../docs/choosing.md)

**Tokenonaut Research · 30 November 2026 · Historical data review**

Define a startup metric by its clock boundaries before putting it on a chart. A field name can hide useful work, waiting time and process shutdown.

In one archived CLI series, the source field `create_ms` ended at process exit. During the burst experiment, the payload deliberately slept for 400 ms after printing its readiness marker. That delay belonged to completion time.

## The two events

The source notes identify an OpenInterpreter Rust 0.0.61 read-only sandbox CLI path on Linux. The parent started a fresh process and waited for a complete, flushed marker line. No model call was involved.

The archive describes a warm binary and retained page cache. CPU model, memory, kernel, binary checksum and source commit are absent from the supplied extract.

| Cohort | Jobs | Hold after marker | Median marker time | Median completion time |
|---|---:|---:|---:|---:|
| Sequential | 50 | 0 ms | 30.6 ms | 34.8 ms |
| One concurrent burst | 5 | 400 ms | 42.6 ms | 448.1 ms |

Both timing columns start at the parent process launch. The [published CSV](../data/cli.csv) calls them `ready_ms` and `completion_ms`. The archived methodology documents the mapping from `create_ms` to `completion_ms`.

The burst's completion metric therefore contains the deliberate hold. Calling 448.1 ms “startup latency” would describe the wrong endpoint for a caller that can use the marker immediately.

The marker is only a readiness probe. It does not establish that an application, dependency installation or model request has completed.

## What this comparison cannot isolate

The burst changes two conditions: concurrency and the payload's lifetime after the marker. Earlier readiness events cannot be caused by that same process's later sleep. However, the changed lifetime can affect overlap and scheduling across jobs.

The difference between 30.6 ms and 42.6 ms therefore does not isolate the independent cost of concurrency. Nor does one five-job burst provide a stable tail-latency estimate.

These CLI times also use a different interface and workload from the Docker startup experiment. Placing them in one “fastest sandbox” ranking would mix unlike measurements.

## Make the measurement contract explicit

For each reported latency, record:

1. The event that starts the clock.
2. The event that stops the clock.
3. Work and deliberate waits inside that interval.
4. Work excluded from that interval.
5. Cache state, concurrency and sample count.

If the agent can consume output before exit, retain both timestamps. If it needs an exit status or complete artifact, completion is the relevant endpoint.

For the next comparison, keep the hold identical in both cohorts and repeat the bursts. Preserve failed launches and marker timeouts.

## Evidence boundary

This edition recalculates the medians from 55 exported rows. The original source record is dated 28 November 2026, according to the archived methodology.

The upstream [OpenInterpreter repository](https://github.com/openinterpreter/openinterpreter) is a project reference. This export does not pin the measured binary to an upstream commit. The numbers apply only to the archived CLI profile.

[Calculation script](../tools/recount.py) · [Evidence register](../EVIDENCE.md)

**Which event does your system's startup metric actually record?**
