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
- Selection metadata and official setup: Unknown.

<a name="resource-bbag"></a>

### bbag

Bubblewrap namespaces. [Project source](https://github.com/Bulkin/bbag)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-cage"></a>

### cage

Docker. [Project source](https://github.com/pacificsky/cage)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-cco"></a>

### cco

Wraps supported coding-agent CLIs and selects a native macOS or Linux sandbox when available, with Docker as a fallback. [Project source](https://github.com/nikvdp/cco)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-code-on-incus"></a>

### Code on Incus

Runs coding agents inside a Linux system container with the project mounted as a workspace. [Project source](https://github.com/mensfeld/code-on-incus)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-container-use"></a>

### Container Use

Dagger container backend. [Project source](https://github.com/dagger/container-use)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-deepseek-local-sandbox"></a>

### DeepSeek local sandbox

Bubblewrap/Landlock/Windows restricted child. [Project source](https://github.com/deepseek-ai/deepseek-harness)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-eordano-sandboxed-agents"></a>

### eordano sandboxed agents

gVisor/bwrap/microvm.nix/Seatbelt. [Project source](https://github.com/eordano/sandboxed-agents)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-eveland-bwrap"></a>

### eveland bwrap

Bubblewrap namespaces. [Project source](https://github.com/evelandhq/sandbox-bwrap)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-faern-agent-sandbox"></a>

### faern agent-sandbox

Rootless Podman keep-id. [Project source](https://github.com/faern/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-gbrindisi-agentbox"></a>

### gbrindisi agentbox

Container privilege dropping. [Project source](https://github.com/gbrindisi/agentbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-mattolson-agent-sandbox"></a>

### mattolson agent-sandbox

Docker plus proxy sidecar. [Project source](https://github.com/mattolson/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-netclode"></a>

### Netclode

Kata Cloud Hypervisor via k3s. [Project source](https://github.com/angristan/netclode)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 3 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-nixcage"></a>

### nixcage

Bubblewrap Linux. Seatbelt macOS. [Project source](https://github.com/hamidr/nixcage)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-open-interpreter"></a>

### Open Interpreter

Code execution through a backend selected by the CLI or host application. [Project source](https://github.com/openinterpreter/openinterpreter)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-packnplay"></a>

### packnplay

Docker devcontainer. [Project source](https://github.com/obra/packnplay)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-python-firecracker"></a>

### python-firecracker

HTTP service for running Python in a virtual machine. [Project source](https://github.com/okeso/python-firecracker)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-qwenpaw-sandbox"></a>

### QwenPaw sandbox

Bwrap/Landlock/AppContainer/restricted tokens. [Project source](https://github.com/agentscope-ai/QwenPaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-rankgnar-agent-sandbox"></a>

### rankgnar agent-sandbox

Bubblewrap namespaces. [Project source](https://github.com/rankgnar/agent-sandbox)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 0 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-sculptor"></a>

### Sculptor

Containers. [Project source](https://github.com/imbue-ai/sculptor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-shai"></a>

### shai

Runs coding agents in a container with configurable workspace access. [Project source](https://github.com/colony-2/shai)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-strangeclaw"></a>

### strangeClaw

Agent execution with a Firecracker mode. [Project source](https://github.com/itsthestranger/strangeClaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-swe-agent"></a>

### SWE-agent

Docker via environment harness. [Project source](https://github.com/SWE-agent/SWE-agent)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-thomaspeklak-agent-sandbox"></a>

### thomaspeklak agent-sandbox

Rootless Podman. [Project source](https://github.com/thomaspeklak/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-yolobox"></a>

### yolobox

Docker container. [Project source](https://github.com/finbarr/yolobox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.


## Container runtimes

10 entries. Runtimes that launch and isolate container workloads.

<a name="resource-crun"></a>

### crun

Linux namespaces/seccomp/cgroups. [Project source](https://github.com/containers/crun)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.

<a name="resource-crun-vm"></a>

### crun-vm

QEMU/KVM OCI VM. [Project source](https://github.com/containers/crun-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 3 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-containerd"></a>

### Firecracker containerd

Firecracker/KVM via containerd. [Project source](https://github.com/firecracker-microvm/firecracker-containerd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-gvisor"></a>

### gVisor

Userspace kernel for isolating container workloads. [Project source](https://github.com/google/gvisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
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
- Selection metadata and official setup: Unknown.

<a name="resource-podman"></a>

### Podman

Container engine with rootless execution and virtual machines on desktop hosts. [Project source](https://github.com/containers/podman)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-runc"></a>

### runc

OCI runtime built on Linux namespaces and resource controls. [Project source](https://github.com/opencontainers/runc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.

<a name="resource-sysbox"></a>

### Sysbox

Runc-derived user namespace system containers. [Project source](https://github.com/nestybox/sysbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.

<a name="resource-youki"></a>

### youki

Linux namespaces/seccomp/cgroups. [Project source](https://github.com/youki-dev/youki)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.


## Execution services and orchestration

21 entries. Services and controllers that coordinate execution environments.

<a name="resource-aerolvm"></a>

### AerolVM

Containerd/gVisor/Firecracker/WASM/V8 listed in the research sources. [Project source](https://github.com/aerol-ai/microvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-substrate"></a>

### Agent Substrate

Execution platform with a recorded gVisor backend. [Project source](https://github.com/agent-substrate/substrate)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-agent-sandbox-platform"></a>

### Agent-Sandbox platform

Kubernetes sandbox platform with a configurable RuntimeClass. [Project source](https://github.com/agent-sandbox/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-agentscope-runtime"></a>

### AgentScope Runtime

Docker/Kubernetes/provider backends. [Project source](https://github.com/agentscope-ai/agentscope-runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-aio-sandbox"></a>

### AIO Sandbox

Docker container image. runtime supplied externally. [Project source](https://github.com/agent-infra/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-beam-beta9"></a>

### Beam Beta9

gVisor or runc container runtime. [Project source](https://github.com/beam-cloud/beta9)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-daytona-public-core"></a>

### Daytona public core

Container execution in the historical public core reviewed for this study. [Project source](https://github.com/daytonaio/daytona)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-docker-sandboxes"></a>

### Docker Sandboxes

Docker-managed microVM backend version-dependent. [Project source](https://docs.docker.com/ai/sandboxes/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-dormice"></a>

### Dormice

Docker plus gVisor. [Project source](https://github.com/BitMiracle-AI/Dormice)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-e2b-embed"></a>

### E2B Embed

Firecracker KVM. [Project source](https://github.com/e2b-dev/runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-hullwork-sandbox"></a>

### Hullwork sandbox

gVisor Kubernetes Pod. [Project source](https://github.com/hullwork/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Setup failed.
- Selection metadata and official setup: Unknown.

<a name="resource-incus"></a>

### Incus

LXC shared kernel or QEMU VM. [Project source](https://github.com/lxc/incus)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-ironclaw"></a>

### IronClaw

One-shot MCP execution with a gVisor profile in the research. [Project source](https://github.com/IronSecCo/ironclaw)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-kilntainers"></a>

### Kilntainers

Provides ephemeral Linux sandboxes to agents through MCP. [Project source](https://github.com/Kiln-AI/Kilntainers)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-mitos"></a>

### Mitos

Firecracker-based runtime studied through a local Go module profile. [Project source](https://github.com/mitos-run/mitos)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-nvidia-openshell"></a>

### NVIDIA OpenShell

Policy supervisor and sandbox orchestration for Docker and Kubernetes. [Project source](https://github.com/NVIDIA/OpenShell)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-openkruise-agents"></a>

### OpenKruise Agents

Kubernetes RuntimeClass-dependent. [Project source](https://github.com/openkruise/agents)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-opensandbox"></a>

### OpenSandbox

Sandbox execution service with a Docker profile in the research. [Project source](https://github.com/opensandbox-group/OpenSandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-sig-agent-sandbox"></a>

### SIG agent-sandbox

Kubernetes sandbox resources with runc and gVisor profiles in the research. [Project source](https://github.com/kubernetes-sigs/agent-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.


## Historical projects

4 entries. Projects retained for historical context.

<a name="resource-clear-containers"></a>

### Clear Containers

Historical hypervisor OCI runtime. [Project source](https://github.com/clearcontainers/runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-ignite"></a>

### ignite

Firecracker/KVM via OCI. [Project source](https://github.com/weaveworks/ignite)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-nabla-containers"></a>

### Nabla Containers

Unikernel OCI runtime. [Project source](https://github.com/nabla-containers/runnc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-runv"></a>

### runV

Historical hypervisor OCI runtime. [Project source](https://github.com/hyperhq/runv)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 4 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.


## Language runtimes and WebAssembly

16 entries. Embedded language engines and WebAssembly runtimes.

<a name="resource-bvisor"></a>

### bVisor

Embedded Bash implementation for agent command execution. [Project source](https://github.com/butter-dot-dev/bvisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-conch"></a>

### conch

Runs a Bash-compatible shell in a WebAssembly sandbox using Wasmtime. [Project source](https://github.com/sd2k/conch)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-deno"></a>

### Deno

JS permission model, subprocess if explicitly granted. [Project source](https://github.com/denoland/deno)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-extism"></a>

### Extism

WebAssembly plugin runtime for embedding extensions. [Project source](https://github.com/extism/extism)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-isolated-vm"></a>

### isolated-vm

V8 isolate integration for Node.js applications. [Project source](https://github.com/laverdet/isolated-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-monty"></a>

### Monty

Python interpreter for a restricted subset of the language. [Project source](https://github.com/pydantic/monty)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-node-permission-model"></a>

### Node permission model

Node.js runtime permissions for restricting selected capabilities. [Project source](https://github.com/nodejs/node)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-pyodide"></a>

### Pyodide

Python compiled to WebAssembly for browser and embedded execution. [Project source](https://github.com/pyodide/pyodide)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-pysandbox-pypy-sandbox"></a>

### PySandbox/PyPy sandbox

PyPy interpreter sandboxing variants. [Project source](https://github.com/pypy/pypy)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-quickjs"></a>

### QuickJS

Embeddable JavaScript interpreter with host-defined capabilities. [Project source](https://github.com/bellard/quickjs)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-vm2"></a>

### vm2

JavaScript sandbox built around Node.js contexts. [Project source](https://github.com/patriksimek/vm2)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-wasmedge"></a>

### WasmEdge

WebAssembly runtime supporting WASI workloads. [Project source](https://github.com/WasmEdge/WasmEdge)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-wasmer"></a>

### Wasmer

WebAssembly runtime supporting WASI and WASIX. [Project source](https://github.com/wasmerio/wasmer)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 8 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-wasmtime"></a>

### Wasmtime

WebAssembly runtime with WASI capability-based access. [Project source](https://github.com/bytecodealliance/wasmtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.


## Linux isolation primitives

14 entries. Kernel mechanisms and interfaces for Linux isolation.

<a name="resource-bubblewrap"></a>

### Bubblewrap

Linux process sandbox using user, mount, PID and network namespaces. [Project source](https://github.com/containers/bubblewrap)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-firejail"></a>

### Firejail

Namespaces/seccomp/capabilities. shared kernel. [Project source](https://github.com/netblue30/firejail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-island"></a>

### island

Landlock. [Project source](https://github.com/landlock-lsm/island)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-isolate"></a>

### Isolate

Linux namespaces/chroot/cgroups. [Project source](https://github.com/ioi/isolate)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-lxc"></a>

### LXC

Linux namespaces/cgroups. [Project source](https://github.com/lxc/lxc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-minijail"></a>

### Minijail

Namespaces/seccomp/privilege separation. [Project source](https://github.com/google/minijail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-nsjail"></a>

### nsjail

Linux process isolation using namespaces, seccomp and cgroups. [Project source](https://github.com/google/nsjail)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-proot"></a>

### PRoot

Ptrace path virtualization. [Project source](https://github.com/proot-me/PRoot)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-runbox"></a>

### runbox

Runs processes with separate user, process, and mount namespaces. [Project source](https://github.com/sahilb315/runbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-sacre-bleu"></a>

### sacre bleu

Seccomp/Landlock. [Project source](https://github.com/hsaliak/sacre_bleu)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-sandbox2"></a>

### Sandbox2

Seccomp namespaces broker. [Project source](https://github.com/google/sandboxed-api)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-syd"></a>

### Syd

Seccomp user-notify and Landlock. [Project source](https://git.sr.ht/~alip/syd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-systemd-run-nspawn"></a>

### systemd-run/nspawn

Systemd namespaces/seccomp/cgroups/container. [Project source](https://github.com/systemd/systemd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.


## macOS and desktop environments

10 entries. Desktop and macOS execution environments.

<a name="resource-apple-container"></a>

### Apple Container

Apple VZ Linux VM per container. [Project source](https://github.com/apple/container)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-banksean-sand"></a>

### banksean sand

Apple Containerization. [Project source](https://github.com/banksean/sand)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-coder"></a>

### Coder

Template-selected Docker/Kubernetes/VM. [Project source](https://github.com/coder/coder)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-devpod"></a>

### DevPod

Provider Docker/SSH/Kubernetes. [Project source](https://github.com/loft-sh/devpod)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-onorbumbum-sand"></a>

### onorbumbum sand

Apple VZ/Tart Linux or macOS VM. [Project source](https://github.com/onorbumbum/sand)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-sbox"></a>

### sbox

MacOS Seatbelt. [Project source](https://github.com/qweeze/sbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-shuru"></a>

### Shuru

Apple VZ. experimental Linux ARM64 KVM. [Project source](https://github.com/superhq-ai/shuru)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-tart"></a>

### Tart

Apple VZ macOS/Linux VM. [Project source](https://github.com/openai/tart)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-tupper"></a>

### Tupper

Apple Containers. experimental Firecracker. [Project source](https://github.com/lightbearco/tupper)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-utm"></a>

### UTM

QEMU or Apple VZ. [Project source](https://github.com/utmapp/UTM)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.


## Managed execution services

14 entries. Hosted services that provide execution environments.

<a name="resource-aws-agentcore-code-interpreter"></a>

### AWS AgentCore Code Interpreter

AWS managed session sandbox. [Project source](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-blaxel"></a>

### Blaxel

Managed sandbox. [Project source](https://docs.blaxel.ai/Sandboxes/Overview)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-cloudflare-sandbox-sdk"></a>

### Cloudflare Sandbox SDK

Cloudflare Containers. local Docker development. [Project source](https://github.com/cloudflare/sandbox-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-codesandbox-sdk"></a>

### CodeSandbox SDK

Managed VM environment. [Project source](https://github.com/codesandbox/codesandbox-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-deno-sandbox"></a>

### Deno Sandbox

Managed microVM. [Project source](https://docs.deno.com/sandbox/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-docker-model-runner-offload"></a>

### Docker Model Runner/Offload

Managed remote engine. [Project source](https://docs.docker.com/offload/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-fly-sprites"></a>

### Fly Sprites

Managed Firecracker service. [Project source](https://docs.sprites.dev/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-hopx"></a>

### Hopx

Managed sandbox. [Project source](https://hopx.ai/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-koyeb-sandboxes"></a>

### Koyeb Sandboxes

Managed sandbox. [Project source](https://www.koyeb.com/docs/sandboxes)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-modal"></a>

### Modal

Managed sandbox isolation. [Project source](https://modal.com/docs/guide/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-northflank"></a>

### Northflank

Managed/BYOC sandbox platform. [Project source](https://northflank.com/product/sandboxes)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-runloop"></a>

### Runloop

Managed devboxes. [Project source](https://www.runloop.ai/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-sandy"></a>

### Sandy

Firecracker/KVM. [Project source](https://github.com/Weftsh/sandy)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-vercel-sandbox"></a>

### Vercel Sandbox

Managed Firecracker. [Project source](https://vercel.com/docs/vercel-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.


## MicroVM tools

28 entries. Tools for creating or operating small virtual machines.

<a name="resource-aegisvm"></a>

### AegisVM

Cloud Hypervisor Linux. libkrun macOS. [Project source](https://github.com/xfeldman/aegisvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 2 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-agent-vm-karuboniru"></a>

### agent-vm karuboniru

Rootless libkrun KVM plus VMM confinement. [Project source](https://github.com/karuboniru/agent-vm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-agentenv"></a>

### AgentENV

Firecracker/KVM. [Project source](https://github.com/kvcache-ai/AgentENV)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 8 passing, 2 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-agentsafe"></a>

### agentsafe

Provides microVMs for agent workloads with per-request isolation and capability policies. [Project source](https://github.com/sarthak30/agentsafe)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.
- Selection metadata and official setup: Unknown.

<a name="resource-arrakis"></a>

### Arrakis

Cloud Hypervisor/KVM. [Project source](https://github.com/abshkbh/arrakis)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-avkcode-firecracker-sandbox"></a>

### avkcode firecracker-sandbox

Firecracker listed in the research sources. Source availability could not be confirmed on November 30, 2026. [Project source](https://github.com/avkcode/firecracker-sandbox)

- Source availability: Availability unverified.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-ayush-sandbox"></a>

### ayush sandbox

Firecracker/KVM. [Project source](https://github.com/ayush6624/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-boxlite"></a>

### BoxLite

KVM microVM. [Project source](https://github.com/boxlite-ai/boxlite)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 7 passing, 1 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-bunkervm"></a>

### bunkervm

Provides virtual-machine checkpoints for debugging and restoring agent workloads. [Project source](https://github.com/ashishgituser/bunkervm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-celestoai-smolvm"></a>

### CelestoAI SmolVM

Firecracker/QEMU/libkrun listed in the research sources. [Project source](https://github.com/CelestoAI/celesto)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-cleanroom-sporevm"></a>

### Cleanroom SporeVM

SporeVM KVM. [Project source](https://github.com/buildkite/cleanroom)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Setup failed.
- Selection metadata and official setup: Unknown.

<a name="resource-cocoon-sandbox"></a>

### Cocoon sandbox

Cloud Hypervisor/KVM. [Project source](https://github.com/cocoonstack/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-crucible"></a>

### Crucible

Firecracker/KVM. [Project source](https://github.com/gnana997/crucible)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-cubesandbox"></a>

### CubeSandbox

RustVMM/KVM guest kernel. [Project source](https://github.com/TencentCloud/CubeSandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-flintlock"></a>

### flintlock

Firecracker/KVM lifecycle. [Project source](https://github.com/liquidmetal-dev/flintlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-forkd"></a>

### forkd

Firecracker/KVM. [Project source](https://github.com/deeplethe/forkd)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-gondolin"></a>

### Gondolin

QEMU microVM. [Project source](https://github.com/earendil-works/gondolin)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-hhtpcd-firecracker-sandbox"></a>

### hhtpcd firecracker-sandbox

Firecracker listed in the research sources. [Project source](https://github.com/hhtpcd/firecracker-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-k7"></a>

### K7

Virtual machine project whose backend needs further validation. [Project source](https://github.com/katakate/k7)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.
- Selection metadata and official setup: Unknown.

<a name="resource-krunvm"></a>

### krunvm

Libkrun/KVM or HVF. [Project source](https://github.com/libkrun/krunvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-matchlock"></a>

### Matchlock

Firecracker Linux. Apple VZ macOS. [Project source](https://github.com/jingkaihe/matchlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-microsandbox"></a>

### microsandbox

Libkrun KVM. [Project source](https://github.com/superradcompany/microsandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-nervos"></a>

### nervos

Firecracker listed in the research sources. [Project source](https://github.com/ashishgituser/nervos)

- Source availability: HTTP 404 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-pandastack"></a>

### PandaStack

Provides a self-hosted control plane for disposable Firecracker microVM sandboxes and managed PostgreSQL instances. [Project source](https://github.com/pandastack-io/pandastack-ai)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-slok-sbx"></a>

### slok sbx

Firecracker/KVM. [Project source](https://github.com/slok/sbx)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.

<a name="resource-smolvm-smol-machines"></a>

### smolvm smol-machines

Libkrun KVM. [Project source](https://github.com/smol-machines/smolvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-torkbot-sandbox"></a>

### torkbot sandbox

Libkrun/KVM or HVF. [Project source](https://github.com/torkbot/sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-workdir"></a>

### Workdir

Firecracker execution with a jailer and a separate mock mode. [Project source](https://github.com/mv37-org/workdir)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Execution not attempted.
- Selection metadata and official setup: Unknown.


## Process sandbox tools

20 entries. Tools that constrain individual processes or commands.

<a name="resource-amazing-sandbox"></a>

### Amazing Sandbox

Docker/bwrap/Seatbelt. [Project source](https://github.com/ashishb/amazing-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-anthropic-sandbox-runtime"></a>

### Anthropic sandbox-runtime

Bubblewrap Linux. Seatbelt macOS. [Project source](https://github.com/anthropics/sandbox-runtime)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-boxed"></a>

### boxed

Docker/Firecracker/WASM listed in the research sources. [Project source](https://github.com/akshayaggarwal99/boxed)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-coderunner"></a>

### coderunner

Runs agent code in a local sandbox with configurable host mounts and network access. [Project source](https://github.com/instavm/coderunner)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-srt-codex-helper"></a>

### Codex sandbox helper

Bubblewrap/seccomp Linux. Windows token/AppContainer variants. [Project source](https://github.com/openai/codex)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-dify-sandbox"></a>

### Dify sandbox

Linux seccomp/process sandbox. [Project source](https://github.com/langgenius/dify-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 5 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-fence"></a>

### Fence

Wraps commands with configurable filesystem rules and blocks network access by default. [Project source](https://github.com/use-tusk/fence)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-go-judge"></a>

### go-judge

Linux namespaces/cgroups/seccomp. [Project source](https://github.com/criyle/go-judge)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-greywall"></a>

### Greywall

Wraps coding-agent processes on Linux and macOS with configurable filesystem, network, and system-call restrictions. [Project source](https://github.com/greyhavenhq/greywall)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 2 failing records.
- Atlas outcome: Scoped runtime test failed.
- Selection metadata and official setup: Unknown.

<a name="resource-heimdall-sandbox"></a>

### Heimdall sandbox

Bubblewrap plus Landlock Linux. Seatbelt macOS. [Project source](https://github.com/casualjim/heimdall-sandbox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-isobox"></a>

### isobox

gVisor Linux. AppContainer Windows. Seatbelt macOS. [Project source](https://github.com/can1357/isobox)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-judge0-ce"></a>

### Judge0 CE

Code execution service using Isolate inside Docker. [Project source](https://github.com/judge0/judge0)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-minimal"></a>

### Minimal

Linux namespaces. macOS libkrun. [Project source](https://github.com/gominimal/minimal)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-nono"></a>

### nono

Applies filesystem access rules to local commands using operating-system sandbox features. [Project source](https://github.com/nolabs-ai/nono)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-piston"></a>

### Piston

Code execution service using Isolate inside Docker. [Project source](https://github.com/engineer-man/piston)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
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
- Selection metadata and official setup: Unknown.

<a name="resource-sandlock-multikernel"></a>

### Sandlock multikernel

Landlock/seccomp/user notification shared kernel. [Project source](https://github.com/multikernel/sandlock)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-swe-rex"></a>

### SWE-ReX

Local/Docker/remote deployment. [Project source](https://github.com/SWE-agent/SWE-ReX)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.


## Unikernels and confidential computing

5 entries. Specialized guest systems and protected computation.

<a name="resource-gramine"></a>

### Gramine

SGX library OS or direct mode. [Project source](https://github.com/gramineproject/gramine)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-inclavare-containers"></a>

### Inclavare Containers

SGX/enclave OCI runtime rune. [Project source](https://github.com/inclavare-containers/inclavare-containers)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-occlum"></a>

### Occlum

Intel SGX library OS. [Project source](https://github.com/occlum/occlum)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Source review only.
- Selection metadata and official setup: Unknown.

<a name="resource-unikraft-kraftkit"></a>

### Unikraft KraftKit

QEMU/Firecracker unikernel. [Project source](https://github.com/unikraft/kraftkit)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 6 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-urunc"></a>

### urunc

OCI-to-unikernel VMM backends. [Project source](https://github.com/urunc-dev/urunc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 4 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.


## Virtualization libraries and building blocks

11 entries. Components for embedding or assembling virtualization.

<a name="resource-agentfs"></a>

### AgentFS

Filesystem layer for agent workloads. [Project source](https://github.com/tursodatabase/agentfs)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-apple-containerization"></a>

### Apple Containerization

Swift VZ library. [Project source](https://github.com/apple/containerization)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-cloud-hypervisor"></a>

### Cloud Hypervisor

KVM guest kernel. seccomp/Landlock VMM confinement. [Project source](https://github.com/cloud-hypervisor/cloud-hypervisor)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 1 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-crosvm"></a>

### crosvm

KVM. per-device sandboxing. [Project source](https://github.com/google/crosvm)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-go-sdk"></a>

### firecracker Go SDK

Firecracker client library. [Project source](https://github.com/firecracker-microvm/firecracker-go-sdk)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-firecracker-raw"></a>

### Firecracker raw

KVM virtual machine monitor for running microVM workloads. [Project source](https://github.com/firecracker-microvm/firecracker)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 1 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-hyperlight"></a>

### Hyperlight

KVM/MSHV/WHP microVM library. [Project source](https://github.com/hyperlight-dev/hyperlight)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.
- Selection metadata and official setup: Unknown.

<a name="resource-libkrun"></a>

### libkrun

Library for embedding KVM and Hypervisor.framework virtual machines. [Project source](https://github.com/libkrun/libkrun)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-libkrunfw"></a>

### libkrunfw

Guest kernel and firmware companion to libkrun. Source availability could not be confirmed on November 30, 2026. [Project source](https://github.com/libkrun/libkrunfw)

- Source availability: Availability unverified.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Component only.
- Selection metadata and official setup: Unknown.

<a name="resource-lima"></a>

### Lima

QEMU/VZ Linux VM. [Project source](https://github.com/lima-vm/lima)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 2 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-qemu"></a>

### QEMU

KVM or TCG full system guest. [Project source](https://github.com/qemu/qemu)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.


## Windows isolation

6 entries. Windows execution and isolation mechanisms.

<a name="resource-appcontainer-lpac"></a>

### AppContainer/LPAC

Windows token SID ACL capability boundary. [Project source](https://learn.microsoft.com/windows/win32/secauthz/appcontainer-isolation)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-hcs-runhcs"></a>

### HCS/runhcs

Windows process containers or Hyper-V utility VM. [Project source](https://github.com/microsoft/hcsshim)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-hyper-v"></a>

### Hyper-V

Hardware VM. [Project source](https://learn.microsoft.com/windows-server/virtualization/hyper-v/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-microsoft-mxc"></a>

### Microsoft MXC

Windows AppContainer/process containers. Linux bubblewrap backend. [Project source](https://github.com/microsoft/mxc)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 3 passing, 0 failing records.
- Atlas outcome: Scoped runtime test passed.
- Selection metadata and official setup: Unknown.

<a name="resource-sandboxie-plus"></a>

### Sandboxie Plus

Windows kernel-driver interception and token restrictions. [Project source](https://github.com/sandboxie-plus/Sandboxie)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

<a name="resource-windows-sandbox"></a>

### Windows Sandbox

Hyper-V disposable Windows VM. [Project source](https://learn.microsoft.com/windows/security/application-security/application-isolation/windows-sandbox/)

- Source availability: HTTP 200 on 2026-11-30.
- Archived coverage: 0 passing, 0 failing records.
- Atlas outcome: Blocked by host capabilities.
- Selection metadata and official setup: Unknown.

## Source availability

Recorded response totals: 179 × 200, 4 × 404, 2 × unverified.

[Measurement notes](METHODOLOGY.md) · [License](LICENSE.md)
