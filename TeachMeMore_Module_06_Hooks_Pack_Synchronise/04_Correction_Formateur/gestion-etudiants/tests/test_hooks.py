import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "proteger_fichiers.py"
LOG = ROOT / ".claude" / "hooks" / "journaliser_modifications.py"


def call(script, event):
    return subprocess.run([sys.executable, str(script)], input=json.dumps(event), text=True, capture_output=True, cwd=ROOT)


class TestHooks(unittest.TestCase):
    def test_normal_edit_allowed(self):
        self.assertEqual(call(HOOK, {"tool_input": {"file_path": "statistiques.py"}}).returncode, 0)

    def test_env_blocked(self):
        self.assertEqual(call(HOOK, {"tool_input": {"file_path": ".env"}}).returncode, 2)

    def test_secret_dir_blocked_windows(self):
        self.assertEqual(call(HOOK, {"tool_input": {"file_path": "secrets\\api_key.txt"}}).returncode, 2)

    def test_traversal_blocked(self):
        self.assertEqual(call(HOOK, {"tool_input": {"file_path": "../test.py"}}).returncode, 2)

    def test_invalid_json_blocked(self):
        result = subprocess.run([sys.executable, str(HOOK)], input="{bad", text=True, capture_output=True, cwd=ROOT)
        self.assertEqual(result.returncode, 2)

    def test_audit_log(self):
        output = call(LOG, {"tool_name": "Edit", "tool_input": {"file_path": "statistiques.py"}})
        self.assertEqual(output.returncode, 0)
        lines = (ROOT / ".claude" / "hook-logs" / "edits.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(json.loads(lines[-1])["file"], "statistiques.py")


if __name__ == "__main__":
    unittest.main()
