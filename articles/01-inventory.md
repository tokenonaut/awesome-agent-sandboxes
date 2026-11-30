# 185 sandbox candidates: what a passing run actually tells you

[All Studies](../ARTICLES.md) · [Next Study](02-startup.md) · [Choose a Sandbox](../docs/choosing.md)

**Tokenonaut Research · 30 November 2026 · Historical data review**

Choose an agent execution environment by the operation it must support. A successful command, a recovered workspace and an enforced network policy answer different questions.

The archived inventory contains 185 candidates. Recounting its rows gives 142 entries with at least one runtime record. Of those, 136 have a passing record, and six have failures only. Another 43 have no runtime record in this table.

These are coverage counts from a heterogeneous inventory. They do not establish how many products can safely run your workload.

## Read the denominator

| Group | Candidates | What the table establishes |
|---|---:|---|
| At least one passing record | 136 | A pass was recorded for some operation |
| Failing records, no passing records | 6 | Only failures appear in this extract |
| No runtime records | 43 | Neither counter is positive |
| Total | 185 | All candidate rows in the exported inventory |

A candidate with both passing and failing records belongs to the first group. The table does not contain each operation, its configuration or its acceptance criteria.

Consider a hypothetical backend that completes a shell command but fails to restore a session. Its passing counter helps establish command execution. It does not establish session recovery.

A missing record also has several possible explanations. The workload may not have been attempted, the host may not have supported it, or the export may be incomplete. The counters do not distinguish those cases.

## One inconsistency to keep visible

The gVisor inventory row has zero passing and zero failing records. A separate startup table contains 50 gVisor timing rows.

The available export does not explain that mismatch. Both datasets retain their original counts. The inventory therefore measures coverage in one export; it cannot serve as a complete history of every experiment in this repository.

## Turn the directory into a shortlist

For each candidate, record these six items:

1. The operation your agent must complete.
2. The backend and exact version that will execute it.
3. Required files, network access and host capabilities.
4. The event that makes the result usable.
5. State that must survive interruption.
6. Evidence for that exact operation and configuration.

Then run the smallest test that can reject the candidate for your application. For a disposable Python task, that may be image compatibility and time to output. For a resumable workspace, include file and process state after recovery.

## Evidence and next test

The source is the archived [inventory table](../data/inventory.csv), described in [measurement notes](../METHODOLOGY.md). This edition verifies the arithmetic. The original per-operation records were not supplied.

The next test should connect one inventory row to a versioned command, environment and result. Until then, treat a passing counter as a pointer to investigate.

**Which operation would disqualify a sandbox for your agent even after its first command succeeds?**
