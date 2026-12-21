import os
import subprocess
import sys
import unittest


class DemoTest(unittest.TestCase):
    def test_demo_does_not_log_credentials(self):
        marker = "demo-pass-canary"
        result = subprocess.run(
            [sys.executable, "src/main.py"], capture_output=True, check=True,
            env={**os.environ, "DB_PASS": marker, "PYTHONUTF8": "1"}, encoding="utf-8",
        )
        self.assertNotIn(marker, result.stdout + result.stderr)
        self.assertIn("updated_title: updated", result.stdout)
