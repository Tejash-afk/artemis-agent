"""Exercise approval review and resume across separate CLI invocations."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate_tasks.py"


class WorkerApprovalTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.task_file = Path(temporary.name) / "TASKS.json"
        self.task = {
            "id": "IMPORT-1",
            "goal": "Validate purchase-order imports",
            "role": "Purchase Order CSV Validation",
            "status": "pending",
            "dependencies": [],
            "write_paths": ["orders/csv_codec.py"],
            "verification": "Run the CSV import tests",
            "worker_brief": "Read the purchase-order contract and report row-level errors.",
            "approval_required": True,
        }
        self.save()

    def save(self):
        self.task_file.write_text(json.dumps({"tasks": [self.task]}), encoding="utf-8")

    def run_validator(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", str(VALIDATOR), str(self.task_file), *args],
            capture_output=True, encoding="utf-8", timeout=10,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def review(self):
        return json.loads(self.run_validator("--review-brief", self.task["id"]).stdout)

    def record_fixture_approval(self, review):
        self.task["worker_approval"] = {
            "revision": review["revision"],
            "approved_by": "test requester",
            "approved_at": "2026-12-20T12:00:00Z",
            "source": "simulated user approval for " + review["revision"],
        }
        self.save()

    def check(self, expected=0):
        return self.run_validator("--check-approval", self.task["id"], expected=expected)

    def test_resume_requires_fresh_approval_for_an_edited_brief(self):
        original = self.review()
        self.record_fixture_approval(original)
        self.task["status"] = "running"
        self.task["assignment"] = "test-agent"
        self.task["assigned_brief_revision"] = original["revision"]
        self.task["evidence"] = ["Initial contract reviewed"]
        self.save()
        self.assertEqual(json.loads(self.check().stdout), original)

        self.task["worker_brief"] += " Also summarize rejected rows."
        self.save()
        stale = self.check(expected=1)
        self.assertIn("does not match the current brief revision", stale.stderr)
        self.assertEqual(stale.stdout, "")
        revised = self.review()
        self.assertNotEqual(revised["revision"], original["revision"])
        self.assertEqual(self.task["assigned_brief_revision"], original["revision"])

        self.record_fixture_approval(revised)
        self.assertEqual(json.loads(self.check().stdout), revised)

    def test_write_path_changes_invalidate_approval(self):
        self.record_fixture_approval(self.review())
        self.task["write_paths"].append("orders/store.py")
        self.save()
        self.assertIn("does not match", self.check(expected=1).stderr)

    def test_an_approval_from_another_task_is_rejected(self):
        self.record_fixture_approval(self.review())
        self.task["id"] = "IMPORT-2"
        self.save()
        self.assertIn("does not match", self.check(expected=1).stderr)

    def test_legacy_task_can_validate_without_being_dispatchable(self):
        del self.task["worker_brief"]
        self.task["brief_path"] = "briefs/import.md"
        self.save()
        self.assertIn("valid graph", self.run_validator().stdout)
        self.assertIn("inline worker_brief", self.check(expected=1).stderr)

    def test_approval_needs_an_identifiable_source(self):
        self.assertIn("missing user approval", self.check(expected=1).stderr)
        self.record_fixture_approval(self.review())
        self.task["worker_approval"]["source"] = ""
        self.save()
        self.assertIn("missing user approval", self.check(expected=1).stderr)
