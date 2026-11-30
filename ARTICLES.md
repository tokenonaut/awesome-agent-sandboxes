# Agent sandboxes: five engineering decisions

Tokenonaut Research · Publication edition · 30 November 2026

These articles review archived CSV extracts. Their numerical results were recalculated. No new runtime experiments were performed.

Companion data, code and evidence notes belong to the same release package.

---

## 185 sandbox candidates: what a passing run actually tells you

**Tokenonaut Research · 30 November 2026 · Historical data review**

Choose an agent execution environment by the operation it must support. A successful command, a recovered workspace and an enforced network policy answer different questions.

Our archived inventory contains 185 candidates. Recounting its rows gives 142 entries with at least one runtime record. Of those, 136 have a passing record, and six have failures only. Another 43 have no runtime record in this table.

These are coverage counts from a heterogeneous inventory. They do not establish how many products can safely run your workload.

### Read the denominator

| Group | Candidates | What the table establishes |
|---|---:|---|
| At least one passing record | 136 | A pass was recorded for some operation |
| Failing records, no passing records | 6 | Only failures appear in this extract |
| No runtime records | 43 | Neither counter is positive |
| Total | 185 | All candidate rows in the exported inventory |

A candidate with both passing and failing records belongs to the first group. The table does not contain each operation, its configuration or its acceptance criteria.

Consider a hypothetical backend that completes a shell command but fails to restore a session. Its passing counter helps establish command execution. It does not establish session recovery.

A missing record also has several possible explanations. The workload may not have been attempted, the host may not have supported it, or the export may be incomplete. The counters do not distinguish those cases.

### One inconsistency to keep visible

The gVisor inventory row has zero passing and zero failing records. A separate startup table contains 50 gVisor timing rows.

The available export does not explain that mismatch. We preserve both datasets and their original counts. The inventory therefore measures coverage in one export; it cannot serve as a complete history of every experiment in this repository.

### Turn the directory into a shortlist

For each candidate, record these six items:

1. The operation your agent must complete.
2. The backend and exact version that will execute it.
3. Required files, network access and host capabilities.
4. The event that makes the result usable.
5. State that must survive interruption.
6. Evidence for that exact operation and configuration.

Then run the smallest test that can reject the candidate for your application. For a disposable Python task, that may be image compatibility and time to output. For a resumable workspace, include file and process state after recovery.

### Evidence and next test

The source is the archived [inventory table](data/inventory.csv), described in [measurement notes](METHODOLOGY.md). We verified its arithmetic during this edition. The original per-operation records were not supplied.

The next test should connect one inventory row to a versioned command, environment and result. Until then, treat a passing counter as a pointer to investigate.

**Which operation would disqualify a sandbox for your agent even after its first command succeeds?**

---

## Sandbox startup latency: stop the clock at the result your agent needs

**Tokenonaut Research · 30 November 2026 · Historical data review**

A sandbox can finish creation before it returns a useful result. Put the caller-visible event in your latency budget.

In the archived Docker experiment, p95 time to the first completed echo was **276 ms for gVisor** and **6,984 ms for Kata**. Each series contains 50 trials. Those numbers describe two saved profiles on one WSL2 host.

### Three endpoints, one starting clock

Each trial starts before sandbox creation. It then records creation return, echo completion and Python completion, in that order.

| Cumulative endpoint | Docker + gVisor, p95 | Docker + Kata, p95 |
|---|---:|---:|
| Creation returned | 248 ms | 6,936 ms |
| First echo completed | 276 ms | 6,984 ms |
| Python hello completed after echo | 387 ms | 7,159 ms |

All values are milliseconds from the same per-trial start. The percentile uses nearest rank: the 48th ordered value in each 50-row series.

The echo endpoint approximates the wait for this shell command. The Python endpoint includes the earlier echo. Neither establishes the latency of an application that sends Python directly as its first command.

To calculate the duration between two endpoints, subtract them **within each trial**, then calculate a percentile. Subtracting two independently calculated p95 values does not produce the p95 of that stage.

### Conditions preserved in the export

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

### What changes the deployment decision

If your application creates an environment for every tool call, creation belongs in the user-visible path. A retained environment or warm pool requires a separate experiment.

