# Choose a sandbox for your workload

This guide uses historical profiles with incomplete provenance. The numbers were recalculated from exported data, not remeasured for this edition. See [evidence and missing metadata](../EVIDENCE.md).

Start with the operation your agent needs to perform. Record the host OS, access to virtualization, language, expected concurrency and state that must survive an interruption. These questions narrow the catalog before you install anything.

| Your workload | Resources to investigate | First check |
|---|---|---|
| Run commands in a Linux container | [gVisor](https://github.com/gvisor/gvisor), [Kata](https://github.com/kata-containers/kata-containers) | Does the configured runtime run your image and required system calls? |
| Execute submitted code through an API | [Judge0](https://github.com/judge0/judge0), [Piston](https://github.com/engineer-man/piston) | Submit the language, dependencies and burst size your application needs. |
| Let an agent edit local files | [nono](https://github.com/nolabs-ai/nono), [Bubblewrap](https://github.com/containers/bubblewrap) | Enumerate writable paths and inspect what happens after interruption. |
| Provision environments through Kubernetes | [SIG agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox), [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Identify the actual runtime behind the API and measure the first command. |
| Embed an extension inside an application | [Wasmtime](https://github.com/bytecodealliance/wasmtime), [Extism](https://github.com/extism/extism) | List the host capabilities that the extension needs. |
| Use a managed service | [Managed execution catalog](../CATALOG.md#managed-execution-services) | Check region, lifetime, persistence and billing for your workload. |

The following profiles document the scope described by the archived experiment notes. Each exposes a different decision you can test.

| Profile | Recorded environment and interface | Observed operation | Still to establish for your application |
|---|---|---|---|
| Docker + gVisor | Linux in WSL2, Docker CLI, runsc runtime | 50 fresh instances. p95 echo completion 276 ms with local image | Application compatibility and resource behavior under your workload |
| Docker + Kata | Linux in WSL2 with KVM, Docker CLI, QEMU guest | 50 fresh instances. p95 echo completion 6,984 ms with local image | Virtualization availability and total guest memory overhead |
| Judge0 CE | Pre-warmed two-vCPU worker, submission API | Five jobs accepted, peak overlap of four tasks | Distribution of completion times over repeated bursts |
| nono 0.80.0 | WSL2, CLI | Preview followed by rollback of two fixture files | Recovery of additional state such as a live interpreter |
| OpenInterpreter Rust 0.0.61 | Linux, read-only CLI path, warm cache | First flushed line across 50 serial and five concurrent jobs | Timing under your payload, permissions and cache conditions |

For gVisor and Kata, the experiment explicitly requested disabled networking. Network behavior in the other profiles is outside these timing and rollback tables. A managed API, a command-line tool and a runtime library expose different integration work for the caller.

The new [startup runner](../benchmarks/startup/README.md) provides a portable way to collect the three Docker clock boundaries. For the other profiles, the public edition currently provides the saved observations and the experimental description. [Startup](../articles/02-startup.md) · [Fan-out](../articles/03-fanout.md) · [Rollback](../articles/04-rollback.md) · [CLI timing](../articles/05-readiness.md)

## Record your choice

Copy these fields into an issue or your own decision record.

- Workload and required languages
- Host OS, architecture and available virtualization
- Runtime version and API or CLI used
- Readable and writable paths
- Network destinations and enforcement mechanism
- Time to first useful result and expected burst size
- State that must survive interruption
- Evidence URL, reproduction command and open questions

Use [the experiment report](../.github/ISSUE_TEMPLATE/experiment.md) to contribute a result, including a failure or a different outcome.
