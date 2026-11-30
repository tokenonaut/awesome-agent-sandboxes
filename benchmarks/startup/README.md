# Measure time to the first command

Run this protocol when you want to compare two installed Docker runtimes on the same Linux host. It creates a fresh container for each trial, completes an echo, then completes a Python hello. Each timestamp is cumulative from the start of the Docker run command.

## Prepare

Use Python 3.11 or later, the Docker CLI, and a daemon configured with the runtime you want to test. For the Kata KVM profile, the host needs working hardware virtualization. The daemon may be inside WSL2. Record where the daemon runs if the client connects remotely.

Choose an already-local Linux image containing `python3` and `/bin/echo`. Use the same image and daemon for both series. Check the runtime names and image ID.

```sh
docker info --format '{{json .Runtimes}}'
docker image inspect YOUR_LOCAL_IMAGE --format '{{.Id}}'
```

Obtain the runtime version from its installation, for example `runsc --version`, and enter it as `--runtime-version`. Replace the uppercase arguments below with your own values.

## Run

From the repository root, use a new output filename for each series.

```sh
python tools/measure_startup.py --runtime runsc --runtime-version YOUR_VERSION --image YOUR_LOCAL_IMAGE --trials 50 --output startup-runsc.jsonl
python tools/measure_startup.py --runtime YOUR_KATA_RUNTIME --runtime-version YOUR_VERSION --image YOUR_LOCAL_IMAGE --trials 50 --output startup-kata.jsonl
```

Each trial requests one CPU, 512 MiB of memory, zero swap and disabled networking. The runner pins the local image ID, retains the OS page cache, records every trial and removes its own container in a cleanup step. Keep competing builds and downloads out of the measurement window.

If a command fails, the row records the failed phase and any timestamps already observed. A failed cleanup stops the series and prints the exact generated container name for inspection. Existing output files are protected against overwriting.

## Read the output

The first JSON line records the environment and protocol. Trial rows contain `success`, `cleanup_ok` and, when reached, `create_ms`, `exec_ready_ms` and `first_code_run_ms`. For each metric, compute the nearest-rank p95 across successful trials and report the number of successful and failed trials alongside it. A partial timestamp from a failed trial belongs in the failure analysis.

The runner uses a Python sleep process to keep the container alive and explicitly disables swap. The October historical dataset used its original driver and configuration. Treat new runs as a separately identified series. This version has automated tests with a simulated Docker command interface. A fresh gVisor/Kata hardware comparison is still needed.

Report your environment, command and JSONL through the [Share an experiment](https://github.com/tokenonaut/awesome-agent-sandboxes/issues/new?template=experiment.md). See the [original article](../../articles/02-startup.md) for interpretation of the three clocks and the [Docker run reference](https://docs.docker.com/reference/cli/docker/container/run/) for runtime and resource options.