If workers pull images on demand, start the clock before that pull. If the caller waits for application initialization, finish after the application-specific readiness check.

The two runtimes also implement different isolation designs. [gVisor](https://gvisor.dev/docs/) provides a userspace application kernel and the runsc runtime. [Kata Containers](https://github.com/kata-containers/kata-containers) uses virtual machines. This timing table does not evaluate either design's security or explain the observed latency difference.

### Recalculate, then measure your profile

Run this command from the repository root:

```sh
python tools/recount.py
```

Expected output includes 276 ms and 6,984 ms for `exec_ready_ms`.

The [startup protocol](benchmarks/startup/README.md) collects a new, separately identified series. It includes a runner and simulated-interface tests. A real gVisor/Kata run of that runner was not performed for this edition.

[Trial data](data/startup.csv) · [Provenance and missing metadata](EVIDENCE.md)

**Which event ends your startup timer: creation, first output or application readiness?**

---

## Agent fan-out latency: measure the last result

**Tokenonaut Research · 30 November 2026 · Historical data review**

When an agent needs five tool results, its next step waits for the last one. Measure the whole group from first submission to final observed result.

The archived Judge0 series shows why. Fifty sequential submissions have a p95 of **1.075 seconds**. A separate five-job burst finishes in **2.113 seconds**. The burst is one observation, so it has no measured tail-latency distribution.

### What the saved experiment contains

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

### Keep the two clocks separate

The client records submission and the first poll that observes Accepted. Their difference includes the path visible to the client, including polling delay.

The task records its own begin and end timestamps. Those intervals establish overlap inside the workload.

Each clock has its own origin within a cohort. Do not subtract a task timestamp from a client timestamp to infer queue time. The export does not establish the required clock alignment.

For the burst, calculate:

```text
batch_wait = max(client_accepted_ns) - min(client_submit_ns)
```

Four overlapping tasks on two vCPUs do not establish four tasks executing CPU instructions simultaneously. Started tasks can wait, sleep or be descheduled. The table does not provide CPU-utilization measurements.

The serial series also contains an observed latency of approximately 2.593 seconds. Its 1.075-second p95 does not mean every sequential request completed within that time.

### Use the result to design the next test

Repeat complete five-job groups. Keep the payload, worker resources, polling interval and arrival pattern fixed. Save one batch-wait observation per group.

Record failures and timeouts as well as successful completions. If one required job fails, the agent cannot proceed normally just because the other four completed.

The next run should capture the worker configuration, CPU model, Judge0 version, image digest and polling interval. These fields are absent from this export.

### Evidence boundary

We recalculated the metrics from [55 timing rows](data/judge0.csv). The dated source description refers to a 28 November 2026 run. The original driver and raw stdout were not available for this edition.

This supports a measurement lesson and a description of one saved burst. It does not establish Judge0's maximum concurrency or production capacity.

[Calculation script](tools/recount.py) · [Evidence register](EVIDENCE.md)

**Does your agent wait for every tool result, a quorum, or the first usable answer?**

---

## File rollback is only one part of agent recovery

**Tokenonaut Research · 30 November 2026 · Historical data review**

Before promising that an agent can resume after rollback, list the state it must recover. File contents, a running interpreter and external side effects need separate checks.

The archived nono fixture answers one part of that question. Preview preserved the edited workspace. Applying rollback restored an existing file and removed a newly created file.

### The three observed checkpoints

The source notes identify nono 0.80.0 on WSL2. The fixture includes an existing target, an added file and one control outside the work directory.

| Checkpoint | Existing target | Newly created file | Outside control |
|---|---|---|---|
| After workload | Changed value | Changed value | Original control value |
| After preview | Changed value | Changed value | Original control value |
| After rollback | Baseline value | Absent | Original control value |

The public CSV maps original fixture contents to stable labels. It preserves the reported relationships between states, rather than the original bytes or hashes.

The table shows why checking only the original target is insufficient. A rollback could restore that file while leaving a newly added artifact in place. This fixture checks both outcomes.

The unchanged outside control covers one path. It does not prove that every path outside the workspace was unchanged or inaccessible.

### Define the recovery contract

Use this checklist before implementing a resume action:

| State | Observation to capture |
|---|---|
| Modified files | Content hashes before work and after rollback |
| Added files | Presence after work and absence after rollback |
| Deleted files | Restoration of contents and required metadata |
| Directory state | Names, links, permissions and ownership where required |
| Process memory | Interpreter values and process identity after resume |
| External effects | Request IDs, acknowledgements and duplicate handling |

Only the first two rows are represented by this fixture's rollback outcomes. The outside control adds one limited scope check.

The export does not test deletion recovery, permissions, symbolic links, open files, process memory or external requests. A database write or an API request needs its own recovery policy.

### What to test next

Use a disposable workspace and a fixed runtime version. Create baseline fixtures with known hashes. Apply edits, additions and deletions.

Record the state after preview and after rollback. Check the workspace and named outside controls separately.

For session recovery, run a second test with an in-memory interpreter value. Observe that value after recovery. A restored file alone cannot answer that question.

These are proposed follow-up tests. No new nono run was performed during this review.

### Evidence boundary

The [checkpoint table](data/rollback.csv) contains three rows. Its [source description](METHODOLOGY.md) refers to a 28 November 2026 record.

The original fixture, command transcript and byte-level evidence are absent from this edition. CPU and memory configuration are also unspecified. The [upstream repository](https://github.com/nolabs-ai/nono) identifies the project; it does not independently verify this historical fixture.

**What must survive for your agent to resume: files, process memory, or external operation state?**

---

## A field named create_ms can include the whole job

**Tokenonaut Research · 30 November 2026 · Historical data review**

Define a startup metric by its clock boundaries before putting it on a chart. A field name can hide useful work, waiting time and process shutdown.

In one archived CLI series, the source field `create_ms` ended at process exit. During the burst experiment, the payload deliberately slept for 400 ms after printing its readiness marker. That delay belonged to completion time.

### The two events

The source notes identify an OpenInterpreter Rust 0.0.61 read-only sandbox CLI path on Linux. The parent started a fresh process and waited for a complete, flushed marker line. No model call was involved.

The archive describes a warm binary and retained page cache. CPU model, memory, kernel, binary checksum and source commit are absent from the supplied extract.

| Cohort | Jobs | Hold after marker | Median marker time | Median completion time |
|---|---:|---:|---:|---:|
| Sequential | 50 | 0 ms | 30.6 ms | 34.8 ms |
| One concurrent burst | 5 | 400 ms | 42.6 ms | 448.1 ms |

Both timing columns start at the parent process launch. The [published CSV](data/cli.csv) calls them `ready_ms` and `completion_ms`. The archived methodology documents the mapping from `create_ms` to `completion_ms`.

The burst's completion metric therefore contains the deliberate hold. Calling 448.1 ms “startup latency” would describe the wrong endpoint for a caller that can use the marker immediately.

The marker is only a readiness probe. It does not establish that an application, dependency installation or model request has completed.

### What this comparison cannot isolate

The burst changes two conditions: concurrency and the payload's lifetime after the marker. Earlier readiness events cannot be caused by that same process's later sleep. However, the changed lifetime can affect overlap and scheduling across jobs.

The difference between 30.6 ms and 42.6 ms therefore does not isolate the independent cost of concurrency. Nor does one five-job burst provide a stable tail-latency estimate.

These CLI times also use a different interface and workload from the Docker startup experiment. Placing them in one “fastest sandbox” ranking would mix unlike measurements.

### Make the measurement contract explicit

For each reported latency, record:

1. The event that starts the clock.
2. The event that stops the clock.
3. Work and deliberate waits inside that interval.
4. Work excluded from that interval.
5. Cache state, concurrency and sample count.

If the agent can consume output before exit, retain both timestamps. If it needs an exit status or complete artifact, completion is the relevant endpoint.

For the next comparison, keep the hold identical in both cohorts and repeat the bursts. Preserve failed launches and marker timeouts.

### Evidence boundary

We recalculated the medians from 55 exported rows. The original source record is dated 28 November 2026, according to the archived methodology.

The upstream [OpenInterpreter repository](https://github.com/openinterpreter/openinterpreter) is a project reference. This export does not pin the measured binary to an upstream commit. The numbers apply only to the archived CLI profile.

[Calculation script](tools/recount.py) · [Evidence register](EVIDENCE.md)

**Which event does your system's startup metric actually record?**
