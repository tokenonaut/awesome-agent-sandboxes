"""Measure fresh Docker instances using a locally installed runtime and image."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import platform
import subprocess
import time
import uuid


def docker(*args, timeout=60):
    result = subprocess.run(
        ["docker", *args], capture_output=True, text=True, timeout=timeout, check=True
    )
    return result.stdout.strip()


def measure(runtime, image, timeout):
    name = "tokenonaut-startup-" + uuid.uuid4().hex
    record = {"container": name, "success": False, "cleanup_ok": False}
    phase = "create"
    started = time.perf_counter_ns()
    try:
        docker("run", "--pull=never", "--detach", "--name", name, "--runtime", runtime,
               "--network=none", "--cpus=1", "--memory=512m", "--memory-swap=512m",
               "--entrypoint=python3", image, "-c", "import time; time.sleep(3600)",
               timeout=timeout)
        record["create_ms"] = (time.perf_counter_ns() - started) / 1e6
        phase = "echo"
        if docker("exec", name, "/bin/echo", "ok", timeout=timeout) != "ok":
            raise ValueError("unexpected echo output")
        record["exec_ready_ms"] = (time.perf_counter_ns() - started) / 1e6
        phase = "python"
        if docker("exec", name, "python3", "-c", "print('hello')", timeout=timeout) != "hello":
            raise ValueError("unexpected Python output")
        record["first_code_run_ms"] = (time.perf_counter_ns() - started) / 1e6
        record["success"] = True
    except (subprocess.SubprocessError, OSError, ValueError) as error:
        record["failure_phase"] = phase
        record["error_type"] = type(error).__name__
    finally:
        try:
            docker("rm", "--force", name, timeout=timeout)
            record["cleanup_ok"] = True
        except (subprocess.SubprocessError, OSError) as error:
            record["cleanup_error"] = type(error).__name__
    return record


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("Use a positive integer.")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, help="Docker runtime name, such as runsc")
    parser.add_argument("--runtime-version", required=True, help="Installed runtime version")
    parser.add_argument("--image", required=True, help="Local Linux image with python3 and /bin/echo")
    parser.add_argument("--trials", type=positive_int, default=50)
    parser.add_argument("--timeout", type=positive_int, default=60, help="Timeout per Docker command")
    parser.add_argument("--output", type=Path, required=True, help="New JSONL file")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists. Choose a new file.")
    try:
        info = json.loads(docker("info", "--format", "{{json .}}", timeout=args.timeout))
        if args.runtime not in info.get("Runtimes", {}):
            parser.error("Runtime is absent from this Docker daemon.")
        image = docker("image", "inspect", args.image, "--format", "{{.Id}}", timeout=args.timeout)
    except (subprocess.SubprocessError, OSError, ValueError) as error:
        parser.error(f"Docker preflight failed: {type(error).__name__}")
    metadata = {
        "type": "environment", "protocol": "docker-cli-startup-v1",
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "client_os": platform.platform(), "runtime": args.runtime,
        "runtime_version_reported": args.runtime_version, "image_id": image,
        "daemon": {key: info.get(key) for key in
                   ("ServerVersion", "KernelVersion", "OperatingSystem", "Architecture", "NCPU", "MemTotal")},
        "trials_requested": args.trials, "timeout_seconds": args.timeout,
        "cpus": 1, "memory_mib": 512, "swap_mib": 0, "network": "none",
        "cache": "local image, OS cache retained", "warmup": "none excluded",
    }
    failed = False
    with args.output.open("x", encoding="utf-8") as output:
        output.write(json.dumps(metadata) + "\n")
        output.flush()
        for index in range(args.trials):
            row = measure(args.runtime, image, args.timeout)
            row.update(type="trial", index=index)
            output.write(json.dumps(row) + "\n")
            output.flush()
            print(f"Trial {index + 1}: success={row['success']}, cleanup={row['cleanup_ok']}")
            failed = failed or not row["success"]
            if not row["cleanup_ok"]:
                print(f"Cleanup needs inspection for {row['container']}. Stopping the series.")
                return 1
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
