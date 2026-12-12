import io
import runpy
import unittest
import sys

from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parents[1]


class FabricCLITests(unittest.TestCase):

    def run_cli(self, scenario, expected):
        args = [
            "validate_fabric.py",
            str(ROOT / "evidence" / scenario)
        ]

        with patch.object(sys, "argv", args):
            with redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as result:
                    runpy.run_path(
                        str(ROOT / "automation" / "validate_fabric.py"),
                        run_name="__main__"
                    )

        self.assertEqual(result.exception.code, expected)

    def test_cli_healthy_exit_code(self):
        self.run_cli("healthy", 0)

    def test_cli_degraded_exit_code(self):
        self.run_cli("degraded", 1)
