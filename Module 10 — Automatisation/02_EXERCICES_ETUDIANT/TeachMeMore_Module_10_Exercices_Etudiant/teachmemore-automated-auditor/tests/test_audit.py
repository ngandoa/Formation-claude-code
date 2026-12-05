import json
from pathlib import Path
import tempfile
import unittest
from validator import validate_envelope, AuditValidationError
from audit_runner import produce_report, main

ROOT = Path(__file__).resolve().parents[1]


def example():
    return json.loads((ROOT / "fixtures" / "claude_valid.json").read_text(encoding="utf-8"))


class TestValidator(unittest.TestCase):
    def test_correct_payload(self):
        self.assertEqual(validate_envelope(example())["project"], "teachmemore-demo")

    def test_valid_finding(self):
        self.assertEqual(validate_envelope(example())["findings"][0]["severity"], "medium")

    def test_absent_structured_output(self):
        with self.assertRaises(AuditValidationError):
            validate_envelope({"result": "pas de sortie structurée"})

    def test_severity_unknown(self):
        bad = json.loads((ROOT / "fixtures" / "claude_invalid.json").read_text(encoding="utf-8"))
        with self.assertRaises(AuditValidationError):
            validate_envelope(bad)

    def test_missing_field(self):
        bad = example()
        del bad["structured_output"]["findings"][0]["file"]
        with self.assertRaises(AuditValidationError):
            validate_envelope(bad)

    def test_duplicate_ids(self):
        bad = example()
        bad["structured_output"]["findings"].append(dict(bad["structured_output"]["findings"][0]))
        with self.assertRaises(AuditValidationError):
            validate_envelope(bad)

    def test_empty_status_inconsistent(self):
        bad = example()
        bad["structured_output"]["status"] = "ok"
        with self.assertRaises(AuditValidationError):
            validate_envelope(bad)

    def test_no_mutation(self):
        payload = example()
        before = json.dumps(payload, sort_keys=True)
        validate_envelope(payload)
        self.assertEqual(json.dumps(payload, sort_keys=True), before)

    def test_atomic_report(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "report.json"
            result = produce_report(example(), path)
            self.assertEqual(result, json.loads(path.read_text(encoding="utf-8")))

    def test_invalid_keeps_existing_report(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "report.json"
            path.write_text("previous", encoding="utf-8")
            with self.assertRaises(AuditValidationError):
                produce_report({"structured_output": {}}, path)
            self.assertEqual(path.read_text(encoding="utf-8"), "previous")

    def test_command_mock_success(self):
        with tempfile.TemporaryDirectory() as d:
            code = main(["--mock", str(ROOT / "fixtures" / "claude_valid.json"), "--output", str(Path(d) / "report.json")])
            self.assertEqual(code, 0)

    def test_command_mock_failure(self):
        with tempfile.TemporaryDirectory() as d:
            code = main(["--mock", str(ROOT / "fixtures" / "claude_invalid.json"), "--output", str(Path(d) / "report.json")])
            self.assertNotEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
