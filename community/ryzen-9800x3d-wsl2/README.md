# Sandbox startup on a Ryzen 7 9800X3D under WSL2

On October 24, 2026, I measured how long an agent waited for its first command on my workstation. This release publishes the timings and recorded outcome of every trial in the first round's eleven fresh-instance series. Ten profiles expose three startup milestones. IronClaw exposes one end-to-end tool call.

[Download the 550 trial rows](trials.csv) · [Original file identifiers and SHA-256 digests](sources.json) · [Recount the tables](../../tools/recount_workstation.py)

## Time to first command

All times are cumulative milliseconds from immediately before creation. The create column ends when the adapter's create method returns. For the Kubernetes profiles this includes waiting for the Sandbox Ready condition. The echo column ends when the driver receives and verifies `ok`. The Python column ends when it receives and verifies `hello` from a subsequent Python process. Pick the column that matches the operation your agent waits for.

| Driver profile | Success / attempts | Create p95 (ms) | Echo p50 (ms) | Echo p95 (ms) | Python p95 (ms) |
|---|---:|---:|---:|---:|---:|
| `agent-sandbox` | 50/50 | 1,246.2 | 1,419.5 | 1,462.7 | 1,701.0 |
| `agent-sandbox-gvisor` | 50/50 | 1,251.7 | 1,379.4 | 1,447.4 | 1,724.3 |
| `boxlite` | 50/50 | 766.5 | 713.3 | 787.0 | 835.8 |
| `docker-local` | 50/50 | 203.0 | 241.0 | 276.6 | 353.8 |
| `gvisor` | 50/50 | 248.3 | 208.3 | 276.0 | 387.5 |
| `kata` | 50/50 | 6,935.8 | 6,949.6 | 6,983.9 | 7,159.2 |
| `microsandbox-cli` | 50/50 | 716.1 | 756.6 | 810.6 | 941.2 |
| `microsandbox` | 50/50 | 670.3 | 611.2 | 685.0 | 728.2 |
| `opensandbox` | 50/50 | 786.7 | 1,517.7 | 1,805.6 | 2,821.6 |
| `smolvm` | 50/50 | 470.9 | 495.5 | 554.6 | 600.4 |

The local Docker baseline and Docker with gVisor reached echo at almost the same p95, 276.6 and 276.0 ms. Their Python p95s were 353.8 and 387.5 ms. Kata spent most of its startup time inside the create call, with a create p95 of 6,935.8 ms. For OpenSandbox the endpoint matters particularly for a latency budget. Its create p95 was 786.7 ms and its first Python result arrived at 2,821.6 ms at p95. Each percentile is computed independently across trials.

The Docker profiles use the CLI. The two `agent-sandbox` profiles use kubectl and exercise the default and gVisor Kubernetes configurations respectively. The microsandbox SDK and CLI have separate rows. BoxLite and OpenSandbox use SDKs, and smolvm uses its CLI. These differences in the path an agent calls are part of the measured latency.

## IronClaw one-shot tool call

The clock starts at the MCP tool call and ends with the tool response. Container creation, Python execution, a file check and container removal all happen inside that interval. MCP initialization precedes it.

| Driver profile | Success / attempts | Tool response p50 (ms) | Tool response p95 (ms) |
|---|---:|---:|---:|
| `ironclaw` | 50/50 | 430.0 | 523.6 |

## Workstation and workload

| Setting | Recorded configuration |
|---|---|
| CPU and memory | AMD Ryzen 7 9800X3D, 8 cores / 16 threads. About 126 GiB visible to Windows and 78 GiB to WSL. |
| Host and guest | Windows 11 Pro build 10.0.26300.9711, WSL 2.6.3.0, Ubuntu 24.04.4, Linux 6.6.87.2-microsoft-standard-WSL2 |
| Storage | NVMe host storage, WSL ext4 VHDX for runtime state |
| Runtime stack | Docker Desktop 4.76.0 and Docker Engine 29.5.2. The Ubuntu engine for gVisor and Kata was also 29.5.2. KIND 0.31.0, Kubernetes 1.35.1. |
| Workload | Fresh instances, prepared local image or root filesystem, sequential trials per profile. The main adapters requested 1 vCPU and 512 MiB. The workload image included Python 3.12.13. |
| Clock and cache | Monotonic driver clock. OS page cache retained. Image downloads, template builds and standing control-plane initialization were outside the timed interval. |

The workstation configuration comes from the contemporaneous lab report. The timing rows do not identify the exact image digest, gVisor build or Kata build. A single host and 50 trials per profile describe the observed distribution under these conditions. They do not establish production tail latency or isolation strength.

## How to verify

Run this from the repository root with Python 3.11 or later.

```sh
python tools/recount_workstation.py
```

The recount uses nearest rank. With 50 observations, p50 is the 25th ordered value and p95 is the 48th. It checks every printed table row and compares all three clock fields of the 100 previously published gVisor and Kata trials with this release. The other 450 rows extend that public dataset. Empty CSV fields indicate endpoints the driver did not record.

The publication check also compared every CSV row with its original JSONL record and verified the source file digests. The CSV retains the profile, original trial index, outcome and clock values. Diagnostic transcripts stay in the local archive. A holder of those files can repeat the comparison with `python tools/recount_workstation.py --originals DIRECTORY`. For a new measurement on another machine, use the [Docker startup protocol](../../benchmarks/startup/README.md).
