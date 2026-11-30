# Sandbox resource directory

185 resources. [Start here](README.md) · [Choose a profile](docs/choosing.md) · [Edit the CSV](data/resources.csv) · [Contribute](CONTRIBUTING.md)

Descriptions record the research sources and execution profiles reviewed in October–November 2026. Runtime record counts apply to the workloads in that snapshot. Zero counts mean no records in this export; they do not establish that a candidate was never run. The separate startup table has 50 gVisor trials despite its zero inventory counters. That mismatch is unresolved. See the [evidence register](EVIDENCE.md).

## Contents

- [Agent development tools](#agent-development-tools)
- [Container runtimes](#container-runtimes)
- [Execution services and orchestration](#execution-services-and-orchestration)
- [Historical projects](#historical-projects)
- [Language runtimes and WebAssembly](#language-runtimes-and-webassembly)
- [Linux isolation primitives](#linux-isolation-primitives)
- [macOS and desktop environments](#macos-and-desktop-environments)
- [Managed execution services](#managed-execution-services)
- [MicroVM tools](#microvm-tools)
- [Process sandbox tools](#process-sandbox-tools)
- [Unikernels and confidential computing](#unikernels-and-confidential-computing)
- [Virtualization libraries and building blocks](#virtualization-libraries-and-building-blocks)
- [Windows isolation](#windows-isolation)

## Agent development tools

- [agent-sandbox nix](https://github.com/archie-judd/agent-sandbox.nix) — Nix local sandbox backend. implementation details need review.
- [bbag](https://github.com/Bulkin/bbag) — Bubblewrap namespaces.
- [cage](https://github.com/pacificsky/cage) — Docker.
- [cco](https://github.com/nikvdp/cco) — Chosen local backend.
- [Code on Incus](https://github.com/mensfeld/code-on-incus) — Incus containers/VM settings. implementation details need review.
- [Container Use](https://github.com/dagger/container-use) — Dagger container backend.
- [DeepSeek local sandbox](https://github.com/deepseek-ai/deepseek-harness) — Bubblewrap/Landlock/Windows restricted child.
- [eordano sandboxed agents](https://github.com/eordano/sandboxed-agents) — gVisor/bwrap/microvm.nix/Seatbelt.
- [eveland bwrap](https://github.com/evelandhq/sandbox-bwrap) — Bubblewrap namespaces.
- [faern agent-sandbox](https://github.com/faern/agent-sandbox) — Rootless Podman keep-id.
- [gbrindisi agentbox](https://github.com/gbrindisi/agentbox) — Container privilege dropping.
- [mattolson agent-sandbox](https://github.com/mattolson/agent-sandbox) — Docker plus proxy sidecar.
- [Netclode](https://github.com/angristan/netclode) — Kata Cloud Hypervisor via k3s.
- [nixcage](https://github.com/hamidr/nixcage) — Bubblewrap Linux. Seatbelt macOS.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) — Code execution through a backend selected by the CLI or host application.
- [OpenHands](https://github.com/OpenHands/OpenHands) — Docker/remote runtime sandbox.
- [packnplay](https://github.com/obra/packnplay) — Docker devcontainer.
- [python-firecracker](https://github.com/okeso/python-firecracker) — HTTP service for running Python in a virtual machine.
- [QwenPaw sandbox](https://github.com/agentscope-ai/QwenPaw) — Bwrap/Landlock/AppContainer/restricted tokens.
- [rankgnar agent-sandbox](https://github.com/rankgnar/agent-sandbox) — Bubblewrap namespaces. Source returned HTTP 404 on November 30, 2026.
- [Sculptor](https://github.com/imbue-ai/sculptor) — Containers.
- [shai](https://github.com/colony-2/shai) — Sandbox shell backend. implementation details need review.
- [strangeClaw](https://github.com/itsthestranger/strangeClaw) — Agent execution with a Firecracker mode.
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — Docker via environment harness.
- [thomaspeklak agent-sandbox](https://github.com/thomaspeklak/agent-sandbox) — Rootless Podman.
- [yolobox](https://github.com/finbarr/yolobox) — Docker container.

## Container runtimes

- [crun](https://github.com/containers/crun) — Linux namespaces/seccomp/cgroups.
- [crun-vm](https://github.com/containers/crun-vm) — QEMU/KVM OCI VM.
- [Firecracker containerd](https://github.com/firecracker-microvm/firecracker-containerd) — Firecracker/KVM via containerd.
- [gVisor](https://github.com/google/gvisor) — Userspace kernel for isolating container workloads.
- [Kata Containers](https://github.com/kata-containers/kata-containers) — Container runtime using virtual machines, with QEMU measured in this study.
- [krun](https://github.com/containers/crun/blob/main/krun.1.md) — OCI runtime integration built on libkrun.
- [Podman](https://github.com/containers/podman) — Container engine with rootless execution and virtual machines on desktop hosts.
- [runc](https://github.com/opencontainers/runc) — OCI runtime built on Linux namespaces and resource controls.
- [Sysbox](https://github.com/nestybox/sysbox) — Runc-derived user namespace system containers.
- [youki](https://github.com/youki-dev/youki) — Linux namespaces/seccomp/cgroups.

## Execution services and orchestration

- [AerolVM](https://github.com/aerol-ai/microvm) — Containerd/gVisor/Firecracker/WASM/V8 listed in the research sources.
- [Agent Substrate](https://github.com/agent-substrate/substrate) — Execution platform with a recorded gVisor backend.
- [Agent-Sandbox platform](https://github.com/agent-sandbox/agent-sandbox) — Kubernetes sandbox platform with a configurable RuntimeClass.
- [AgentScope Runtime](https://github.com/agentscope-ai/agentscope-runtime) — Docker/Kubernetes/provider backends.
- [AIO Sandbox](https://github.com/agent-infra/sandbox) — Docker container image. runtime supplied externally.
- [Beam Beta9](https://github.com/beam-cloud/beta9) — gVisor or runc container runtime. Source returned HTTP 404 on November 30, 2026.
- [Daytona public core](https://github.com/daytonaio/daytona) — Container execution in the historical public core reviewed for this study.
- [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) — Docker-managed microVM backend version-dependent.
- [Dormice](https://github.com/BitMiracle-AI/Dormice) — Docker plus gVisor.
- [E2B Embed](https://github.com/e2b-dev/runtime) — Firecracker KVM.
- [Hullwork sandbox](https://github.com/hullwork/sandbox) — gVisor Kubernetes Pod.
- [Incus](https://github.com/lxc/incus) — LXC shared kernel or QEMU VM.
- [IronClaw](https://github.com/IronSecCo/ironclaw) — One-shot MCP execution with a gVisor profile in the research.
- [Kilntainers](https://github.com/Kiln-AI/Kilntainers) — Docker/Podman/VM/WASM backend claims. implementation details need review.
- [Mitos](https://github.com/mitos-run/mitos) — Firecracker-based runtime studied through a local Go module profile. Source returned HTTP 404 on November 30, 2026.
- [NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) — Policy supervisor and sandbox orchestration for Docker and Kubernetes.
- [OpenKruise Agents](https://github.com/openkruise/agents) — Kubernetes RuntimeClass-dependent.
- [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) — Sandbox execution service with a Docker profile in the research.
- [Sandbox0](https://github.com/sandbox0-ai/sandbox0) — Sandbox orchestration with a recorded Nomad and gVisor architecture.
- [SIG agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) — Kubernetes sandbox resources with runc and gVisor profiles in the research.
- [vibebin](https://github.com/jgbrwn/vibebin) — Incus/LXC.

## Historical projects

- [Clear Containers](https://github.com/clearcontainers/runtime) — Historical hypervisor OCI runtime.
- [ignite](https://github.com/weaveworks/ignite) — Firecracker/KVM via OCI.
- [Nabla Containers](https://github.com/nabla-containers/runnc) — Unikernel OCI runtime.
- [runV](https://github.com/hyperhq/runv) — Historical hypervisor OCI runtime.

## Language runtimes and WebAssembly

- [bVisor](https://github.com/butter-dot-dev/bvisor) — Embedded Bash implementation for agent command execution.
- [conch](https://github.com/sd2k/conch) — WASM/shell implementation. implementation details need review.
- [Deno](https://github.com/denoland/deno) — JS permission model, subprocess if explicitly granted.
- [Extism](https://github.com/extism/extism) — WebAssembly plugin runtime for embedding extensions.
- [Hyperlight sandbox](https://github.com/hyperlight-dev/hyperlight-sandbox) — Hardware microVM embedding WASM/Python/JS.
- [isolated-vm](https://github.com/laverdet/isolated-vm) — V8 isolate integration for Node.js applications.
- [Monty](https://github.com/pydantic/monty) — Python interpreter for a restricted subset of the language.
- [Node permission model](https://github.com/nodejs/node) — Node.js runtime permissions for restricting selected capabilities.
- [Pyodide](https://github.com/pyodide/pyodide) — Python compiled to WebAssembly for browser and embedded execution.
- [PySandbox/PyPy sandbox](https://github.com/pypy/pypy) — PyPy interpreter sandboxing variants.
- [QuickJS](https://github.com/bellard/quickjs) — Embeddable JavaScript interpreter with host-defined capabilities.
- [vm2](https://github.com/patriksimek/vm2) — JavaScript sandbox built around Node.js contexts.
- [WasmEdge](https://github.com/WasmEdge/WasmEdge) — WebAssembly runtime supporting WASI workloads.
- [Wasmer](https://github.com/wasmerio/wasmer) — WebAssembly runtime supporting WASI and WASIX.
- [Wasmtime](https://github.com/bytecodealliance/wasmtime) — WebAssembly runtime with WASI capability-based access.
- [workerd](https://github.com/cloudflare/workerd) — Cloudflare Workers runtime built around V8 isolates.

## Linux isolation primitives

- [Bubblewrap](https://github.com/containers/bubblewrap) — Linux process sandbox using user, mount, PID and network namespaces.
- [cvpaul sbox](https://github.com/cvpaul/sbox) — Linux sandbox. implementation details need review.
- [Firejail](https://github.com/netblue30/firejail) — Namespaces/seccomp/capabilities. shared kernel.
- [island](https://github.com/landlock-lsm/island) — Landlock.
- [Isolate](https://github.com/ioi/isolate) — Linux namespaces/chroot/cgroups.
- [LXC](https://github.com/lxc/lxc) — Linux namespaces/cgroups.
- [Minijail](https://github.com/google/minijail) — Namespaces/seccomp/privilege separation.
- [nsjail](https://github.com/google/nsjail) — Linux process isolation using namespaces, seccomp and cgroups.
- [PRoot](https://github.com/proot-me/PRoot) — Ptrace path virtualization.
- [runbox](https://github.com/sahilb315/runbox) — Linux namespace/container-like runner. implementation details need review.
- [sacre bleu](https://github.com/hsaliak/sacre_bleu) — Seccomp/Landlock.
- [Sandbox2](https://github.com/google/sandboxed-api) — Seccomp namespaces broker.
- [Syd](https://git.sr.ht/~alip/syd) — Seccomp user-notify and Landlock.
- [systemd-run/nspawn](https://github.com/systemd/systemd) — Systemd namespaces/seccomp/cgroups/container.

## macOS and desktop environments

- [Apple Container](https://github.com/apple/container) — Apple VZ Linux VM per container.
- [banksean sand](https://github.com/banksean/sand) — Apple Containerization.
- [Coder](https://github.com/coder/coder) — Template-selected Docker/Kubernetes/VM.
- [DevPod](https://github.com/loft-sh/devpod) — Provider Docker/SSH/Kubernetes.
- [onorbumbum sand](https://github.com/onorbumbum/sand) — Apple VZ/Tart Linux or macOS VM.
- [sbox](https://github.com/qweeze/sbox) — MacOS Seatbelt.
- [Shuru](https://github.com/superhq-ai/shuru) — Apple VZ. experimental Linux ARM64 KVM.
- [Tart](https://github.com/openai/tart) — Apple VZ macOS/Linux VM.
- [Tupper](https://github.com/lightbearco/tupper) — Apple Containers. experimental Firecracker.
- [UTM](https://github.com/utmapp/UTM) — QEMU or Apple VZ.

## Managed execution services

- [AWS AgentCore Code Interpreter](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html) — AWS managed session sandbox.
- [Blaxel](https://docs.blaxel.ai/Sandboxes/Overview) — Managed sandbox.
- [Cloudflare Sandbox SDK](https://github.com/cloudflare/sandbox-sdk) — Cloudflare Containers. local Docker development.
- [CodeSandbox SDK](https://github.com/codesandbox/codesandbox-sdk) — Managed VM environment.
- [Deno Sandbox](https://docs.deno.com/sandbox/) — Managed microVM.
- [Docker Model Runner/Offload](https://docs.docker.com/offload/) — Managed remote engine.
- [Fly Sprites](https://docs.sprites.dev/) — Managed Firecracker service.
- [Hopx](https://hopx.ai/) — Managed sandbox.
- [Koyeb Sandboxes](https://www.koyeb.com/docs/sandboxes) — Managed sandbox.
- [Modal](https://modal.com/docs/guide/sandbox) — Managed sandbox isolation.
- [Northflank](https://northflank.com/product/sandboxes) — Managed/BYOC sandbox platform.
- [Runloop](https://www.runloop.ai/) — Managed devboxes.
- [Sandy](https://github.com/Weftsh/sandy) — Firecracker/KVM.
- [Vercel Sandbox](https://vercel.com/docs/vercel-sandbox) — Managed Firecracker.

## MicroVM tools

- [AegisVM](https://github.com/xfeldman/aegisvm) — Cloud Hypervisor Linux. libkrun macOS.
- [agent-vm karuboniru](https://github.com/karuboniru/agent-vm) — Rootless libkrun KVM plus VMM confinement.
- [AgentENV](https://github.com/kvcache-ai/AgentENV) — Firecracker/KVM.
- [agentsafe](https://github.com/sarthak30/agentsafe) — MicroVM backend. implementation details need review.
- [Arrakis](https://github.com/abshkbh/arrakis) — Cloud Hypervisor/KVM.
- [avkcode firecracker-sandbox](https://github.com/avkcode/firecracker-sandbox) — Firecracker listed in the research sources. Source availability could not be confirmed on November 30, 2026.
- [ayush sandbox](https://github.com/ayush6624/sandbox) — Firecracker/KVM.
- [BoxLite](https://github.com/boxlite-ai/boxlite) — KVM microVM.
- [bunkervm](https://github.com/ashishgituser/bunkervm) — Linux VM backend. implementation details need review.
- [CelestoAI SmolVM](https://github.com/CelestoAI/celesto) — Firecracker/QEMU/libkrun listed in the research sources.
- [Cleanroom SporeVM](https://github.com/buildkite/cleanroom) — SporeVM KVM.
- [Cocoon sandbox](https://github.com/cocoonstack/sandbox) — Cloud Hypervisor/KVM.
- [Crucible](https://github.com/gnana997/crucible) — Firecracker/KVM.
- [CubeSandbox](https://github.com/TencentCloud/CubeSandbox) — RustVMM/KVM guest kernel.
- [flintlock](https://github.com/liquidmetal-dev/flintlock) — Firecracker/KVM lifecycle.
- [forkd](https://github.com/deeplethe/forkd) — Firecracker/KVM.
- [Gondolin](https://github.com/earendil-works/gondolin) — QEMU microVM.
- [hhtpcd firecracker-sandbox](https://github.com/hhtpcd/firecracker-sandbox) — Firecracker listed in the research sources.
- [K7](https://github.com/katakate/k7) — Virtual machine project whose backend needs further validation.
- [krunvm](https://github.com/libkrun/krunvm) — Libkrun/KVM or HVF.
- [Matchlock](https://github.com/jingkaihe/matchlock) — Firecracker Linux. Apple VZ macOS.
- [microsandbox](https://github.com/superradcompany/microsandbox) — Libkrun KVM.
- [nervos](https://github.com/ashishgituser/nervos) — Firecracker listed in the research sources. Source returned HTTP 404 on November 30, 2026.
- [PandaStack](https://github.com/pandastack-io/pandastack-ai) — Firecracker. local demo mode must. implementation details need review.
- [slok sbx](https://github.com/slok/sbx) — Firecracker/KVM.
- [smolvm smol-machines](https://github.com/smol-machines/smolvm) — Libkrun KVM.
- [torkbot sandbox](https://github.com/torkbot/sandbox) — Libkrun/KVM or HVF.
- [Workdir](https://github.com/mv37-org/workdir) — Firecracker execution with a jailer and a separate mock mode.

## Process sandbox tools

- [Amazing Sandbox](https://github.com/ashishb/amazing-sandbox) — Docker/bwrap/Seatbelt.
- [Anthropic sandbox-runtime](https://github.com/anthropics/sandbox-runtime) — Bubblewrap Linux. Seatbelt macOS.
- [boxed](https://github.com/akshayaggarwal99/boxed) — Docker/Firecracker/WASM listed in the research sources.
- [coderunner](https://github.com/instavm/coderunner) — Runtime. implementation details need review.
- [Codex sandbox helper](https://github.com/openai/codex) — Bubblewrap/seccomp Linux. Windows token/AppContainer variants.
- [Dify sandbox](https://github.com/langgenius/dify-sandbox) — Linux seccomp/process sandbox.
- [Fence](https://github.com/use-tusk/fence) — Native OS process sandbox. implementation details need review.
- [go-judge](https://github.com/criyle/go-judge) — Linux namespaces/cgroups/seccomp.
- [Greywall](https://github.com/greyhavenhq/greywall) — Local process sandbox. implementation details need review.
- [Heimdall sandbox](https://github.com/casualjim/heimdall-sandbox) — Bubblewrap plus Landlock Linux. Seatbelt macOS.
- [isobox](https://github.com/can1357/isobox) — gVisor Linux. AppContainer Windows. Seatbelt macOS.
- [Judge0 CE](https://github.com/judge0/judge0) — Code execution service using Isolate inside Docker.
- [Microbox](https://github.com/hqarroum/microbox) — Ephemeral Linux sandbox backend. implementation details need review.
- [Minimal](https://github.com/gominimal/minimal) — Linux namespaces. macOS libkrun.
- [nono](https://github.com/nolabs-ai/nono) — Landlock Linux. Seatbelt macOS.
- [Pent](https://github.com/valentinradu/pent) — Native OS process sandbox. implementation details need review.
- [Piston](https://github.com/engineer-man/piston) — Code execution service using Isolate inside Docker.
- [Sandlock bkmashiro](https://github.com/bkmashiro/Sandlock) — Landlock/seccomp/user notification shared kernel.
- [Sandlock multikernel](https://github.com/multikernel/sandlock) — Landlock/seccomp/user notification shared kernel.
- [SWE-ReX](https://github.com/SWE-agent/SWE-ReX) — Local/Docker/remote deployment.

## Unikernels and confidential computing

- [Gramine](https://github.com/gramineproject/gramine) — SGX library OS or direct mode.
- [Inclavare Containers](https://github.com/inclavare-containers/inclavare-containers) — SGX/enclave OCI runtime rune.
- [Occlum](https://github.com/occlum/occlum) — Intel SGX library OS.
- [Unikraft KraftKit](https://github.com/unikraft/kraftkit) — QEMU/Firecracker unikernel.
- [urunc](https://github.com/urunc-dev/urunc) — OCI-to-unikernel VMM backends.

## Virtualization libraries and building blocks

- [AgentFS](https://github.com/tursodatabase/agentfs) — Filesystem layer for agent workloads.
- [Apple Containerization](https://github.com/apple/containerization) — Swift VZ library.
- [Cloud Hypervisor](https://github.com/cloud-hypervisor/cloud-hypervisor) — KVM guest kernel. seccomp/Landlock VMM confinement.
- [crosvm](https://github.com/google/crosvm) — KVM. per-device sandboxing.
- [firecracker Go SDK](https://github.com/firecracker-microvm/firecracker-go-sdk) — Firecracker client library.
- [Firecracker raw](https://github.com/firecracker-microvm/firecracker) — KVM virtual machine monitor for running microVM workloads.
- [Hyperlight](https://github.com/hyperlight-dev/hyperlight) — KVM/MSHV/WHP microVM library.
- [libkrun](https://github.com/libkrun/libkrun) — Library for embedding KVM and Hypervisor.framework virtual machines.
- [libkrunfw](https://github.com/libkrun/libkrunfw) — Guest kernel and firmware companion to libkrun. Source availability could not be confirmed on November 30, 2026.
- [Lima](https://github.com/lima-vm/lima) — QEMU/VZ Linux VM.
- [QEMU](https://github.com/qemu/qemu) — KVM or TCG full system guest.

## Windows isolation

- [AppContainer/LPAC](https://learn.microsoft.com/windows/win32/secauthz/appcontainer-isolation) — Windows token SID ACL capability boundary.
- [HCS/runhcs](https://github.com/microsoft/hcsshim) — Windows process containers or Hyper-V utility VM.
- [Hyper-V](https://learn.microsoft.com/windows-server/virtualization/hyper-v/) — Hardware VM.
- [Microsoft MXC](https://github.com/microsoft/mxc) — Windows AppContainer/process containers. Linux bubblewrap backend.
- [Sandboxie Plus](https://github.com/sandboxie-plus/Sandboxie) — Windows kernel-driver interception and token restrictions.
- [Windows Sandbox](https://learn.microsoft.com/windows/security/application-security/application-isolation/windows-sandbox/) — Hyper-V disposable Windows VM.

## Source availability

The CSV includes each source check date. Recorded responses are 179 × 200, 4 × 404, 2 × unverified. HTTP status describes the source page's availability at the time of the check.

[Measurement notes](METHODOLOGY.md) · [License](LICENSE.md)
