"""Unit tests for the Gemini trial manifest validator."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from validate_gemini_trial import validate_manifest


def sample_manifest():
    path = Path(__file__).resolve().parents[1] / "gemini" / "10_PAGE_TRIAL_TEMPLATE.json"
    return json.loads(path.read_text(encoding="utf-8"))


class ManifestValidationTests(unittest.TestCase):
    def test_template_has_ten_blocked_unique_slots(self):
        data = sample_manifest()
        self.assertEqual(validate_manifest(data), [])
        self.assertEqual(len(data["page_tasks"]), 10)
        self.assertTrue(all(row["status"] == "BLOCKED_SOURCE" for row in data["page_tasks"]))

    def test_duplicate_task_id_is_rejected(self):
        data = sample_manifest()
        data["page_tasks"][1]["task_id"] = data["page_tasks"][0]["task_id"]
        self.assertTrue(any("duplicate task_id" in issue for issue in validate_manifest(data)))

    def test_unbound_page_cannot_be_done(self):
        data = sample_manifest()
        data["page_tasks"][0]["status"] = "DONE"
        data["page_tasks"][0]["stage"] = "COMPLETE"
        self.assertTrue(any("requires Drive file ID" in issue for issue in validate_manifest(data)))

    def test_partial_source_binding_is_rejected(self):
        data = sample_manifest()
        data["page_tasks"][0]["source_binding"]["drive_file_id"] = "drive-id-placeholder"
        self.assertTrue(any("partial source binding" in issue for issue in validate_manifest(data)))


if __name__ == "__main__":
    unittest.main()
