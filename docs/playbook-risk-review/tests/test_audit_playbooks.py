import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ansible_risk_audit", ROOT / "scripts" / "audit_playbooks.py")
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class AuditTests(unittest.TestCase):
    def test_unguarded_command(self):
        self.assertIn("R001", AUDIT.task_findings({"command": "echo hi"}))

    def test_guarded_command(self):
        self.assertEqual(AUDIT.task_findings({"command": {"cmd": "touch /tmp/x", "creates": "/tmp/x"}}), [])

    def test_changed_when(self):
        self.assertNotIn("R001", AUDIT.task_findings({"shell": "echo hi", "changed_when": False}))

    def test_ignore_errors(self):
        self.assertIn("R002", AUDIT.task_findings({"ignore_errors": True}))

    def test_regular_module(self):
        self.assertEqual(AUDIT.task_findings({"ansible.builtin.apt": {"name": "curl", "state": "present"}}), [])

    def test_fixture(self):
        findings = AUDIT.audit(ROOT / "fixtures" / "sample-playbook.yml")
        self.assertEqual(sum(code == "R001" for _, code in findings), 2)
        self.assertEqual(sum(code == "R002" for _, code in findings), 1)

    def test_block(self):
        tasks = list(AUDIT.find_tasks({"tasks": [{"block": [{"name": "example", "shell": "echo test"}]}]}))
        self.assertEqual(len(tasks), 2)


if __name__ == "__main__":
    unittest.main()
