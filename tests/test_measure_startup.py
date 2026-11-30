import importlib.util
from pathlib import Path
import subprocess
import json
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "measure_startup", Path(__file__).resolve().parents[1] / "tools/measure_startup.py"
)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class StartupProtocolTests(unittest.TestCase):
    def test_cli_writes_metadata_and_stops_after_failed_cleanup(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "run.jsonl"
            args = ["measure_startup.py", "--runtime", "runsc", "--runtime-version", "test",
                    "--image", "local:tag", "--trials", "3", "--output", str(output)]
            with patch("sys.argv", args), patch.object(runner, "docker", side_effect=[
                '{"Runtimes": {"runsc": {}}}', "sha256:pinned"
            ]), patch.object(runner, "measure", return_value={
                "success": True, "cleanup_ok": False, "container": "test-container"
            }) as measure:
                self.assertEqual(runner.main(), 1)
            lines = [json.loads(line) for line in output.read_text().splitlines()]
            self.assertEqual(len(lines), 2)
            self.assertEqual(lines[0]["image_id"], "sha256:pinned")
            self.assertEqual(lines[0]["trials_requested"], 3)
            measure.assert_called_once_with("runsc", "sha256:pinned", 60)
            with patch("sys.argv", args), patch.object(runner, "docker") as docker:
                with self.assertRaises(SystemExit):
                    runner.main()
                docker.assert_not_called()

    def test_success_uses_cumulative_clocks_and_cleans_its_container(self):
        with patch.object(runner, "docker", side_effect=["id", "ok", "hello", ""]) as docker:
            with patch.object(runner.time, "perf_counter_ns", side_effect=[0, 10_000_000, 20_000_000, 35_000_000]):
                row = runner.measure("runsc", "sha256:image", 12)
        self.assertEqual([row[key] for key in ("create_ms", "exec_ready_ms", "first_code_run_ms")],
                         [10, 20, 35])
        self.assertTrue(row["success"] and row["cleanup_ok"])
        self.assertIn("--pull=never", docker.call_args_list[0].args)
        self.assertIn("sha256:image", docker.call_args_list[0].args)
        self.assertEqual(docker.call_args.args, ("rm", "--force", row["container"]))

    def test_timeout_retains_partial_measurements_and_attempts_cleanup(self):
        with patch.object(runner, "docker", side_effect=[
            "id", subprocess.TimeoutExpired("docker", 12), ""
        ]) as docker:
            row = runner.measure("runsc", "image", 12)
        self.assertFalse(row["success"])
        self.assertEqual(row["failure_phase"], "echo")
        self.assertIn("create_ms", row)
        self.assertNotIn("exec_ready_ms", row)
        self.assertTrue(row["cleanup_ok"])
        self.assertEqual(docker.call_args.args[0], "rm")

    def test_cleanup_failure_is_visible_after_successful_payload(self):
        with patch.object(runner, "docker", side_effect=[
            "id", "ok", "hello", subprocess.CalledProcessError(1, "docker")
        ]):
            row = runner.measure("kata", "image", 12)
        self.assertTrue(row["success"])
        self.assertFalse(row["cleanup_ok"])

    def test_create_failure_still_attempts_removal(self):
        with patch.object(runner, "docker", side_effect=[
            subprocess.CalledProcessError(1, "docker"), ""
        ]) as docker:
            row = runner.measure("runsc", "image", 12)
        self.assertFalse(row["success"])
        self.assertEqual(row["failure_phase"], "create")
        self.assertNotIn("create_ms", row)
        self.assertEqual(docker.call_count, 2)


if __name__ == "__main__":
    unittest.main()
