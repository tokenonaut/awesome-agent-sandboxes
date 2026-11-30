# Agent fan-out latency: measure the last result

[All Studies](../ARTICLES.md) · [Previous Study](02-startup.md) · [Next Study](04-rollback.md) · [Choose a Sandbox](../docs/choosing.md)

**Tokenonaut Research · 30 November 2026 · Historical data review**

When an agent needs five tool results, its next step waits for the last one. Measure the whole group from first submission to final observed result.

The archived Judge0 series shows why. Fifty sequential submissions have a p95 of **1.075 seconds**. A separate five-job burst finishes in **2.113 seconds**. The burst is one observation, so it has no measured tail-latency distribution.

## What the saved experiment contains

The archived notes describe a pre-warmed Judge0 CE stack with a two-vCPU worker. Each synthetic task includes approximately 500 ms inside the task. One warm-up was excluded.

| Measurement | Recorded or recalculated value |
|---|---:|
| Sequential submissions | 50 |
| Sequential submission-to-observed-verdict p95 | 1.075 s |
| Jobs in the separate burst | 5 |
| Spread between first and last submissions | 0.350 ms |
| Peak overlapping task intervals | 4 |
| Time spent at that peak | 295 ms |
| First submission to last observed verdict | 2.113 s |

The archived notes say all jobs reached the final Accepted verdict. The CSV contains timing endpoints, not the original response bodies. In the [Judge0 API documentation](https://ce.judge0.com/), Accepted is a result status, distinct from In Queue and Processing. It does not mean merely receiving a submission token.

## Keep the two clocks separate

The client records submission and the first poll that observes Accepted. Their difference includes the path visible to the client, including polling delay.

The task records its own begin and end timestamps. Those intervals establish overlap inside the workload.

Each clock has its own origin within a cohort. Do not subtract a task timestamp from a client timestamp to infer queue time. The export does not establish the required clock alignment.

For the burst, calculate:

```text
batch_wait = max(client_accepted_ns) - min(client_submit_ns)
```

Four overlapping tasks on two vCPUs do not establish four tasks executing CPU instructions simultaneously. Started tasks can wait, sleep or be descheduled. The table does not provide CPU-utilization measurements.

The serial series also contains an observed latency of approximately 2.593 seconds. Its 1.075-second p95 does not mean every sequential request completed within that time.

## Use the result to design the next test

Repeat complete five-job groups. Keep the payload, worker resources, polling interval and arrival pattern fixed. Save one batch-wait observation per group.

Record failures and timeouts as well as successful completions. If one required job fails, the agent cannot proceed normally just because the other four completed.

The next run should capture the worker configuration, CPU model, Judge0 version, image digest and polling interval. These fields are absent from this export.

## Evidence boundary

This edition recalculates the metrics from [55 timing rows](../data/judge0.csv). The dated source description refers to a 28 November 2026 run. The original driver and raw stdout were not available for this edition.

This supports a measurement lesson and a description of one saved burst. It does not establish Judge0's maximum concurrency or production capacity.

[Calculation script](../tools/recount.py) · [Evidence register](../EVIDENCE.md)

**Does your agent wait for every tool result, a quorum, or the first usable answer?**
