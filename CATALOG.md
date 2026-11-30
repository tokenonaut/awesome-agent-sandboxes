# Sandbox resource directory

185 catalog entries. [Choose a Sandbox](docs/choosing.md) · [Atlas coverage](docs/atlas-coverage.md) · [Evidence](EVIDENCE.md) · [Contribute](CONTRIBUTING.md)

Inclusion does not certify security. Historical records describe specific profiles. The separate startup table has 50 gVisor trials despite its zero inventory counters.

Source availability describes an HTTP response on its recorded date. Setup and verified capabilities come from project documentation.

## Contents

- [Agent development tools](#agent-development-tools) (26)
- [Container runtimes](#container-runtimes) (10)
- [Execution services and orchestration](#execution-services-and-orchestration) (21)
- [Historical projects](#historical-projects) (4)
- [Language runtimes and WebAssembly](#language-runtimes-and-webassembly) (16)
- [Linux isolation primitives](#linux-isolation-primitives) (14)
- [macOS and desktop environments](#macos-and-desktop-environments) (10)
- [Managed execution services](#managed-execution-services) (14)
- [MicroVM tools](#microvm-tools) (28)
- [Process sandbox tools](#process-sandbox-tools) (20)
- [Unikernels and confidential computing](#unikernels-and-confidential-computing) (5)
- [Virtualization libraries and building blocks](#virtualization-libraries-and-building-blocks) (11)
- [Windows isolation](#windows-isolation) (6)

## Agent development tools

26 entries. Frameworks and tools used to build or run agents.

<a name="resource-agent-sandbox-nix"></a>

### agent-sandbox nix

Configures agent CLI sandboxes with Nix, using Bubblewrap on Linux and sandbox-exec on macOS. [Project source](https://github.com/archie-judd/agent-sandbox.nix)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock NixOS launcher ran the workload and timed fresh launches individually and with five tasks active.

Failure or limitation: Earlier launches on WSL were denied during UID mapping, before any guest workload ran.

Prerequisites (2 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 131.748 ms · p95 148.913 ms
- Verified November series / burst / workload readiness · n=5 · p50 337.72 ms · p95 347.844 ms
- archive / excluded series · n=4, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-bbag"></a>

### bbag

Bubblewrap namespaces. [Project source](https://github.com/Bulkin/bbag)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The wrapper ran the fixture's scoped boundary checks.

Failure or limitation: The atlas assigns a failing overall outcome despite a passing individual test record; it identifies no separate launch error.

Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 35.406 ms · p95 39.38 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 44.485 ms · p95 46.278 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cage"></a>

### cage

Docker. [Project source](https://github.com/pacificsky/cage)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The wrapper executed an ordinary command using a test-owned project directory.

Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,886.971 ms · p95 1,991.171 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,655.678 ms · p95 2,747.223 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cco"></a>

### cco

Wraps supported coding-agent CLIs and selects a native macOS or Linux sandbox when available, with Docker as a fallback. [Project source](https://github.com/nikvdp/cco)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran the wrapper against a test project and invoked a shell with a cached Python image.

Scoped policy checks (1 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,938.124 ms · p95 2,010.357 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,777.847 ms · p95 1,910.091 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-code-on-incus"></a>

### Code on Incus

Runs coding agents inside a Linux system container with the project mounted as a workspace. [Project source](https://github.com/mensfeld/code-on-incus)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI launched fresh containers and exercised filesystem snapshot creation, listing, restore and deletion. After a file mutation and an added file, restore recovered the original file bytes.

Failure or limitation: The recorded custom image lacked some developer tools required for the default integration profile.

Prerequisites (2 pass) · Scoped policy checks (2 pass, 2 blocked) · Performance (1 pass) · Snapshots (1 pass, 2 blocked)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 2,503.868 ms
- Verified November series / burst / workload readiness (polling upper bound) · n=5 · p50 9,042.781 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-container-use"></a>

### Container Use

Dagger container backend. [Project source](https://github.com/dagger/container-use)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The MCP path created an environment, executed a one-shot command and cleaned up the environment and engine resources.

Failure or limitation: The retained executable was present, but the inspected engine lacked the cached Dagger image for the initial profile.

Prerequisites (1 pass, 1 blocked) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 4,894.583 ms · p95 10,246.93 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 6,330.029 ms · p95 6,815.588 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-deepseek-local-sandbox"></a>

### DeepSeek local sandbox

Bubblewrap/Landlock/Windows restricted child. [Project source](https://github.com/deepseek-ai/deepseek-harness)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised two provider executions, observed session state and ran a headless DSH session with a local model.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 2,830 ms · p95 3,023 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 4,094 ms · p95 4,192 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-eordano-sandboxed-agents"></a>

### eordano sandboxed agents

gVisor/bwrap/microvm.nix/Seatbelt. [Project source](https://github.com/eordano/sandboxed-agents)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked which temporary directories remained after running the wrapper.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 44.54 ms · p95 45.82 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 61.3 ms · p95 63.04 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-eveland-bwrap"></a>

### eveland bwrap

Bubblewrap namespaces. [Project source](https://github.com/evelandhq/sandbox-bwrap)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The wrapper ran boundary checks and recorded timeout events and cleanup.

Failure or limitation: The boundary fixture failed its expected result. The timeout and cleanup check ran separately.

Runtime lifecycle (1 pass) · Scoped policy checks (1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 139.436 ms · p95 148.825 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 96.369 ms · p95 96.98 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-faern-agent-sandbox"></a>

### faern agent-sandbox

Rootless Podman keep-id. [Project source](https://github.com/faern/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The wrapper used an owned container store; the lab checked the final store and temporary directories.

Runtime lifecycle (1 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=1, 0 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 20,317.71 ms · p95 20,366.11 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 20,469.1 ms · p95 20,559.72 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-gbrindisi-agentbox"></a>

### gbrindisi agentbox

Container privilege dropping. [Project source](https://github.com/gbrindisi/agentbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran a uniquely named wrapper workload and checked cleanup.

Failure or limitation: An initial fixed-name cleanup was withheld because ownership was unclear. Another fixture lacked its listener script.

Prerequisites (2 blocked) · Scoped policy checks (3 pass, 2 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 3,601.903 ms · p95 3,634.448 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 4,063.707 ms · p95 4,185.164 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-mattolson-agent-sandbox"></a>

### mattolson agent-sandbox

Docker plus proxy sidecar. [Project source](https://github.com/mattolson/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI generated its stack; the lab examined workload limits, process lifetime and cleanup.

Failure or limitation: One positive-control fixture lacked its HTTP server and returned 502.

Prerequisites (1 fail) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 16,519.651 ms · p95 17,094.302 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 18,086.81 ms · p95 18,386.749 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 16,603.962 ms · p95 17,914.373 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 18,421.539 ms · p95 18,436.388 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-netclode"></a>

### Netclode

Kata Cloud Hypervisor via k3s. [Project source](https://github.com/angristan/netclode)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 3 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The client created a session through the original service; the lab followed provisioning and observed the transition from creation to error.

Failure or limitation: The SandboxClaim and Sandbox were created, but the sandbox never reached Ready in that run. No guest command result was observed.

Prerequisites (7 pass, 5 blocked) · Runtime lifecycle (3 fail) · Components (5 pass) · Setup attempts (1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-nixcage"></a>

### nixcage

Bubblewrap Linux. Seatbelt macOS. [Project source](https://github.com/hamidr/nixcage)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked session root filesystem and process teardown and timed independent launches.

Failure or limitation: An early resource-observation fixture was incomplete.

Prerequisites (3 blocked) · Runtime lifecycle (2 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 blocked)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 146.191 ms · p95 162.206 ms
- Verified November series / burst / workload readiness · n=5 · p50 345.921 ms · p95 369.363 ms
- archive / excluded series · n=1, 0 succeeded
- archive / excluded series · n=1, 0 succeeded
- archive / excluded series · n=5, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-open-interpreter"></a>

### Open Interpreter

Code execution through a backend selected by the CLI or host application. [Project source](https://github.com/openinterpreter/openinterpreter)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab launched the shipped Rust sandbox executor and timed the first flushed payload response. The full model-driven agent was outside this fixture.

Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 30.604 ms
- Verified November series / burst / workload readiness · n=5 · p50 42.596 ms
- archive / startup / ready_ms · n=15, 15 succeeded · p50 114 ms · p95 866 ms
- archive / snapshot / restore_ms · n=5, 5 succeeded · p50 723 ms · p95 729 ms
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Deployment: Local tool.
- Interface: CLI.
- Host requirements: Unknown.
- Workloads: Unknown.
- Isolation: Unknown.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/openinterpreter/openinterpreter#installation).
- [Official setup](https://github.com/openinterpreter/openinterpreter#installation).

<a name="resource-openhands"></a>

### OpenHands

Docker/remote runtime sandbox. [Project source](https://github.com/OpenHands/OpenHands)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The shipped AgentServer ran shell commands. The clock included container launch through the validated shell response.

Failure or limitation: The first API client fixture had a Python quoting error before issuing a request.

Prerequisites (1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 fail)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 4,391.284 ms
- Verified November series / burst / workload readiness · n=5 · p50 5,350.008 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-packnplay"></a>

### packnplay

Docker devcontainer. [Project source](https://github.com/obra/packnplay)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab examined the default container metadata and observed the wrapper lifecycle.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 4,012.946 ms · p95 4,088.409 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 5,023.402 ms · p95 5,034.244 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 5,055.257 ms · p95 5,155.447 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-python-firecracker"></a>

### python-firecracker

HTTP service for running Python in a virtual machine. [Project source](https://github.com/okeso/python-firecracker)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock HTTP code runner returned verified guest arithmetic. The measured interval ends at the successful HTTP response, including workload execution.

Failure or limitation: An early fixture tried to hard-link files across filesystems. Another reused a dangling link before the corrected service checks ran.

Prerequisites (2 blocked) · Runtime lifecycle (3 pass) · Scoped policy checks (2 pass) · Performance (2 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload completion · n=50 · p50 316.422 ms
- Verified November series / burst / workload completion · n=5 · p50 1,421.323 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-qwenpaw-sandbox"></a>

### QwenPaw sandbox

Bwrap/Landlock/AppContainer/restricted tokens. [Project source](https://github.com/agentscope-ai/QwenPaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The wrapper ran a workspace fixture, timed out a child and checked several requested policy settings.

Failure or limitation: The tested backend did not implement all the requested settings; the timeout check completed.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass, 2 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 3.482 ms · p95 4.509 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 5.13 ms · p95 7.306 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-rankgnar-agent-sandbox"></a>

### rankgnar agent-sandbox

Bubblewrap namespaces. [Project source](https://github.com/rankgnar/agent-sandbox)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 0 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab exercised the wrapper's actual command entry point with a scoped policy fixture.

Failure or limitation: The fixture did not produce the expected boundary result.

Scoped policy checks (1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 8.977 ms · p95 9.761 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 12.078 ms · p95 13.013 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 9.808 ms · p95 11.11 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 11.241 ms · p95 13.696 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sculptor"></a>

### Sculptor

Containers. [Project source](https://github.com/imbue-ai/sculptor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the backend and observed its termination.

Runtime lifecycle (1 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,487.5 ms · p95 1,786.9 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,691 ms · p95 1,698.4 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-shai"></a>

### shai

Runs coding agents in a container with configurable workspace access. [Project source](https://github.com/colony-2/shai)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab built the runtime image, launched the native CLI and measured the first guest response.

Failure or limitation: One WSL profile tried to listen on a bridge address absent from the caller's network namespace.

Prerequisites (1 pass, 2 blocked) · Runtime lifecycle (3 pass) · Scoped policy checks (2 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 412.674 ms · p95 462.702 ms
- Verified November series / burst / workload readiness · n=5 · p50 890.202 ms · p95 913.259 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-strangeclaw"></a>

### strangeClaw

Agent execution with a Firecracker mode. [Project source](https://github.com/itsthestranger/strangeClaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab inventoried retained assets and WSL capacity for the proposed workload.

Failure or limitation: The November review stopped after inventory and before the prepared workload ran.

Prerequisites (1 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-swe-agent"></a>

### SWE-agent

Docker via environment harness. [Project source](https://github.com/SWE-agent/SWE-agent)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the CLI through patch submission and checked temporary-file state after reset.

Failure or limitation: Early setup attempts failed on base-image resolution and a Python binary dependency mismatch.

Prerequisites (1 pass, 1 fail, 1 blocked) · Runtime lifecycle (2 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,381.95 ms · p95 1,639.24 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,912.73 ms · p95 1,912.93 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-thomaspeklak-agent-sandbox"></a>

### thomaspeklak agent-sandbox

Rootless Podman. [Project source](https://github.com/thomaspeklak/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked cleanup of the wrapper's container and SSH agent after use.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 2,974.861 ms · p95 3,123.447 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 3,296.567 ms · p95 3,547.764 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-yolobox"></a>

### yolobox

Docker container. [Project source](https://github.com/finbarr/yolobox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The wrapper ran a project command and checked temporary-file state between sessions.

Scoped policy checks (3 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,865.136 ms · p95 2,967.934 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,821.924 ms · p95 2,920.455 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,646.617 ms · p95 1,860.153 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,288.242 ms · p95 2,292.884 ms

</details>

- Selection metadata and official setup: Unknown.


## Container runtimes

10 entries. Runtimes that launch and isolate container workloads.

<a name="resource-crun"></a>

### crun

Linux namespaces/seccomp/cgroups. [Project source](https://github.com/containers/crun)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

No new execution record was produced for this OCI runtime in the November review.

Failure or limitation: The assigned review stopped before the runtime test.

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 101.813 ms · p95 110.363 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 114.299 ms · p95 116.473 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-crun-vm"></a>

### crun-vm

QEMU/KVM OCI VM. [Project source](https://github.com/containers/crun-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 3 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab booted a nested Fedora guest via NoCloud and attempted the stock exec path.

Failure or limitation: The nested guest did not return an exec response within the 105-second readiness window.

Prerequisites (4 pass, 6 blocked) · Runtime lifecycle (3 fail) · Components (1 pass) · Setup attempts (4 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-containerd"></a>

### Firecracker containerd

Firecracker/KVM via containerd. [Project source](https://github.com/firecracker-microvm/firecracker-containerd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab observed the original guest boot and verified a native hello through the containerd integration.

Failure or limitation: An early storage fixture timed out while creating the thin pool, before the launcher or payload.

Prerequisites (3 pass, 1 blocked) · Runtime lifecycle (1 pass, 1 blocked) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=3, 3 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,451 ms · p95 1,770 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,736 ms · p95 1,948 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-gvisor"></a>

### gVisor

Userspace kernel for isolating container workloads. [Project source](https://github.com/google/gvisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The November review checked retained binary provenance and earlier evidence. Historical runtime timings appear separately.

Failure or limitation: The planned privileged follow-up was withheld because it could change networking shared by other WSL workloads.

Prerequisites (1 pass) · Scoped policy checks (1 fail, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 259.754 ms · p95 295.679 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 502.074 ms · p95 504.468 ms

</details>

- Deployment: Self-hosted.
- Interface: OCI runtime.
- Host requirements: Linux.
- Workloads: Container commands.
- Host details: The documented installation requires Linux 5.6 or later on x86-64 or ARM64.
- Isolation: Userspace application kernel.
- Documentation reviewed 2026-11-30. [Source 1](https://gvisor.dev/docs/user_guide/install/), [Source 2](https://gvisor.dev/docs/).
- [Official setup](https://gvisor.dev/docs/user_guide/install/).

<a name="resource-kata-containers"></a>

### Kata Containers

Container runtime using virtual machines, with QEMU measured in this study. [Project source](https://github.com/kata-containers/kata-containers)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The runtime-rs/QEMU profile executed a guest command. An archived Docker profile reported median time to first code of 7.142 s serially and 7.618 s in a group of five.

Failure or limitation: An earlier guest-agent connection window of 10 seconds was insufficient.

Prerequisites (2 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 6,986.538 ms · p95 7,038.652 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 7,446.743 ms · p95 7,479.469 ms

</details>

- Deployment: Self-hosted.
- Interface: OCI runtime.
- Host requirements: Linux, Hardware virtualization.
- Workloads: Container commands.
- Host details: KVM is required for the standard Linux configuration. Check nested virtualization when running inside a VM.
- Isolation: Lightweight virtual machines.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/kata-containers/kata-containers/blob/main/docs/quick-start-guide.md), [Source 2](https://github.com/kata-containers/kata-containers/blob/main/docs/installation.md).
- [Official setup](https://github.com/kata-containers/kata-containers/blob/main/docs/quick-start-guide.md).

<a name="resource-krun"></a>

### krun

OCI runtime integration built on libkrun. [Project source](https://github.com/containers/crun/blob/main/krun.1.md)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

The atlas maps this entry to the crun implementation and retains an earlier observation.

Failure or limitation: The November assignment ended before a new launch.

Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 23.575 ms · p95 24.061 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 31.18 ms · p95 33.979 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-podman"></a>

### Podman

Container engine with rootless execution and virtual machines on desktop hosts. [Project source](https://github.com/containers/podman)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised a workload with an owned container store and checked that the store and wrapper temporary directories were empty afterward.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,361.131 ms · p95 1,477.233 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,696.028 ms · p95 1,824.843 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-runc"></a>

### runc

OCI runtime built on Linux namespaces and resource controls. [Project source](https://github.com/opencontainers/runc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

No new execution record was produced for this OCI runtime in the November review.

Failure or limitation: The assigned review stopped before the runtime test.

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 323.989 ms · p95 385.623 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 481.323 ms · p95 492.637 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sysbox"></a>

### Sysbox

Runc-derived user namespace system containers. [Project source](https://github.com/nestybox/sysbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

No new execution record was produced for this container runtime in the November review.

Failure or limitation: The assigned review stopped before the runtime test.

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 184.588 ms · p95 225.526 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 215.2 ms · p95 223.037 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 171.432 ms · p95 211.105 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 188.831 ms · p95 193.963 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-youki"></a>

### youki

Linux namespaces/seccomp/cgroups. [Project source](https://github.com/youki-dev/youki)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

No new execution record was produced for this OCI runtime in the November review.

Failure or limitation: The assigned review stopped before the runtime test.

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 134.875 ms · p95 151.291 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 144.556 ms · p95 147.743 ms

</details>

- Selection metadata and official setup: Unknown.


## Execution services and orchestration

21 entries. Services and controllers that coordinate execution environments.

<a name="resource-aerolvm"></a>

### AerolVM

Containerd/gVisor/Firecracker/WASM/V8 listed in the research sources. [Project source](https://github.com/aerol-ai/microvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The native guest SDK ran a workload and exercised file restoration from a guest snapshot. A second container created from the snapshot returned the original file contents.

Failure or limitation: In a separate Docker Desktop profile the service started but WSL could not reach the toolbox health endpoint; create returned HTTP 400.

Prerequisites (1 blocked) · Runtime lifecycle (3 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=6, 5 succeeded
- archive / excluded series · n=6, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 317.826 ms · p95 338.694 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 420.188 ms · p95 849.762 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-substrate"></a>

### Agent Substrate

Execution platform with a recorded gVisor backend. [Project source](https://github.com/agent-substrate/substrate)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The atlas recounted separate gVisor and microVM actor series with five prepared workers. It measured both create-to-ready and restore-to-ready.

Failure or limitation: A later microVM restart found no ready worker. A separate component check also recorded a failed trust-store reload.

Prerequisites (8 pass, 2 fail, 5 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (3 pass, 2 blocked) · Performance (1 pass) · Components (3 pass, 1 fail)

<details><summary>Measurement records</summary>

- Recounted historical series (gVisor) / serial / workload readiness · n=50 · p50 244.489 ms
- Recounted historical series (gVisor) / serial / restore to ready · n=50 · p50 114.735 ms
- Recounted historical series (gVisor) / burst / workload readiness · n=5 · p50 280.018 ms
- Recounted historical series (gVisor) / burst / restore to ready · n=5 · p50 131.966 ms
- Recounted historical series (microVM) / serial / workload readiness · n=50 · p50 196.419 ms
- Recounted historical series (microVM) / serial / restore to ready · n=50 · p50 173.252 ms
- Recounted historical series (microVM) / burst / workload readiness · n=5 · p50 320.244 ms
- Recounted historical series (microVM) / burst / restore to ready · n=5 · p50 224.46 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-agent-sandbox-platform"></a>

### Agent-Sandbox platform

Kubernetes sandbox platform with a configurable RuntimeClass. [Project source](https://github.com/agent-sandbox/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab tested the original API with two synthetic users, inspected pod settings and checked deletion.

Failure or limitation: The API fixture failed its expected authorization result; deletion was checked separately.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass, 1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,632.196 ms · p95 2,509.499 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,600.711 ms · p95 2,604.981 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-agentscope-runtime"></a>

### AgentScope Runtime

Docker/Kubernetes/provider backends. [Project source](https://github.com/agentscope-ai/agentscope-runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Docker client created two real containers; the lab checked their workload and lifecycle.

Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 2,836.6 ms
- Archived certificate / readiness / burst · n=5 · p50 3,074.4 ms
- archive / excluded series · n=25, 0 succeeded
- archive / excluded series · n=126, 0 succeeded
- archive / excluded series · n=17, 0 succeeded
- archive / excluded series · n=1, 0 succeeded
- archive / exec_ready_ms · n=1, 1 succeeded · p50 12,509.002 ms · p95 12,509.002 ms
- archive / excluded series · n=1, 0 succeeded
- archive / exec_ready_ms · n=1, 1 succeeded · p50 3,698.205 ms · p95 3,698.205 ms
- archive / excluded series · n=5, 2 succeeded
- archive / exec_ready_ms · n=50, 50 succeeded · p50 3,652.932 ms · p95 3,698.71 ms
- archive / exec_ready_ms · n=1, 1 succeeded · p50 3,626.92 ms · p95 3,626.92 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-aio-sandbox"></a>

### AIO Sandbox

Docker container image. runtime supplied externally. [Project source](https://github.com/agent-infra/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab inspected and fetched the pinned image and checked the running service's readiness endpoint.

Failure or limitation: The first readiness probe expected JSON, while the service returned plain text.

Prerequisites (2 pass, 1 fail) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,728 ms · p95 1,800 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,851 ms · p95 2,883 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-beam-beta9"></a>

### Beam Beta9

gVisor or runc container runtime. [Project source](https://github.com/beam-cloud/beta9)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original SDK created a sandbox and the lab timed a validated command response and checked cleanup.

Failure or limitation: An initial cleanup helper issued a malformed query and did not delete the namespace in that attempt.

Prerequisites (16 pass, 5 blocked) · Runtime lifecycle (6 pass, 1 fail) · Scoped policy checks (1 pass) · Performance (1 pass) · Components (2 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 378.737 ms · p95 810.569 ms
- Verified November series / burst / workload readiness · n=5 · p50 1,561.445 ms
- archive / excluded series · n=2, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-daytona-public-core"></a>

### Daytona public core

Container execution in the historical public core reviewed for this study. [Project source](https://github.com/daytonaio/daytona)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab used the public core to create, start, execute in and delete a sandbox and checked its dependency image manifests.

Failure or limitation: An early guest failed to reach SSH by the boot cutoff. In another setup the identity service reset the connection during discovery.

Prerequisites (3 pass, 7 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 424.654 ms · p95 487.16 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,715.96 ms · p95 1,725.001 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-docker-sandboxes"></a>

### Docker Sandboxes

Docker-managed microVM backend version-dependent. [Project source](https://docs.docker.com/ai/sandboxes/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab checked the installed engine and attempted to create a shell sandbox with standalone version 0.54.1.

Failure or limitation: The standalone CLI required a signed-in Docker account and declined the local create request.

Prerequisites (2 blocked)

<details><summary>Measurement records</summary>

- archive / excluded series · n=1, 0 succeeded
- archive / exec_ready_ms · n=1, 1 succeeded · p50 31,571.475 ms · p95 31,571.475 ms
- archive / exec_ready_ms · n=5, 5 succeeded · p50 90,904.291 ms · p95 101,380.587 ms
- archive / exec_ready_ms · n=20, 20 succeeded · p50 44,862.057 ms · p95 56,955.18 ms
- archive / excluded series · n=12, 11 succeeded
- archive / exec_ready_ms · n=1, 1 succeeded · p50 41,088.965 ms · p95 41,088.965 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-dormice"></a>

### Dormice

Docker plus gVisor. [Project source](https://github.com/BitMiracle-AI/Dormice)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The fleet gateway created a sandbox, executed a command through gVisor and destroyed the sandbox.

Failure or limitation: The original stock base image was unavailable for a separate historical profile.

Prerequisites (3 pass, 2 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,286 ms · p95 1,359 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,744 ms · p95 1,754 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-e2b-embed"></a>

### E2B Embed

Firecracker KVM. [Project source](https://github.com/e2b-dev/runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the original SDK and observed an HTTP response from the guest. With 13 prepared images the local SDK created the base sandbox and echo returned the expected text with exit code 0.

Failure or limitation: In a separate base-template build, initialization of the base layer timed out.

Prerequisites (6 pass, 7 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-hullwork-sandbox"></a>

### Hullwork sandbox

gVisor Kubernetes Pod. [Project source](https://github.com/hullwork/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Setup failed.

**Atlas test results**

The lab invoked the Runtime MCP component and checked whether a full product build was available.

Failure or limitation: The official registry request returned 403, and the repository offered no release or tagged artifact. An earlier build fixture also used an unsupported display option.

Prerequisites (3 pass, 3 blocked) · Scoped policy checks (1 pass) · Components (1 pass, 1 fail)

<details><summary>Measurement records</summary>

- archive / excluded series · n=1, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 3,086 ms · p95 3,093 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,678 ms · p95 3,296 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-incus"></a>

### Incus

LXC shared kernel or QEMU VM. [Project source](https://github.com/lxc/incus)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab mutated a file, restored a disk snapshot and checked VM cleanup. In a separate Btrfs storage fixture, creating a second container from a shared base added 4 KiB to pool usage. After stop, restore and restart, the file contained its original marker.

Prerequisites (3 pass) · Runtime lifecycle (2 pass) · Scoped policy checks (3 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 928.439 ms · p95 989.79 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,401.671 ms · p95 1,402.611 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-ironclaw"></a>

### IronClaw

One-shot MCP execution with a gVisor profile in the research. [Project source](https://github.com/IronSecCo/ironclaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab sent real MCP tool requests with the default runtime and a separate explicitly configured runtime.

Failure or limitation: The Docker Desktop engine had no registered runsc runtime for the default profile.

Scoped policy checks (1 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / tool_exec_ms · n=50, 50 succeeded · p50 359.022 ms · p95 399.773 ms
- archive / concurrent / tool_exec_ms · n=5, 5 succeeded · p50 588.348 ms · p95 598.919 ms
- archive / concurrent / tool_exec_ms · n=5, 5 succeeded · p50 588.348 ms · p95 598.919 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-kilntainers"></a>

### Kilntainers

Provides ephemeral Linux sandboxes to agents through MCP. [Project source](https://github.com/Kiln-AI/Kilntainers)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab ran the container fixture, checked timeout behavior and observed cleanup.

Failure or limitation: The timeout fixture did not meet its descendant-process expectation. A separate resource-control fixture also failed.

Runtime lifecycle (1 pass) · Scoped policy checks (4 pass, 2 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 947.471 ms · p95 1,032.186 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,363.641 ms · p95 1,370.234 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-mitos"></a>

### Mitos

Firecracker-based runtime studied through a local Go module profile. [Project source](https://github.com/mitos-run/mitos)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab checked retained assets and WSL capacity for a planned runtime test.

Failure or limitation: The November review stopped after inventory and before the prepared workload ran.

Prerequisites (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 373.987 ms · p95 495.391 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,159.068 ms · p95 1,161.324 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-nvidia-openshell"></a>

### NVIDIA OpenShell

Policy supervisor and sandbox orchestration for Docker and Kubernetes. [Project source](https://github.com/NVIDIA/OpenShell)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original gateway created, executed in and deleted a sandbox through an authenticated client.

Failure or limitation: In an earlier fixture the sandbox image lacked the account database required for identity resolution.

Prerequisites (1 blocked) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,043.321 ms · p95 1,151.548 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,498.928 ms · p95 2,742.925 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-openkruise-agents"></a>

### OpenKruise Agents

Kubernetes RuntimeClass-dependent. [Project source](https://github.com/openkruise/agents)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The controller created two sandboxes on a private cluster.

Failure or limitation: The ordinary-pod fixture lacked the configured checkpoint and traffic-policy components needed for those additional checks.

Prerequisites (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 41.921 ms · p95 56.072 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 52.48 ms · p95 53.576 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-opensandbox"></a>

### OpenSandbox

Sandbox execution service with a Docker profile in the research. [Project source](https://github.com/opensandbox-group/OpenSandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the retained execd component directly through its API.

Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,382.964 ms · p95 1,540.934 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,695.518 ms · p95 1,853.984 ms

</details>

- Deployment: Self-hosted.
- Interface: HTTP API.
- Host requirements: Docker, Kubernetes.
- Workloads: Container commands, Kubernetes sandboxes.
- Host details: The local profile uses Docker. The cluster deployment uses Kubernetes.
- Isolation: Backend depends on the deployment profile.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/opensandbox-group/OpenSandbox#getting-started), [Source 2](https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/architecture/index.md).
- [Official setup](https://github.com/opensandbox-group/OpenSandbox#getting-started).

<a name="resource-sandbox0"></a>

### Sandbox0

Sandbox orchestration with a recorded Nomad and gVisor architecture. [Project source](https://github.com/sandbox0-ai/sandbox0)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab invoked the stock guest command and timed allocation through a validated guest response. The cluster and source template were already prepared.

Failure or limitation: An initial runtime fixture lacked the block devices and local service endpoint needed to proceed.

Prerequisites (3 pass, 3 blocked, 1 partial) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass) · Performance (2 pass) · Components (3 pass) · Setup attempts (9 blocked)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 513.901 ms · p95 836.262 ms
- Verified November series / burst / workload readiness · n=5 · p50 612.534 ms · p95 2,933.552 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 8,277 ms · p95 8,576 ms
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 8,563 ms · p95 8,590 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 7,969 ms · p95 8,883 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sig-agent-sandbox"></a>

### SIG agent-sandbox

Kubernetes sandbox resources with runc and gVisor profiles in the research. [Project source](https://github.com/kubernetes-sigs/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

A private Kubernetes cluster reconciled both PodTemplate modes and ran a one-shot command.

Prerequisites (4 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,463.645 ms · p95 1,517.295 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,776.757 ms · p95 1,821.545 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,462.134 ms · p95 1,483.842 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,028.545 ms · p95 2,037.115 ms

</details>

- Deployment: Self-hosted.
- Interface: Kubernetes API.
- Host requirements: Kubernetes.
- Workloads: Kubernetes sandboxes.
- Host details: The getting-started guide requires a Kubernetes cluster and kubectl.
- Isolation: Unknown.
- Documentation reviewed 2026-11-30. [Source 1](https://agent-sandbox.sigs.k8s.io/docs/getting_started/), [Source 2](https://agent-sandbox.sigs.k8s.io/docs/getting_started/install_prerequisites/).
- [Official setup](https://agent-sandbox.sigs.k8s.io/docs/getting_started/).

<a name="resource-vibebin"></a>

### vibebin

Incus/LXC. [Project source](https://github.com/jgbrwn/vibebin)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The TUI provisioned an Ubuntu instance. One complete installation took 643.469 s. A separate first-guest storage run observed a peak increase of 3,508,342,784 bytes.

Failure or limitation: One split-store setup failed to reach SSH within its observation window. A later capacity check found insufficient free space for the remaining planned runs.

Prerequisites (2 pass, 2 fail, 2 blocked) · Runtime lifecycle (5 pass, 3 blocked) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / excluded series · n=5, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.


## Historical projects

4 entries. Projects retained for historical context.

<a name="resource-clear-containers"></a>

### Clear Containers

Historical hypervisor OCI runtime. [Project source](https://github.com/clearcontainers/runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab exercised the archived runtime, proxy and guest-agent path using QEMU and a Bionic root filesystem.

Failure or limitation: The historical guest image was unavailable. The reconstructed fixture reached the proxy but did not confirm completion of the requested guest command.

Prerequisites (5 pass, 1 fail) · Runtime lifecycle (2 fail) · Setup attempts (1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-ignite"></a>

### ignite

Firecracker/KVM via OCI. [Project source](https://github.com/weaveworks/ignite)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab started an Ubuntu VM and exercised the guest command through SSH.

Failure or limitation: An earlier run created the VM before the SSH command path was ready.

Prerequisites (4 pass, 3 blocked) · Runtime lifecycle (1 pass, 1 fail)

<details><summary>Measurement records</summary>

- archive / startup / excluded series · n=2, 0 succeeded
- archive / startup / excluded series · n=3, 0 succeeded
- archive / startup / ready_ms · n=5, 5 succeeded · p50 118 ms · p95 124 ms
- Nov 7 archive / serial / oneshot_full_ms · n=50, 50 succeeded · p50 10.8 ms · p95 15.1 ms
- Nov 7 archive / concurrent / oneshot_full_ms · n=5, 5 succeeded · p50 16.1 ms · p95 16.4 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-nabla-containers"></a>

### Nabla Containers

Unikernel OCI runtime. [Project source](https://github.com/nabla-containers/runnc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the original OCI hello workload and checked the package and runtime lifecycle.

Failure or limitation: The first fixture rejected the required prestart hooks. A separate attempt without those hooks created the container but timed out during start.

Prerequisites (3 pass, 2 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / startup / ready_ms · n=5, 5 succeeded · p50 8 ms · p95 8 ms
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 20.333 ms · p95 23.705 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 23.556 ms · p95 24.126 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-runv"></a>

### runV

Historical hypervisor OCI runtime. [Project source](https://github.com/hyperhq/runv)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 4 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran commands through Hyperstart on QEMU Artful. For five prestarted guests, median time to first response was 5.167 s serially and 8.612 s in the batch; guest provisioning was outside the clock. All 50 serial commands returned both expected responses. The measured simultaneous batch returned five first responses but no final ones within its observation window.

Failure or limitation: A cold-start pilot with five guests failed to establish readiness for all five within 540 seconds.

Prerequisites (3 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass) · Performance (4 fail) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.


## Language runtimes and WebAssembly

16 entries. Embedded language engines and WebAssembly runtimes.

<a name="resource-bvisor"></a>

### bVisor

Embedded Bash implementation for agent command execution. [Project source](https://github.com/butter-dot-dev/bvisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The native supervisor loaded and attempted to run a dynamically linked GNU shell.

Failure or limitation: The loader needed a system call the supervisor did not implement. The shell produced no completed command before the watchdog expired.

Prerequisites (2 blocked) · Runtime lifecycle (1 fail)

<details><summary>Measurement records</summary>

- archive / excluded series · n=3, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-conch"></a>

### conch

Runs a Bash-compatible shell in a WebAssembly sandbox using Wasmtime. [Project source](https://github.com/sd2k/conch)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

A small executable linked against the embedded shell library and invoked the real shell.

Failure or limitation: The resource-limit check failed during shell execution.

Scoped policy checks (2 pass, 1 fail) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 0.135 ms · p95 0.205 ms
- Nov 7 archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 0.222 ms · p95 0.253 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-deno"></a>

### Deno

JS permission model, subprocess if explicitly granted. [Project source](https://github.com/denoland/deno)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The runtime executed the five-input matched JavaScript calculation.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / JavaScript · n=5 · p50 26.832 ms · min 23.478 ms · max 103.33 ms
- archive / excluded series · n=3, 0 succeeded
- archive / record counts only · n=3, 3 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 13.226 ms · p95 14.276 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 14.496 ms · p95 15.587 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-extism"></a>

### Extism

WebAssembly plugin runtime for embedding extensions. [Project source](https://github.com/extism/extism)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Extism PDK fixture ran an integer calculation on five inputs and recorded end-to-end times. The lab also checked allocation under two memory budgets. The paired allocation-budget check met its expected outcome.

Prerequisites (1 pass) · Scoped policy checks (6 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / Extism PDK · n=5 · p50 13.046 ms · min 11.145 ms · max 19.666 ms
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 427.552 ms · p95 434.559 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 289.937 ms · p95 290.188 ms

</details>

- Deployment: Embedded.
- Interface: Library.
- Host requirements: Unknown.
- Workloads: Wasm extensions.
- Isolation: WebAssembly plugins with host-provided capabilities.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/extism/extism#run-webassembly-in-your-app).
- [Official setup](https://github.com/extism/extism#run-webassembly-in-your-app).

<a name="resource-hyperlight-sandbox"></a>

### Hyperlight sandbox

Hardware microVM embedding WASM/Python/JS. [Project source](https://github.com/hyperlight-dev/hyperlight-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Python package and its native component were exercised with import and execution fixtures. Restoring after changing 913 to 914 recovered 913; a fresh session had no such variable.

Failure or limitation: Early fixtures shadowed a standard module, lacked an output directory or imported an unavailable module.

Scoped policy checks (2 pass) · Components (1 fail)

<details><summary>Measurement records</summary>

- Archived certificate / WASM backend / serial · n=50 · p50 508.235 ms
- Archived certificate / WASM backend / burst · n=5 · p50 680.742 ms
- archive / oneshot_full_ms · n=5, 5 succeeded · p50 802.257 ms · p95 805.26 ms
- archive / oneshot_full_ms · n=50, 50 succeeded · p50 615.075 ms · p95 649.522 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-isolated-vm"></a>

### isolated-vm

V8 isolate integration for Node.js applications. [Project source](https://github.com/laverdet/isolated-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The harness compared interpreter memory restored from a startup snapshot with a changed host file, and timed the matched JavaScript calculation. Two new Node processes independently recovered the saved value from the same 382,566-byte image.

Runtime lifecycle (3 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- Matched calculation / JavaScript · n=5 · p50 166.691 ms · min 161.905 ms · max 180.239 ms
- Archived certificate / readiness / serial · n=50 · p50 167.776 ms
- Archived certificate / readiness / burst · n=5 · p50 84.578 ms
- archive / oneshot_full_ms · n=5, 5 succeeded · p50 85.047 ms · p95 86.301 ms
- archive / oneshot_full_ms · n=50, 50 succeeded · p50 178.683 ms · p95 185.792 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-monty"></a>

### Monty

Python interpreter for a restricted subset of the language. [Project source](https://github.com/pydantic/monty)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The harness saved changed interpreter memory and reopened the snapshot after process exit. It also timed five Python calculations. Two new processes read the same 1,005-byte dump and recovered the original value.

Runtime lifecycle (2 pass) · Scoped policy checks (3 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / Python · n=5 · p50 72.02 ms · min 68.719 ms · max 88.062 ms
- archive / excluded series · n=10, 0 succeeded
- archive / record counts only · n=10, 10 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1.663 ms · p95 4.087 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1.306 ms · p95 1.569 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-node-permission-model"></a>

### Node permission model

Node.js runtime permissions for restricting selected capabilities. [Project source](https://github.com/nodejs/node)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Node.js process executed the matched JavaScript calculation in the recorded permissions profile.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- Matched calculation / JavaScript · n=5 · p50 18.24 ms · min 17.267 ms · max 116.356 ms
- archive / record counts only · n=10, 10 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 11.214 ms · p95 12.63 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 11.137 ms · p95 11.463 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-pyodide"></a>

### Pyodide

Python compiled to WebAssembly for browser and embedded execution. [Project source](https://github.com/pyodide/pyodide)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The Python runtime performed a five-input calculation; a separate test checked the default JavaScript bridge.

Failure or limitation: The bridge test did not meet the fixture's confidentiality expectation. The calculation completed.

Scoped policy checks (1 pass, 1 fail) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / Python · n=5 · p50 1,158.316 ms · min 1,066.519 ms · max 1,187 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,228.668 ms · p95 1,258.592 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,268.188 ms · p95 2,377.348 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-pysandbox-pypy-sandbox"></a>

### PySandbox/PyPy sandbox

PyPy interpreter sandboxing variants. [Project source](https://github.com/pypy/pypy)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

A translated interpreter and controller ran arithmetic and the harness checked process reaping.

Failure or limitation: An early test stream lacked a required terminal method and timed out after 25 seconds. The atlas distinguishes the working build from the original revision.

Prerequisites (1 pass, 1 blocked) · Runtime lifecycle (3 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 fail) · Setup attempts (1 blocked)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 77.382 ms · p95 87.6 ms
- Verified November series / serial / workload completion · n=50 · p50 79.927 ms
- Verified November series / burst / workload readiness · n=5 · p50 96.066 ms · p95 102.195 ms
- Verified November series / burst / workload completion · n=5 · p50 107.437 ms
- Matched calculation / PyPy controller · n=5 · p50 94.213 ms · min 93.995 ms · max 96.776 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 1.934 ms · p95 2.338 ms
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 2.154 ms · p95 3.203 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 3.004 ms · p95 3.207 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-quickjs"></a>

### QuickJS

Embeddable JavaScript interpreter with host-defined capabilities. [Project source](https://github.com/bellard/quickjs)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI evaluated the same JavaScript calculation on five inputs; the atlas recorded wall time for each invocation.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass, 1 fail)

<details><summary>Measurement records</summary>

- Matched calculation / JavaScript · n=5 · p50 16.569 ms · min 15.994 ms · max 32.058 ms
- Archived certificate / readiness / serial · n=50 · p50 11.351 ms
- Archived certificate / readiness / burst · n=5 · p50 8.361 ms
- archive / oneshot_full_ms · n=5, 5 succeeded · p50 11.817 ms · p95 12.363 ms
- archive / oneshot_full_ms · n=50, 50 succeeded · p50 11.728 ms · p95 12.236 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-vm2"></a>

### vm2

JavaScript sandbox built around Node.js contexts. [Project source](https://github.com/patriksimek/vm2)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The JavaScript fixture ran the same integer calculation on five inputs.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- Matched calculation / JavaScript · n=5 · p50 110.465 ms · min 102.223 ms · max 228.036 ms
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 157.938 ms · p95 177.07 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 151.512 ms · p95 160.252 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-wasmedge"></a>

### WasmEdge

WebAssembly runtime supporting WASI workloads. [Project source](https://github.com/WasmEdge/WasmEdge)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI ran the same WebAssembly calculation as the other engines; the atlas also records resource-budget controls. Both the computation-budget and allocation-budget pairs met their expected outcomes.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (6 pass)

<details><summary>Measurement records</summary>

- Matched calculation / WebAssembly · n=5 · p50 10.687 ms · min 10.25 ms · max 13.164 ms
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 3.127 ms · p95 4.56 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2.943 ms · p95 3.186 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-wasmer"></a>

### Wasmer

WebAssembly runtime supporting WASI and WASIX. [Project source](https://github.com/wasmerio/wasmer)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 8 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI ran the matched WebAssembly calculation and a computation-budget fixture. The paired computation-budget check met its expected outcome.

Failure or limitation: An initial reactor entry and a separate WASI fixture used incompatible invocation or mount settings; the atlas retains those setup attempts.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (7 pass, 3 blocked)

<details><summary>Measurement records</summary>

- Matched calculation / WebAssembly · n=5 · p50 23.807 ms · min 21.056 ms · max 65.418 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 10.621 ms · p95 11.466 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 14.108 ms · p95 15.114 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-wasmtime"></a>

### Wasmtime

WebAssembly runtime with WASI capability-based access. [Project source](https://github.com/bytecodealliance/wasmtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI ran the matched WebAssembly calculation. Separate fixtures checked computation and allocation under two resource budgets. Both the computation-budget and allocation-budget pairs met their expected outcomes.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (6 pass)

<details><summary>Measurement records</summary>

- Matched calculation / WebAssembly · n=5 · p50 7.951 ms · min 6.998 ms · max 55.607 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 5.99 ms · p95 7.436 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 5.817 ms · p95 6.706 ms

</details>

- Deployment: Embedded, Local tool.
- Interface: CLI, Library.
- Host requirements: Unknown.
- Workloads: Wasm extensions.
- Isolation: WebAssembly sandbox with host-supplied capabilities.
- Documentation reviewed 2026-11-30. [Source 1](https://docs.wasmtime.dev/cli-install.html), [Source 2](https://docs.wasmtime.dev/).
- [Official setup](https://docs.wasmtime.dev/cli-install.html).

<a name="resource-workerd"></a>

### workerd

Cloudflare Workers runtime built around V8 isolates. [Project source](https://github.com/cloudflare/workerd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

A local worker performed the matched calculation over HTTP.

Failure or limitation: One generated binding fixture failed to parse before the workload ran.

Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 fail)

<details><summary>Measurement records</summary>

- Matched calculation / worker HTTP · n=5 · p50 18.696 ms · min 15.461 ms · max 105.31 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=3, 3 succeeded
- archive / excluded series · n=5, 1 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 16.638 ms · p95 17.632 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 25.387 ms · p95 34.131 ms

</details>

- Selection metadata and official setup: Unknown.


## Linux isolation primitives

14 entries. Kernel mechanisms and interfaces for Linux isolation.

<a name="resource-bubblewrap"></a>

### Bubblewrap

Linux process sandbox using user, mount, PID and network namespaces. [Project source](https://github.com/containers/bubblewrap)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The wrapper ran a matched Python calculation and the lab exercised process and filesystem policy controls.

Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / Python · n=5 · p50 27.244 ms · min 24.54 ms · max 29.229 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 248.215 ms · p95 298.956 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 233.956 ms · p95 284.464 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 125.905 ms · p95 152.556 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 105.238 ms · p95 144.056 ms

</details>

- Deployment: Local tool.
- Interface: CLI.
- Host requirements: Linux, Linux user namespaces.
- Workloads: Local commands.
- Host details: Unprivileged use requires user namespaces. The selected flags define what a process can access.
- Isolation: Linux namespaces, selected by command flags.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/containers/bubblewrap#usage).
- [Official setup](https://github.com/containers/bubblewrap#usage).

<a name="resource-cvpaul-sbox"></a>

### cvpaul sbox

Launches local agent processes with explicitly mounted paths. [Project source](https://github.com/cvpaul/sbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab checked the binary identity and ran the native wrapper's policy fixture.

Failure or limitation: The native fixture did not meet the expected policy outcome.

Prerequisites (1 pass) · Scoped policy checks (1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 481.125 ms · p95 513.392 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 853.107 ms · p95 860.143 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-firejail"></a>

### Firejail

Namespaces/seccomp/capabilities. shared kernel. [Project source](https://github.com/netblue30/firejail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran the packaged launcher and measured time to the first validated workload response.

Failure or limitation: The user-installed WSL profile detected nesting and switched to compatibility mode.

Scoped policy checks (1 pass, 1 fail) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 24.444 ms · p95 31.424 ms
- Verified November series / burst / workload readiness · n=5 · p50 39.811 ms · p95 43.2 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-island"></a>

### island

Landlock. [Project source](https://github.com/landlock-lsm/island)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The installed binary ran the same native executable and arithmetic inputs as the matched Linux fixtures.

Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux executable · n=5 · p50 1.282 ms · min 1.268 ms · max 7.177 ms
- archive / excluded series · n=21, 0 succeeded
- archive / excluded series · n=37, 0 succeeded
- archive / excluded series · n=39, 0 succeeded
- archive / excluded series · n=42, 0 succeeded
- archive / excluded series · n=3, 0 succeeded
- archive / excluded series · n=7, 2 succeeded
- archive / excluded series · n=7, 2 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-isolate"></a>

### Isolate

Linux namespaces/chroot/cgroups. [Project source](https://github.com/ioi/isolate)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked the installed binary, the workload wall-time limit and normal cleanup.

Prerequisites (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 129.493 ms · p95 148.112 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 139.314 ms · p95 143.754 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-lxc"></a>

### LXC

Linux namespaces/cgroups. [Project source](https://github.com/lxc/lxc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The container fixture exercised a fresh temporary filesystem and a private networking configuration.

Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 8.528 ms · p95 9.077 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 52.529 ms · p95 54.486 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-minijail"></a>

### Minijail

Namespaces/seccomp/privilege separation. [Project source](https://github.com/google/minijail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The launcher ran the matched native executable using its preload library.

Failure or limitation: An initial run could not load the expected preload library.

Prerequisites (1 blocked) · Scoped policy checks (3 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux executable · n=5 · p50 10.46 ms · min 10.223 ms · max 26.466 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 49.891 ms · p95 66.427 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 25.595 ms · p95 46.382 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-nsjail"></a>

### nsjail

Linux process isolation using namespaces, seccomp and cgroups. [Project source](https://github.com/google/nsjail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab launched the matched native executable for five arithmetic inputs.

Scoped policy checks (3 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux executable · n=5 · p50 4.51 ms · min 4.304 ms · max 14.574 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 123.651 ms · p95 145.096 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 121.172 ms · p95 128.059 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-proot"></a>

### PRoot

Ptrace path virtualization. [Project source](https://github.com/proot-me/PRoot)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab timed the matched Python calculation through PRoot.

Scoped policy checks (1 fail) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / Python under PRoot · n=5 · p50 101.075 ms · min 98.759 ms · max 105.883 ms
- archive / record counts only · n=15, 15 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 3.174 ms · p95 3.576 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 3.591 ms · p95 3.708 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-runbox"></a>

### runbox

Runs processes with separate user, process, and mount namespaces. [Project source](https://github.com/sahilb315/runbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab timed fresh ARM64 Runbox processes and checked the identity of the source and binary. The timed ARM64 environment used QEMU software emulation.

Failure or limitation: A separate native shell run exited successfully without the expected workload marker.

Prerequisites (3 pass) · Scoped policy checks (2 pass, 1 fail) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 23.789 ms · p95 28.76 ms
- Verified November series / burst / workload readiness · n=5 · p50 85 ms · p95 87.946 ms
- archive / excluded series · n=5, 1 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=8, 0 succeeded
- archive / excluded series · n=37, 0 succeeded
- archive / excluded series · n=5, 0 succeeded
- archive / excluded series · n=26, 0 succeeded
- archive / excluded series · n=1, 0 succeeded
- archive / excluded series · n=1, 0 succeeded
- Nov 7 archive / serial / oneshot_full_ms · n=50, 50 succeeded · p50 21.402 ms · p95 23.098 ms
- Nov 7 archive / concurrent / oneshot_full_ms · n=5, 5 succeeded · p50 29.622 ms · p95 31.14 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sacre-bleu"></a>

### sacre bleu

Seccomp/Landlock. [Project source](https://github.com/hsaliak/sacre_bleu)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab compared paired filesystem policy cases using the installed wrapper.

Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=10, 10 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 10.318 ms · p95 10.926 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 11.348 ms · p95 12.589 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sandbox2"></a>

### Sandbox2

Seccomp namespaces broker. [Project source](https://github.com/google/sandboxed-api)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The sandbox ran the common native calculation; the lab also compared the retained build tree with the reviewed source.

Scoped policy checks (3 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux project fixture · n=5 · p50 18.16 ms · min 15.685 ms · max 19.651 ms
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 15.298 ms · p95 16.261 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 18.413 ms · p95 18.969 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-syd"></a>

### Syd

Seccomp user-notify and Landlock. [Project source](https://git.sr.ht/~alip/syd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock launcher ran a workload and the lab measured independent launches and a five-task batch.

Failure or limitation: The user profile rejected the Python 3.12 executable before that workload started.

Prerequisites (1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass, 1 blocked) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 104.26 ms · p95 114.095 ms
- Verified November series / burst / workload readiness · n=5 · p50 113.909 ms · p95 115.746 ms
- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=1, 0 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 86.229 ms · p95 90.158 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 130.873 ms · p95 132.371 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-systemd-run-nspawn"></a>

### systemd-run/nspawn

Systemd namespaces/seccomp/cgroups/container. [Project source](https://github.com/systemd/systemd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab checked container mounts, private networking and resource settings visible to the workload.

Failure or limitation: One wrapper configuration failed the expected resource-limit check.

Scoped policy checks (3 pass, 1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 152.098 ms · p95 166.603 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 165.765 ms · p95 181.443 ms

</details>

- Selection metadata and official setup: Unknown.


## macOS and desktop environments

10 entries. Desktop and macOS execution environments.

<a name="resource-apple-container"></a>

### Apple Container

Apple VZ Linux VM per container. [Project source](https://github.com/apple/container)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab checked host, platform-service and dependency prerequisites for the Apple container CLI.

Failure or limitation: The workstation ran Windows/WSL on x86-64. The required Apple Silicon macOS services were unavailable.

Prerequisites (1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-banksean-sand"></a>

### banksean sand

Apple Containerization. [Project source](https://github.com/banksean/sand)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed the full backend's host and dependency requirements.

Failure or limitation: The backend requires Darwin XPC on a supported Apple Silicon Mac. Those services were unavailable on the workstation.

Prerequisites (1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-coder"></a>

### Coder

Template-selected Docker/Kubernetes/VM. [Project source](https://github.com/coder/coder)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab inspected the retained executable and exercised logout and re-login with the original client.

Prerequisites (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=2, 2 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 15,475.6 ms · p95 18,788.1 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 30,388.5 ms · p95 30,539.7 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-devpod"></a>

### DevPod

Provider Docker/SSH/Kubernetes. [Project source](https://github.com/loft-sh/devpod)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised deletion of an owned workspace and checked the resulting resources.

Failure or limitation: Two initial delete calls used an unsupported SSH configuration option.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 5 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-onorbumbum-sand"></a>

### onorbumbum sand

Apple VZ/Tart Linux or macOS VM. [Project source](https://github.com/onorbumbum/sand)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab compared the SandCore source and retained assets with the host's available virtualization capabilities.

Failure or limitation: The host implementation imports Darwin APIs; the Docker guest option still requires a supported Mac host.

Prerequisites (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-sbox"></a>

### sbox

MacOS Seatbelt. [Project source](https://github.com/qweeze/sbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab exercised the Linux policy compiler and attempted to invoke the enforcement backend.

Failure or limitation: Actual enforcement required the Darwin Seatbelt executable, which was absent on Linux.

Prerequisites (1 blocked) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-shuru"></a>

### Shuru

Apple VZ. experimental Linux ARM64 KVM. [Project source](https://github.com/superhq-ai/shuru)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Linux CLI created fresh KVM guests and measured time to their verified workload response.

Failure or limitation: An early fixture expected a read-only guest write to fail; that expectation did not match the overlay's behavior.

Prerequisites (1 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (4 pass, 1 blocked) · Performance (1 pass) · Test fixture (1 fail)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 578.054 ms
- Verified November series / burst / workload readiness · n=5 · p50 858.243 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-tart"></a>

### Tart

Apple VZ macOS/Linux VM. [Project source](https://github.com/openai/tart)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab checked the retained source and host virtualization inventory.

Failure or limitation: The required Apple virtualization and application frameworks were unavailable on Windows/WSL.

Prerequisites (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-tupper"></a>

### Tupper

Apple Containers. experimental Firecracker. [Project source](https://github.com/lightbearco/tupper)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The SDK attached to guest tasks and timed the first command marker separately from preparation. In the incomplete series, successful serial responses had p50/p95 of 1,313.252/1,968.909 ms; batch responses had 11,392.408/11,879.192 ms. The lab confirmed 49/50 serial and 5/5 batch responses. One failure occurred during task preparation.

Failure or limitation: The pinned adapter's guest could not access a generated host-side configuration file in one profile.

Prerequisites (2 pass, 5 blocked) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass) · Performance (2 partial)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-utm"></a>

### UTM

QEMU or Apple VZ. [Project source](https://github.com/utmapp/UTM)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed both UTM application paths against the host environment.

Failure or limitation: The Apple runtime and frameworks required by the application were unavailable on Windows/WSL.

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.


## Managed execution services

14 entries. Hosted services that provide execution environments.

<a name="resource-aws-agentcore-code-interpreter"></a>

### AWS AgentCore Code Interpreter

AWS managed session sandbox. [Project source](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed the service boundary and exercised the upload-helper component with synthetic input.

Failure or limitation: The hosted execution path required a regional service account and scoped permissions that the lab did not have.

Prerequisites (1 pass) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-blaxel"></a>

### Blaxel

Managed sandbox. [Project source](https://docs.blaxel.ai/Sandboxes/Overview)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed the sandbox client and provisioning prerequisites.

Failure or limitation: No authorized Blaxel workspace, token or workload allocation was available for a hosted run.

Prerequisites (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 190.4 ms · p95 210.2 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 466.1 ms · p95 472.9 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cloudflare-sandbox-sdk"></a>

### Cloudflare Sandbox SDK

Cloudflare Containers. local Docker development. [Project source](https://github.com/cloudflare/sandbox-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the original Worker through Wrangler and Docker, creating a sandbox, executing a command and deleting it. After backup and removal of the source container, a new container recovered the original file contents through restore.

Failure or limitation: The managed Containers profile required an authorized account and deployment. The measured path used local Docker.

Prerequisites (1 pass) · Runtime lifecycle (3 pass) · Scoped policy checks (1 pass) · Performance (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 730.874 ms · p95 816.822 ms
- Verified November series / burst / workload readiness · n=5 · p50 1,089.248 ms · p95 1,273.494 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-codesandbox-sdk"></a>

### CodeSandbox SDK

Managed VM environment. [Project source](https://github.com/codesandbox/codesandbox-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed the SDK and the managed microVM provisioning path.

Failure or limitation: No authorized workspace token or allocation quota was available for a hosted sandbox.

Prerequisites (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-deno-sandbox"></a>

### Deno Sandbox

Managed microVM. [Project source](https://docs.deno.com/sandbox/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab reviewed sandbox provisioning against Deno Deploy prerequisites.

Failure or limitation: No authorized organization with sandbox access and capacity was available for the test.

Prerequisites (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-docker-model-runner-offload"></a>

### Docker Model Runner/Offload

Managed remote engine. [Project source](https://docs.docker.com/offload/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab checked the installed Model Runner and offload service state.

Failure or limitation: Offload was stopped; exercising the cloud backend required a separately authorized session.

Prerequisites (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-fly-sprites"></a>

### Fly Sprites

Managed Firecracker service. [Project source](https://docs.sprites.dev/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab exercised local SDK functions with synthetic inputs and reviewed the historical record. Two SDK cases covered URL path encoding and conversion to a TLS WebSocket URL.

Failure or limitation: The managed backend required a provider account outside the workstation-only test scope.

Prerequisites (1 blocked) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-hopx"></a>

### Hopx

Managed sandbox. [Project source](https://hopx.ai/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab ran synthetic component checks on local SDK functions. Three cases covered option serialization, missing-template validation and timeout handling.

Failure or limitation: The managed backend required a provider account outside the workstation-only test scope.

Prerequisites (1 blocked) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-koyeb-sandboxes"></a>

### Koyeb Sandboxes

Managed sandbox. [Project source](https://www.koyeb.com/docs/sandboxes)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab checked local SDK functions with synthetic inputs. Seven cases checked normalization of IPv4, IPv6 and CIDR inputs and rejection of invalid input.

Failure or limitation: The managed backend required a provider account outside the workstation-only test scope.

Prerequisites (1 blocked) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 217.07 ms · p95 232.45 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,205.2 ms · p95 1,206.58 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-modal"></a>

### Modal

Managed sandbox isolation. [Project source](https://modal.com/docs/guide/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The lab ran local SDK component fixtures with synthetic inputs. Three argument checks covered a valid argument vector, an invalid element type and an oversized vector.

Failure or limitation: A live workload required an authorized remote account outside the workstation-only scope.

Prerequisites (1 blocked) · Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-northflank"></a>

### Northflank

Managed/BYOC sandbox platform. [Project source](https://northflank.com/product/sandboxes)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab reviewed the public SDK and the managed sandbox provisioning boundary.

Failure or limitation: The named sandbox runs on a remote backend and no authorized account was supplied.

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-runloop"></a>

### Runloop

Managed devboxes. [Project source](https://www.runloop.ai/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab checked SDK transport serialization with synthetic input.

Failure or limitation: The managed execution backend required an authorized account outside the local test scope.

Components (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-sandy"></a>

### Sandy

Firecracker/KVM. [Project source](https://github.com/Weftsh/sandy)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original SDK ran a command in the developer namespace. A separate check opened five distinct sessions.

Failure or limitation: The production Firecracker profile lacked the matching guest kernel and runtime assets.

Prerequisites (2 blocked, 1 partial) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / startup / ready_ms · n=3, 3 succeeded · p50 19,849.655 ms · p95 20,089.442 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 241.92 ms · p95 277.988 ms
- archive / snapshot / restore_ms · n=5, 5 succeeded · p50 4.202 ms · p95 4.817 ms
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 232.418 ms · p95 254.138 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 632.136 ms · p95 944.029 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-vercel-sandbox"></a>

### Vercel Sandbox

Managed Firecracker. [Project source](https://vercel.com/docs/vercel-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab reviewed the SDK and the remote sandbox execution path.

Failure or limitation: The managed backend required an authorized provider account outside the workstation-only scope.

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.


## MicroVM tools

28 entries. Tools for creating or operating small virtual machines.

<a name="resource-aegisvm"></a>

### AegisVM

Cloud Hypervisor Linux. libkrun macOS. [Project source](https://github.com/xfeldman/aegisvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 2 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock CLI started guests and ran a command before teardown. For successful responses in the incomplete series, serial p50/p95 were 17,593.324/20,101.206 ms and burst p50/p95 were 37,406.902/37,887.289 ms. The lab confirmed 44/50 serial and 5/5 batch responses.

Failure or limitation: Some attempted launches produced no confirmed guest response; the atlas excludes them from response-time percentiles.

Prerequisites (2 pass) · Runtime lifecycle (5 pass, 2 fail) · Scoped policy checks (1 pass) · Performance (4 partial) · Source review (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-agent-vm-karuboniru"></a>

### agent-vm karuboniru

Rootless libkrun KVM plus VMM confinement. [Project source](https://github.com/karuboniru/agent-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock CLI ran a guest command on Fedora with libkrun and timed the first verified response.

Failure or limitation: An earlier private-Linux profile returned exit code 125 when the launcher tried to write its sandbox file.

Prerequisites (2 pass, 1 fail, 2 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 18,029.324 ms · p95 19,655.384 ms
- Verified November series / burst / workload readiness · n=5 · p50 89,020.095 ms · p95 89,764.011 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-agentenv"></a>

### AgentENV

Firecracker/KVM. [Project source](https://github.com/kvcache-ai/AgentENV)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 8 passing, 2 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock CLI restored a local snapshot and ran a guest command. Time was measured from start to the first verified guest response. After source VM deletion, the restored guest recovered the original file and a saved in-memory value in distinct fixtures.

Failure or limitation: In the default 60-second readiness profile the guest booted, but the client did not receive readiness before its deadline.

Prerequisites (2 pass, 5 blocked) · Runtime lifecycle (6 pass, 2 fail, 2 blocked) · Scoped policy checks (2 pass) · Snapshots (1 pass)

<details><summary>Measurement records</summary>

- Verified November series (snapshot restore) / serial / workload readiness · n=50 · p50 11,742.423 ms · p95 13,541.545 ms
- Verified November series (snapshot restore) / burst / workload readiness · n=5 · p50 40,662.318 ms · p95 44,505.341 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-agentsafe"></a>

### agentsafe

Provides microVMs for agent workloads with per-request isolation and capability policies. [Project source](https://github.com/sarthak30/agentsafe)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.

**Atlas test results**

The internal QEMU component booted and the lab checked cleanup of the owned VM.

Failure or limitation: The inspected CLI did not complete workload delivery and policy attachment end to end.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,964.058 ms · p95 2,017.426 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,083.148 ms · p95 2,118.253 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-arrakis"></a>

### Arrakis

Cloud Hypervisor/KVM. [Project source](https://github.com/abshkbh/arrakis)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the stock guest command in the release-36 profile with an eight-vCPU parent.

Failure or limitation: In the 30% RAM profile the guest command service did not accept a connection and exec returned HTTP 500.

Prerequisites (2 pass) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass) · Source review (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=5, 4 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,530.289 ms · p95 2,108.447 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,120.141 ms · p95 2,135.861 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-avkcode-firecracker-sandbox"></a>

### avkcode firecracker-sandbox

Firecracker listed in the research sources. Source availability could not be confirmed on November 30, 2026. [Project source](https://github.com/avkcode/firecracker-sandbox)

- Source availability: Availability unverified.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original wrapper ran arithmetic inside a compatible Ubuntu guest. The atlas retained a separate historical timing series.

Failure or limitation: The exact Debian image assigned to the original profile could not be obtained.

Prerequisites (4 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 930.939 ms · p95 968.896 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,030.386 ms · p95 1,042.351 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-ayush-sandbox"></a>

### ayush sandbox

Firecracker/KVM. [Project source](https://github.com/ayush6624/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab recounted the earlier series and exercised cold creation through the original API.

Failure or limitation: The control plane became ready, but cold creation did not return a sandbox within the 72-second client deadline.

Prerequisites (1 fail, 1 blocked) · Runtime lifecycle (1 pass, 2 fail) · Scoped policy checks (2 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=3, 0 succeeded
- archive / record counts only · n=3, 3 succeeded
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-boxlite"></a>

### BoxLite

KVM microVM. [Project source](https://github.com/boxlite-ai/boxlite)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The SDK restored disk snapshots after changing a file. The stopped-instance snapshot recovered the earlier file contents.

Failure or limitation: The live-snapshot case did not roll back the file to its expected contents.

Runtime lifecycle (2 pass, 1 fail) · Scoped policy checks (5 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 719.537 ms · p95 764.49 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 845.603 ms · p95 961.22 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-bunkervm"></a>

### bunkervm

Provides virtual-machine checkpoints for debugging and restoring agent workloads. [Project source](https://github.com/ashishgituser/bunkervm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original 0.14.0 SDK launched Firecracker guests. The clock ended at the first correct guest response; five pilot launches were excluded.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 5,759.183 ms · p95 5,773.905 ms
- Verified November series / burst / workload readiness · n=5 · p50 5,918.662 ms · p95 5,923.617 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 5,684.197 ms · p95 5,918.95 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 6,011.543 ms · p95 6,011.754 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-celestoai-smolvm"></a>

### CelestoAI SmolVM

Firecracker/QEMU/libkrun listed in the research sources. [Project source](https://github.com/CelestoAI/celesto)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised guest creation and recorded the setup history of its VM fixtures.

Failure or limitation: Early attempts used an invalid instance name, an incompatible boot-image format and a missing socket directory.

Prerequisites (3 fail) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,349.948 ms · p95 1,424.447 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,682.788 ms · p95 1,890.158 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,375.405 ms · p95 1,440.744 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,122.794 ms · p95 2,218.319 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cleanroom-sporevm"></a>

### Cleanroom SporeVM

SporeVM KVM. [Project source](https://github.com/buildkite/cleanroom)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Setup failed.

**Atlas test results**

The lab attempted a fresh SporeVM payload and checked the CPU profile reported through KVM.

Failure or limitation: The approved guest CPU profile required Intel identification. The AMD workstation failed the launcher's KVM check before a workload ran.

Prerequisites (1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-cocoon-sandbox"></a>

### Cocoon sandbox

Cloud Hypervisor/KVM. [Project source](https://github.com/cocoonstack/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

In a six-vCPU cold-start pilot, five concurrent guests returned their commands in 44.959–58.734 s.

Failure or limitation: The two-vCPU batch missed the service deadline. In a separate six-vCPU series, the control also timed out after 90.621 s before the planned series could start.

Prerequisites (2 pass) · Runtime lifecycle (2 pass) · Scoped policy checks (1 pass) · Performance (1 blocked) · Source review (1 pass)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-crucible"></a>

### Crucible

Firecracker/KVM. [Project source](https://github.com/gnana997/crucible)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab launched three fresh VMs with the original product and checked a scoped workload fixture in each.

Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cubesandbox"></a>

### CubeSandbox

RustVMM/KVM guest kernel. [Project source](https://github.com/TencentCloud/CubeSandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The stock Cubelet created a sandbox, mutated a task, paused it and attempted restore on local ext4. On ext4, pause created a snapshot directory, but restore stopped at an image-version check.

Failure or limitation: A separate XFS profile did not obtain its required child PID. The exact underlying fault remained unresolved.

Prerequisites (2 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Snapshots (1 partial) · Setup attempts (4 blocked)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 1,541.65 ms
- Archived certificate / readiness / burst · n=5 · p50 1,591.7 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 1,050.6 ms · p95 1,055 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 1,058.3 ms · p95 1,059.3 ms
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-flintlock"></a>

### flintlock

Firecracker/KVM lifecycle. [Project source](https://github.com/liquidmetal-dev/flintlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab attempted guest readiness with an owned Firecracker fixture.

Failure or limitation: The configured socket-directory path was 63 characters; the product accepted at most 48. That attempt stopped before guest boot.

Prerequisites (1 fail) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 704.2 ms · p95 775.6 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 1,140 ms · p95 1,515.4 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-forkd"></a>

### forkd

Firecracker/KVM. [Project source](https://github.com/deeplethe/forkd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original CLI forked guests from a warm snapshot. The lab timed the guest ping and separately checked whether heap and disk state survived.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 1,056.242 ms
- Verified November series / serial / verified guest response · n=50 · p50 1,204.781 ms
- Verified November series / burst / workload readiness · n=5 · p50 1,064.763 ms
- Verified November series / burst / verified guest response · n=5 · p50 1,219.132 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=3, 3 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-gondolin"></a>

### Gondolin

QEMU microVM. [Project source](https://github.com/earendil-works/gondolin)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original SDK ran paired guests and checked state across checkpoint branches. Two guests restored from the same snapshot both recovered the saved file. A subsequent change in one guest was absent from the other.

Prerequisites (2 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 2,827.419 ms
- Archived certificate / readiness / burst · n=5 · p50 2,951.188 ms
- archive / record counts only · n=3, 3 succeeded
- archive / record counts only · n=3, 3 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-hhtpcd-firecracker-sandbox"></a>

### hhtpcd firecracker-sandbox

Firecracker listed in the research sources. [Project source](https://github.com/hhtpcd/firecracker-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the documented local guest and verified a response over SSH; it also recounted earlier timings.

Failure or limitation: The exact historical CI kernel returned HTTP 404 and the legacy Ubuntu overlay was unavailable.

Prerequisites (1 pass, 6 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 929.839 ms · p95 1,009.588 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,063.425 ms · p95 1,109.258 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-k7"></a>

### K7

Virtual machine project whose backend needs further validation. [Project source](https://github.com/katakate/k7)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.

**Atlas test results**

The lab exercised API and node-provisioning components and checked cleanup.

Failure or limitation: The node installer stopped at an image-pull stage. The recorded diagnostics did not establish a more specific cause.

Prerequisites (2 pass) · Runtime lifecycle (3 blocked) · Components (5 pass) · Runtime components (3 pass, 3 fail, 4 blocked)

<details><summary>Measurement records</summary>

- archive / excluded series · n=3, 0 succeeded
- archive / excluded series · n=1, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-krunvm"></a>

### krunvm

Libkrun/KVM or HVF. [Project source](https://github.com/libkrun/krunvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab booted real guests, checked a workload response and observed restart behavior.

Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 535.1 ms · p95 569 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 647.4 ms · p95 647.9 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-matchlock"></a>

### Matchlock

Firecracker Linux. Apple VZ macOS. [Project source](https://github.com/jingkaihe/matchlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The atlas retained an earlier lifecycle and cleanup record for the original launcher.

Failure or limitation: The follow-up review ended before additional launches.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,400.708 ms · p95 1,612.58 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,421.342 ms · p95 1,627.932 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,421.931 ms · p95 1,467.781 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 2,299.378 ms · p95 2,300.909 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-microsandbox"></a>

### microsandbox

Libkrun KVM. [Project source](https://github.com/superradcompany/microsandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The SDK fixture branched guest memory and checked whether two children could mutate it independently.

Failure or limitation: The first entry point lacked the matching firmware. Another fixture initially read the wrong SDK output field.

Prerequisites (3 fail) · Runtime lifecycle (1 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 582.915 ms · p95 646.026 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 819.127 ms · p95 844.378 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 744.746 ms · p95 789.119 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 793.09 ms · p95 812.502 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-nervos"></a>

### nervos

Firecracker listed in the research sources. [Project source](https://github.com/ashishgituser/nervos)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The original VM manager returned a verified guest command over vsock and the lab measured independent starts.

Failure or limitation: The old hosted bundle was unavailable; current package sizes exceeded the historical 256 MiB recipe.

Prerequisites (1 pass, 2 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 5,688.317 ms · p95 5,703.893 ms
- Verified November series / burst / workload readiness · n=5 · p50 5,892.172 ms · p95 5,893.099 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-pandastack"></a>

### PandaStack

Provides a self-hosted control plane for disposable Firecracker microVM sandboxes and managed PostgreSQL instances. [Project source](https://github.com/pandastack-io/pandastack-ai)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab inventoried retained assets and WSL capacity. The atlas separately reports a historical median of 2,434 ms to first successful exec.

Failure or limitation: The November review stopped after inventory and before the prepared workload ran.

Prerequisites (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=3, 0 succeeded
- archive / excluded series · n=3, 0 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 2,439 ms · p95 3,064 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,434 ms · p95 2,671 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-slok-sbx"></a>

### slok sbx

Firecracker/KVM. [Project source](https://github.com/slok/sbx)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

The November assignment recorded no new execution. A separate archived profile measured the start step through SSH readiness at a median of 1,909 ms.

Failure or limitation: The later assignment stopped before another runtime test.

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=3, 3 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,828 ms · p95 1,873 ms
- Nov 7 archive / concurrent / excluded series · n=5, 1 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-smolvm-smol-machines"></a>

### smolvm smol-machines

Libkrun KVM. [Project source](https://github.com/smol-machines/smolvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab branched a guest with a value held in volatile memory and checked independent mutations in the children.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 521.834 ms · p95 693.33 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 686.574 ms · p95 689.147 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-torkbot-sandbox"></a>

### torkbot sandbox

Libkrun/KVM or HVF. [Project source](https://github.com/torkbot/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised a guest fixture and checked its connectivity against a test-owned listener.

Failure or limitation: The initial listener fixture addressed the wrong endpoint, so it could not establish its positive control.

Prerequisites (1 fail) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 648.119 ms · p95 708.071 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 707.689 ms · p95 722.51 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 629.239 ms · p95 665.907 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 736.485 ms · p95 743.421 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-workdir"></a>

### Workdir

Firecracker execution with a jailer and a separate mock mode. [Project source](https://github.com/mv37-org/workdir)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.

**Atlas test results**

The November assignment stopped before a new workload ran. A separate historical series reported a median of 2,928 ms from creation to successful exec.

Failure or limitation: No new run was attempted in the November assignment.

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=3, 3 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 1,279 ms · p95 1,482 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 2,928 ms · p95 2,948 ms

</details>

- Selection metadata and official setup: Unknown.


## Process sandbox tools

20 entries. Tools that constrain individual processes or commands.

<a name="resource-amazing-sandbox"></a>

### Amazing Sandbox

Docker/bwrap/Seatbelt. [Project source](https://github.com/ashishb/amazing-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran the container-backed command path and checked container removal after normal exit.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 287.455 ms · p95 345.926 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 517.286 ms · p95 522.102 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 294.771 ms · p95 366.38 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 579.93 ms · p95 580.697 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-anthropic-sandbox-runtime"></a>

### Anthropic sandbox-runtime

Bubblewrap Linux. Seatbelt macOS. [Project source](https://github.com/anthropics/sandbox-runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab ran a workload with the runtime wrapper, examined the resulting process configuration and checked normal exit.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,285.163 ms · p95 1,365.431 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 636.788 ms · p95 678.353 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-boxed"></a>

### boxed

Docker/Firecracker/WASM listed in the research sources. [Project source](https://github.com/akshayaggarwal99/boxed)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab observed the cleanup of resources created by the API fixture.

Failure or limitation: The first client attempted to parse a response body after HTTP 204.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 390.467 ms · p95 421.698 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 554.235 ms · p95 558.567 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 405.176 ms · p95 438.685 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 580.693 ms · p95 589.048 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-coderunner"></a>

### coderunner

Runs agent code in a local sandbox with configurable host mounts and network access. [Project source](https://github.com/instavm/coderunner)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked the retained image and engine and observed cleanup of a test-owned container.

Failure or limitation: The exact historical image digest and the original engine endpoint were unavailable for a repeat of that profile.

Prerequisites (1 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (3 pass)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 4,250.16 ms · p95 4,299.38 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 4,476.76 ms · p95 4,478.77 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-srt-codex-helper"></a>

### Codex sandbox helper

Bubblewrap/seccomp Linux. Windows token/AppContainer variants. [Project source](https://github.com/openai/codex)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The helper ran a paired read-only and writable directory fixture.

Failure or limitation: The initial run lacked its bubblewrap dependency.

Prerequisites (1 blocked) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 52.568 ms · p95 108.043 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 26.2 ms · p95 67.23 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-dify-sandbox"></a>

### Dify sandbox

Linux seccomp/process sandbox. [Project source](https://github.com/langgenius/dify-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab launched new containers and measured elapsed time through the first correct Python API response; it checked removal afterward.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (4 pass, 2 blocked) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 2,386.227 ms · p95 2,546.009 ms
- Verified November series / burst / workload readiness · n=5 · p50 3,187.241 ms · p95 3,301.914 ms
- archive / excluded series · n=32, 28 succeeded
- archive / excluded series · n=30, 23 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-fence"></a>

### Fence

Wraps commands with configurable filesystem rules and blocks network access by default. [Project source](https://github.com/use-tusk/fence)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised explicit file policy and environment handling with synthetic fixtures.

Scoped policy checks (4 pass, 1 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 182.31 ms · p95 198.553 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 159.142 ms · p95 193.995 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-go-judge"></a>

### go-judge

Linux namespaces/cgroups/seccomp. [Project source](https://github.com/criyle/go-judge)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab submitted real requests using the configured root filesystem and inspected the binary identity.

Failure or limitation: A historical root filesystem configuration could no longer execute its shell.

Prerequisites (1 pass) · Scoped policy checks (1 pass, 1 blocked)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 31.835 ms · p95 72.727 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 32.18 ms · p95 54.416 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 96.356 ms · p95 96.999 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-greywall"></a>

### Greywall

Wraps coding-agent processes on Linux and macOS with configurable filesystem, network, and system-call restrictions. [Project source](https://github.com/greyhavenhq/greywall)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.

**Atlas test results**

The lab compared file policy, environment handling and state across successive sessions.

Failure or limitation: Some policy and session-state observations differed from the fixture expectations.

Scoped policy checks (3 pass, 2 fail)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 571.774 ms · p95 586.538 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 547.578 ms · p95 594.604 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-heimdall-sandbox"></a>

### Heimdall sandbox

Bubblewrap plus Landlock Linux. Seatbelt macOS. [Project source](https://github.com/casualjim/heimdall-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The installed Heimdall wrapper ran a normal-exit cleanup check. Its exact build-to-source correspondence remained unknown.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 47.182 ms · p95 57.027 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 17.149 ms · p95 62.862 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-isobox"></a>

### isobox

gVisor Linux. AppContainer Windows. Seatbelt macOS. [Project source](https://github.com/can1357/isobox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The review checked retained binary provenance and earlier observations. In the historical timing fixture, median time to first stdout byte was 94.713 ms.

Failure or limitation: The planned privileged follow-up was withheld because it could affect the shared WSL network.

Prerequisites (1 pass) · Scoped policy checks (1 fail, 1 blocked)

<details><summary>Measurement records</summary>

- archive / excluded series · n=5, 0 succeeded
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 71.253 ms · p95 156.323 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 94.713 ms · p95 110.466 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-judge0-ce"></a>

### Judge0 CE

Code execution service using Isolate inside Docker. [Project source](https://github.com/judge0/judge0)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab submitted jobs through the stock queue and timed POST to Accepted, including a 500 ms job. In the two-vCPU profile, serial p95 was 1.075 s and five simultaneous submissions had p95 2.113 s. The separate three-vCPU series used the same Accepted boundary.

Failure or limitation: One earlier three-vCPU setup stopped during image import under a host storage guard. The completed warm-queue series is recorded separately.

Prerequisites (3 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass) · Performance (1 pass, 1 partial)

<details><summary>Measurement records</summary>

- Verified November series (3 vCPU) / serial / workload completion · n=50 · p50 1,041.886 ms · p95 1,072.425 ms
- Verified November series (3 vCPU) / burst / workload completion · n=5 · p50 1,050.66 ms · p95 1,057.647 ms
- archive / record counts only · n=5, 5 succeeded
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Deployment: Self-hosted.
- Interface: HTTP API.
- Host requirements: Docker, Linux.
- Workloads: Code submissions.
- Host details: The linked deployment uses Docker Compose on Linux. Check the cgroup requirement for the selected release.
- Isolation: Unknown.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/judge0/judge0/blob/master/CHANGELOG.md#deployment-procedure), [Source 2](https://ce.judge0.com/).
- [Official setup](https://github.com/judge0/judge0/blob/master/CHANGELOG.md#deployment-procedure).

<a name="resource-microbox"></a>

### Microbox

Runs Linux root filesystem images using Linux namespaces and configurable bind mounts. [Project source](https://github.com/hqarroum/microbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab examined cgroup accounting for the workload and checked resource cleanup.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 129.788 ms · p95 142.595 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 115.685 ms · p95 129.377 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-minimal"></a>

### Minimal

Linux namespaces. macOS libkrun. [Project source](https://github.com/gominimal/minimal)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab activated a session and used session exec to verify a command result.

Failure or limitation: Earlier activation attempts hit a user-namespace prerequisite and a configuration composition failure. A later profile returned a verified guest response.

Prerequisites (5 pass, 2 fail, 2 blocked) · Runtime lifecycle (1 pass, 2 blocked) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 785.44 ms
- Archived certificate / readiness / burst · n=5 · p50 3,189.991 ms
- archive / record counts only · n=3, 3 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-nono"></a>

### nono

Applies filesystem access rules to local commands using operating-system sandbox features. [Project source](https://github.com/nolabs-ai/nono)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

Version 0.80.0 exercised filesystem snapshot preview and restore after changes. A separate fixture timed the matched native calculation. Preview left both edits in place. Restore recovered the original bytes and removed the file added after the snapshot.

Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux project fixture · n=5 · p50 45.169 ms · min 44.501 ms · max 105.589 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 68.313 ms · p95 87.687 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 44.651 ms · p95 73.904 ms

</details>

- Deployment: Local tool.
- Interface: CLI.
- Host requirements: Linux, macOS.
- Workloads: Local commands.
- Host details: Platform support depends on Landlock on Linux or Seatbelt on macOS.
- Isolation: Linux Landlock or macOS Seatbelt.
- Documentation reviewed 2026-11-30. [Source 1](https://nono.sh/docs/quickstart), [Source 2](https://www.nono.sh/os-sandbox).
- [Official setup](https://nono.sh/docs/quickstart).

<a name="resource-pent"></a>

### Pent

Runs an agent and its child processes under an explicit permission policy. [Project source](https://github.com/valentinradu/pent)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab tested file and environment handling and compared two networking modes with a test-owned listener.

Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 43.885 ms · p95 66.144 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 17.31 ms · p95 50.799 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-piston"></a>

### Piston

Code execution service using Isolate inside Docker. [Project source](https://github.com/engineer-man/piston)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab installed a package in the isolated VM and timed the first Bash response through the interactive WebSocket API.

Failure or limitation: An initial privileged container launch was not authorized; that attempt ended before starting the product.

Prerequisites (3 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 13.595 ms · p95 20.185 ms
- Verified November series / burst / workload readiness · n=5 · p50 38.678 ms · p95 42.432 ms
- archive / excluded series · n=23, 0 succeeded
- archive / exec_ready_ms · n=5, 5 succeeded · p50 28.19 ms · p95 37.195 ms
- archive / exec_ready_ms · n=20, 20 succeeded · p50 16.846 ms · p95 36.138 ms
- archive / exec_ready_ms · n=1, 1 succeeded · p50 37.668 ms · p95 37.668 ms

</details>

- Deployment: Self-hosted.
- Interface: HTTP API.
- Host requirements: Docker, Linux.
- Workloads: Code submissions.
- Host details: The all-in-one deployment documents Docker, cgroup v2, and Node.js 15 or later.
- Isolation: Isolate in the documented Docker deployment.
- Documentation reviewed 2026-11-30. [Source 1](https://github.com/engineer-man/piston#getting-started), [Source 2](https://github.com/engineer-man/piston#security).
- [Official setup](https://github.com/engineer-man/piston#getting-started).

<a name="resource-sandlock-bkmashiro"></a>

### Sandlock bkmashiro

Landlock/seccomp/user notification shared kernel. [Project source](https://github.com/bkmashiro/Sandlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The sandbox ran the matched native calculation with the same executable and five inputs.

Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Matched calculation / native Linux executable · n=5 · p50 4.125 ms · min 4.078 ms · max 10.507 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 47.055 ms · p95 67.244 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 16.589 ms · p95 59.187 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sandlock-multikernel"></a>

### Sandlock multikernel

Landlock/seccomp/user notification shared kernel. [Project source](https://github.com/multikernel/sandlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked backend prerequisites and validated supported combinations of runtime settings.

Failure or limitation: The host ABI lacked prerequisites for strict mode.

Prerequisites (2 blocked) · Scoped policy checks (1 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=5, 0 succeeded
- archive / excluded series · n=5, 0 succeeded
- archive / excluded series · n=5, 0 succeeded
- Nov 7 archive / serial / ready_ms · n=50, 50 succeeded · p50 8.707 ms · p95 9.685 ms
- Nov 7 archive / concurrent / ready_ms · n=5, 5 succeeded · p50 9.362 ms · p95 9.542 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-swe-rex"></a>

### SWE-ReX

Local/Docker/remote deployment. [Project source](https://github.com/SWE-agent/SWE-ReX)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked whether reset removed a file created in the temporary directory.

Failure or limitation: Early setup attempts failed on base-image resolution and a Python binary dependency mismatch.

Prerequisites (1 pass, 1 fail) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,229.959 ms · p95 1,235.075 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,252.888 ms · p95 1,264.254 ms

</details>

- Selection metadata and official setup: Unknown.


## Unikernels and confidential computing

5 entries. Specialized guest systems and protected computation.

<a name="resource-gramine"></a>

### Gramine

SGX library OS or direct mode. [Project source](https://github.com/gramineproject/gramine)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Linux-direct profile ran the shipped manifest generator and a guest command. The clock ended at the verified readiness line.

Failure or limitation: Early manifests lacked a loader entry or a generator dependency. The workstation lacked Intel SGX for the hardware-enclave profile.

Prerequisites (1 pass, 4 fail, 4 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 30.141 ms · p95 36.371 ms
- Verified November series / burst / workload readiness · n=5 · p50 118.037 ms · p95 120.401 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-inclavare-containers"></a>

### Inclavare Containers

SGX/enclave OCI runtime rune. [Project source](https://github.com/inclavare-containers/inclavare-containers)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab reviewed the required enclave hardware against the recorded workstation inventory.

Failure or limitation: The AMD host and WSL guest lacked Intel SGX support and the required devices.

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-occlum"></a>

### Occlum

Intel SGX library OS. [Project source](https://github.com/occlum/occlum)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.

**Atlas test results**

The lab compared the enclave launch prerequisites with the recorded CPU and WSL devices.

Failure or limitation: Intel SGX and the required enclave device were unavailable on this workstation.

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-unikraft-kraftkit"></a>

### Unikraft KraftKit

QEMU/Firecracker unikernel. [Project source](https://github.com/unikraft/kraftkit)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The CLI created and started named guests, checked arithmetic in guest output, exercised pause/resume and verified removal.

Failure or limitation: The retained small guest lacked the interfaces needed for the planned general Python/Node workload.

Prerequisites (1 pass) · Runtime lifecycle (5 pass) · Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 459.628 ms
- Verified November series / burst / workload readiness · n=5 · p50 790.82 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 1,670 ms · p95 1,843 ms
- archive / startup / ready_ms · n=5, 5 succeeded · p50 1,536 ms · p95 1,728 ms
- archive / snapshot / excluded series · n=5, 0 succeeded
- Nov 7 archive / serial / excluded series · n=0, 0 succeeded
- Nov 7 archive / concurrent / excluded series · n=0, 0 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-urunc"></a>

### urunc

OCI-to-unikernel VMM backends. [Project source](https://github.com/urunc-dev/urunc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab measured OCI creation through the guest readiness line. A historical attempt confirmed 47/50 serial and 2/5 concurrent guest responses.

Failure or limitation: In the historical series the delete command returned a nonzero result on all 55 attempts; cleanup was checked separately from guest readiness.

Prerequisites (1 pass) · Runtime lifecycle (1 pass, 1 fail) · Scoped policy checks (3 pass, 1 fail) · Performance (1 pass, 1 fail)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 6,258.548 ms · p95 6,410.142 ms
- Verified November series / burst / workload readiness · n=5 · p50 23,803.063 ms · p95 25,542.653 ms
- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=5, 2 succeeded
- archive / record counts only · n=2, 2 succeeded
- archive / excluded series · n=2, 0 succeeded
- archive / excluded series · n=50, 47 succeeded

</details>

- Selection metadata and official setup: Unknown.


## Virtualization libraries and building blocks

11 entries. Components for embedding or assembling virtualization.

<a name="resource-agentfs"></a>

### AgentFS

Filesystem layer for agent workloads. [Project source](https://github.com/tursodatabase/agentfs)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab exercised the real Python SDK storage component and timed the CLI through the first ordinary Python response.

Prerequisites (3 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 pass, 1 blocked)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 160.338 ms · p95 175.888 ms
- Verified November series / burst / workload readiness · n=5 · p50 256.536 ms · p95 262.524 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-apple-containerization"></a>

### Apple Containerization

Swift VZ library. [Project source](https://github.com/apple/containerization)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab built the Linux cctl path and timed real guests with Cloud Hypervisor and KVM.

Failure or limitation: The first Linux build lacked compression and archive development libraries. The separate macOS virtualization backend was unavailable on this host.

Prerequisites (1 pass, 1 blocked) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Performance (1 pass) · Components (2 pass, 1 fail) · Test fixture (1 fail)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 1,705.694 ms
- Verified November series / burst / workload readiness · n=5 · p50 2,928.372 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-cloud-hypervisor"></a>

### Cloud Hypervisor

KVM guest kernel. seccomp/Landlock VMM confinement. [Project source](https://github.com/cloud-hypervisor/cloud-hypervisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab recounted an earlier VMM series. It reports both spawn to guest readiness and boot plus command response.

Prerequisites (2 pass) · Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Recounted historical series / serial / workload readiness · n=50 · p50 947.128 ms
- Recounted historical series / serial / boot plus command response · n=50 · p50 957.257 ms
- Recounted historical series / burst / workload readiness · n=5 · p50 995.295 ms
- Recounted historical series / burst / boot plus command response · n=5 · p50 1,005.432 ms
- archive / record counts only · n=5, 5 succeeded
- archive / record counts only · n=5, 5 succeeded
- archive / excluded series · n=1, 0 succeeded
- Nov 7 archive / serial / boot_to_command_answered_ms · n=50, 50 succeeded · p50 886.9 ms · p95 1,205 ms
- Nov 7 archive / concurrent / boot_to_command_answered_ms · n=5, 5 succeeded · p50 1,444.3 ms · p95 1,619.8 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-crosvm"></a>

### crosvm

KVM. per-device sandboxing. [Project source](https://github.com/google/crosvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab took a native snapshot, stopped the original VM, restored it and compared the result with a cold boot. The restored guest kept its boot ID and tmpfs marker and answered two new commands. A cold boot had a different ID and lacked the marker.

Prerequisites (2 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 2,220 ms
- Archived certificate / readiness / burst · n=5 · p50 2,362 ms
- archive / record counts only · n=3, 3 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-go-sdk"></a>

### firecracker Go SDK

Firecracker client library. [Project source](https://github.com/firecracker-microvm/firecracker-go-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab checked artifact provenance and retained an SDK series measuring machine startup through the guest readiness signal.

Runtime lifecycle (2 pass) · Scoped policy checks (2 pass) · Performance (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- Archived certificate / readiness / serial · n=50 · p50 310.427 ms
- Archived certificate / readiness / burst · n=5 · p50 437.395 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-raw"></a>

### Firecracker raw

KVM virtual machine monitor for running microVM workloads. [Project source](https://github.com/firecracker-microvm/firecracker)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The direct API started a guest that returned an arithmetic result. The atlas also retained earlier startup and snapshot series.

Failure or limitation: In one shutdown attempt the guest CPU halted, but the VMM did not exit within the observation window.

Runtime lifecycle (1 pass, 1 fail) · Scoped policy checks (1 pass) · Components (1 pass)

<details><summary>Measurement records</summary>

- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 915.059 ms · p95 950.024 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 1,125.162 ms · p95 1,141.018 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-hyperlight"></a>

### Hyperlight

KVM/MSHV/WHP microVM library. [Project source](https://github.com/hyperlight-dev/hyperlight)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.

**Atlas test results**

The lab exercised Set/Get across an in-memory snapshot, compared a fresh VM and checked VM and vCPU descriptor cleanup. Another process on the workstation loaded the snapshot and recovered the saved guest-memory value.

Failure or limitation: The lab completed native component controls; the follow-up ended before broader product testing.

Runtime lifecycle (3 pass) · Scoped policy checks (4 pass)

<details><summary>Measurement records</summary>

- archive / oneshot_full_ms · n=5, 5 succeeded · p50 802.257 ms · p95 805.26 ms
- archive / oneshot_full_ms · n=50, 50 succeeded · p50 615.075 ms · p95 649.522 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-libkrun"></a>

### libkrun

Library for embedding KVM and Hypervisor.framework virtual machines. [Project source](https://github.com/libkrun/libkrun)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The C API launched fresh guests. Serial timing ended at guest exit; the burst metric ended at the guest readiness marker. The recorded library was version 1.19.7.

Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload completion · n=50 · p50 740.962 ms
- Verified November series / burst / workload readiness · n=5 · p50 651.263 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-libkrunfw"></a>

### libkrunfw

Guest kernel and firmware companion to libkrun. Source availability could not be confirmed on November 30, 2026. [Project source](https://github.com/libkrun/libkrunfw)

- Source availability: Availability unverified.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.

**Atlas test results**

The lab inspected the firmware ABI and loaded kernel and checked their integration with a guest boot.

Failure or limitation: The firmware library exposes no standalone workload launch interface.

Components (2 pass, 1 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-lima"></a>

### Lima

QEMU/VZ Linux VM. [Project source](https://github.com/lima-vm/lima)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab stopped and deleted its named instance and verified the instance and its owned processes were absent afterward.

Prerequisites (1 pass) · Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- archive / record counts only · n=3, 3 succeeded
- archive / excluded series · n=3, 0 succeeded
- archive / record counts only · n=2, 2 succeeded

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-qemu"></a>

### QEMU

KVM or TCG full system guest. [Project source](https://github.com/qemu/qemu)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The lab measured VMM spawn through a validated guest serial response and reviewed snapshot evidence.

Failure or limitation: An early paired fixture started with its loopback interface down.

Prerequisites (2 pass) · Scoped policy checks (1 pass) · Performance (2 pass) · Components (1 pass) · Test fixture (2 fail)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 554.898 ms
- Verified November series / burst / workload readiness · n=5 · p50 660.128 ms
- archive / serial / exec_ready_ms · n=50, 50 succeeded · p50 1,178.885 ms · p95 2,883.028 ms
- archive / concurrent / exec_ready_ms · n=5, 5 succeeded · p50 874.316 ms · p95 891.057 ms

</details>

- Selection metadata and official setup: Unknown.


## Windows isolation

6 entries. Windows execution and isolation mechanisms.

<a name="resource-appcontainer-lpac"></a>

### AppContainer/LPAC

Windows token SID ACL capability boundary. [Project source](https://learn.microsoft.com/windows/win32/secauthz/appcontainer-isolation)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Windows harness launched children under AppContainer and LPAC profiles. Three children exited successfully and profile deletion returned success.

Runtime lifecycle (1 pass) · Scoped policy checks (2 pass)

<details><summary>Measurement records</summary>

- Archived certificate / appcontainer / serial · n=50 · p50 29.523 ms
- Archived certificate / appcontainer / burst · n=5 · p50 37.891 ms
- Archived certificate / lpac / serial · n=50 · p50 29.701 ms
- Archived certificate / lpac / burst · n=5 · p50 37.076 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-hcs-runhcs"></a>

### HCS/runhcs

Windows process containers or Hyper-V utility VM. [Project source](https://github.com/microsoft/hcsshim)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The Windows preflight inspected the container service, runtime executable and guest bundle.

Failure or limitation: The service was present, but the runhcs executable and a suitable verified Windows root filesystem were unavailable.

Prerequisites (2 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-hyper-v"></a>

### Hyper-V

Hardware VM. [Project source](https://learn.microsoft.com/windows-server/virtualization/hyper-v/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The preflight checked the hypervisor, VM management service, PowerShell module and access to VM inventory.

Failure or limitation: The management query was denied for the current account.

Prerequisites (3 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-microsoft-mxc"></a>

### Microsoft MXC

Windows AppContainer/process containers. Linux bubblewrap backend. [Project source](https://github.com/microsoft/mxc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.

**Atlas test results**

The Windows ProcessContainer profile measured submission through a warm SDK client to a result written by the workload.

Failure or limitation: The first explicit environment omitted two variables required by the Windows SDK.

Prerequisites (1 pass, 1 blocked) · Scoped policy checks (2 pass) · Performance (1 pass)

<details><summary>Measurement records</summary>

- Verified November series / serial / workload readiness · n=50 · p50 106.504 ms · p95 157.882 ms
- Verified November series / burst / workload readiness · n=5 · p50 149.333 ms · p95 170.025 ms
- archive / serial / oneshot_full_ms · n=50, 50 succeeded · p50 162.435 ms · p95 187.051 ms
- archive / concurrent / oneshot_full_ms · n=5, 5 succeeded · p50 219.752 ms · p95 339.86 ms
- archive / serial / oneshot_full_ms · n=50, 50 succeeded · p50 172.487 ms · p95 190.574 ms
- archive / concurrent / oneshot_full_ms · n=5, 5 succeeded · p50 227.593 ms · p95 364.491 ms

</details>

- Selection metadata and official setup: Unknown.

<a name="resource-sandboxie-plus"></a>

### Sandboxie Plus

Windows kernel-driver interception and token restrictions. [Project source](https://github.com/sandboxie-plus/Sandboxie)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The preflight checked the Windows service, driver, installation and launcher.

Failure or limitation: The Sandboxie service, driver and launch binary were absent.

Prerequisites (2 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

<a name="resource-windows-sandbox"></a>

### Windows Sandbox

Hyper-V disposable Windows VM. [Project source](https://learn.microsoft.com/windows/security/application-security/application-isolation/windows-sandbox/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.

**Atlas test results**

The preflight checked whether the Windows Sandbox application and optional feature were available.

Failure or limitation: The executable was absent and the account could not read the optional-feature state.

Prerequisites (2 blocked)

No additional structured timing series in this atlas extract.

- Selection metadata and official setup: Unknown.

## Source availability

Recorded response totals: 179 × 200, 4 × 404, 2 × unverified.

[Measurement notes](METHODOLOGY.md) · [License](LICENSE.md)
