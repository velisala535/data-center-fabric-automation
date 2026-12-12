import unittest
import io
from pathlib import Path
from contextlib import redirect_stdout

from automation.validate_fabric import validate

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"


class FabricValidationTests(unittest.TestCase):

    def run_scenario(self, scenario):
        output = io.StringIO()

        with redirect_stdout(output):
            code = validate(EVIDENCE / scenario)

        return code, output.getvalue()

    def test_healthy_baseline(self):
        code, report = self.run_scenario("healthy")

        self.assertEqual(code, 0)
        self.assertIn("Passed: 24", report)
        self.assertIn("Failed: 0", report)

    def test_spine_failure_detection(self):
        code, report = self.run_scenario("degraded")

        self.assertEqual(code, 1)
        self.assertIn("Passed: 12", report)
        self.assertIn("Failed: 12", report)

        failures = [
            line for line in report.splitlines()
            if line.startswith("[FAIL]")
        ]

        self.assertEqual(len(failures), 12)
        self.assertEqual(
            sum("BGP neighbor" in x for x in failures), 6
        )
        self.assertEqual(
            sum("ECMP redundancy" in x for x in failures), 6
        )
        self.assertFalse(
            any("installed route" in x for x in failures)
        )

    def test_network_recovery(self):
        code, report = self.run_scenario("recovered")

        self.assertEqual(code, 0)
        self.assertIn("Passed: 24", report)
        self.assertIn("Failed: 0", report)


if __name__ == "__main__":
    unittest.main()
