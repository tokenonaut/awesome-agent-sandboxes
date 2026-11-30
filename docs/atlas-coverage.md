# Sandbox Atlas coverage

The November 29, 2026 Sandbox Atlas contains 185 candidate records, including 184 from its original registry and Agent Substrate as the additional entry. The [directory](../CATALOG.md) includes every ID. On the [interactive site](https://tokenonaut.com/awesome-agent-sandboxes/#catalog), use **Atlas outcome** to find projects with the kind of evidence you need.

| Atlas outcome | Candidates | What the entry records |
|---|---:|---|
| Scoped runtime test passed | 125 | The atlas assigned a passing outcome to the tested profile. |
| Scoped runtime test failed | 17 | The atlas assigned a failing outcome to the tested profile. Other observations for the same candidate can have passed. |
| Blocked by host capabilities | 20 | The research workstation lacked a capability needed for the planned run. |
| Source review only | 10 | The atlas classified the work as source review. |
| Execution not attempted | 7 | The atlas records no execution attempt for this entry. |
| Component only | 4 | The work covered a component of the solution. |
| Setup failed | 2 | Setup stopped before the planned runtime test. |

**142 candidates** have runtime observations. At least one runtime record passed for 136 candidates, and six have only failing runtime records. This answers a different question from the assigned outcome above. For example, an entry can have successful observations and still receive a failing outcome.

The [coverage CSV](../data/atlas-coverage.csv) is a projection of the atlas registry, joined to the directory by stable ID. It preserves the atlas name, execution status, total number of test records, component record count and passing and failing runtime counts. Total test records include setup and preflight checks. Component counts can overlap other counts. Each count refers to the November 29 snapshot. A separate [workstation report](../community/ryzen-9800x3d-wsl2/README.md) covers the October startup trials, including gVisor.

## Reading a result card

Each candidate has a description of its workload or source review. Where an attempt stopped, the card identifies the affected profile and the recorded failure or missing prerequisite. Individual check counts cover setup, components and runtime observations. An unsuccessful fixture can appear alongside a successful later run.

The [machine-readable results](../data/atlas-results.json) retain the original registry location for each measurement row. The tables separate verified November series, recounted historical series, matched calculations and archived performance records. Different sections can refer to the same experiment. Keep their sample sizes separate. Archived rows marked **excluded series** retain their attempt and success counts. Only series with a usable timing field display latency percentiles.

The timing unit is milliseconds. The metric name identifies the end of the clock. Readiness, completion, snapshot restore and full tool-call latency measure different intervals. A burst value is a per-trial statistic for the reported batch. The matched-calculation fixtures show the median and range of five inputs. Pilot timings, storage measurements and other single observations appear in the workload description where relevant. Exact machine-readable values are preserved at the precision supplied by the atlas.

The source is `sandbox-atlas.html`, registry schema `sol-closure-atlas-v1`, evidence timestamp `2026-11-29T02:09:49.396339+00:00`. Its SHA-256 is `2547fa9068e3e15a1d47727db5e3cfa3e9879596b12b8cf0314121a5915fd33b`. This public extract records research coverage. The atlas marks full security audits incomplete.
