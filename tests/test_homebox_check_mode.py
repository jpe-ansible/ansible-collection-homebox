"""Exercise the Homebox health task with a skipped service task."""

import os
import subprocess
import tempfile
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import yaml

TASKS = (
    Path(__file__).resolve().parents[1]
    / "roles"
    / "homebox"
    / "tasks"
    / "main.yml"
)


class HomeboxCheckMode(unittest.TestCase):
    def test_check_mode_skips_health_probe_when_service_task_is_skipped(self):
        task_list = yaml.safe_load(TASKS.read_text())
        health_task = next(
            task
            for task in task_list
            if "ansible.builtin.uri" in task and "until" in task
        )

        class Handler(BaseHTTPRequestHandler):
            requests = 0

            def do_GET(self):
                type(self).requests += 1
                self.send_response(200)
                self.end_headers()

            def log_message(self, format, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        server_thread = Thread(target=server.serve_forever, daemon=True)
        server_thread.start()
        playbook = [
            {
                "name": "Check mode health task",
                "hosts": "localhost",
                "gather_facts": False,
                "vars": {
                    "ansible_connection": "local",
                    "homebox_api_timeout": 1,
                    "homebox_port": server.server_port,
                },
                "tasks": [
                    {
                        "ansible.builtin.debug": {"msg": "service task skipped"},
                        "register": "homebox_service",
                        "when": False,
                    },
                    health_task,
                    {
                        "ansible.builtin.assert": {
                            "that": "homebox_health is skipped"
                        }
                    },
                ],
            }
        ]

        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                playbook_path = Path(temp_dir) / "check-mode.yml"
                ansible_tmp = Path(temp_dir) / "ansible-tmp"
                ansible_tmp.mkdir()
                playbook_path.write_text(yaml.safe_dump(playbook))
                result = subprocess.run(
                    [
                        "ansible-playbook",
                        "--check",
                        "--inventory",
                        "localhost,",
                        str(playbook_path),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                    timeout=60,
                    env={
                        "HOME": str(Path.home()),
                        "PATH": os.environ.get("PATH", ""),
                        "ANSIBLE_LOCAL_TEMP": str(ansible_tmp),
                    },
                )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(Handler.requests, 0)
        finally:
            server.shutdown()
            server.server_close()
            server_thread.join(timeout=5)


if __name__ == "__main__":
    unittest.main()
