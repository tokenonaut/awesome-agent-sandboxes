# File rollback is only one part of agent recovery

[All Studies](../ARTICLES.md) · [Previous Study](03-fanout.md) · [Next Study](05-readiness.md) · [Choose a Sandbox](../docs/choosing.md)

**Tokenonaut Research · 30 November 2026 · Historical data review**

Before promising that an agent can resume after rollback, list the state it must recover. File contents, a running interpreter and external side effects need separate checks.

The archived nono fixture answers one part of that question. Preview preserved the edited workspace. Applying rollback restored an existing file and removed a newly created file.

## The three observed checkpoints

The source notes identify nono 0.80.0 on WSL2. The fixture includes an existing target, an added file and one control outside the work directory.

| Checkpoint | Existing target | Newly created file | Outside control |
|---|---|---|---|
| After workload | Changed value | Changed value | Original control value |
| After preview | Changed value | Changed value | Original control value |
| After rollback | Baseline value | Absent | Original control value |

The public CSV maps original fixture contents to stable labels. It preserves the reported relationships between states, rather than the original bytes or hashes.

The table shows why checking only the original target is insufficient. A rollback could restore that file while leaving a newly added artifact in place. This fixture checks both outcomes.

The unchanged outside control covers one path. It does not prove that every path outside the workspace was unchanged or inaccessible.

## Define the recovery contract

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

## What to test next

Use a disposable workspace and a fixed runtime version. Create baseline fixtures with known hashes. Apply edits, additions and deletions.

Record the state after preview and after rollback. Check the workspace and named outside controls separately.

For session recovery, run a second test with an in-memory interpreter value. Observe that value after recovery. A restored file alone cannot answer that question.

These are proposed follow-up tests. No new nono run was performed during this review.

## Evidence boundary

The [checkpoint table](../data/rollback.csv) contains three rows. Its [source description](../METHODOLOGY.md) refers to a 28 November 2026 record.

The original fixture, command transcript and byte-level evidence are absent from this edition. CPU and memory configuration are also unspecified. The [upstream repository](https://github.com/nolabs-ai/nono) identifies the project; it does not independently verify this historical fixture.

**What must survive for your agent to resume: files, process memory, or external operation state?**
