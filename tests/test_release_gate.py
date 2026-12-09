"""Release gate tests: prove missing evidence and clauses cause a hard failure."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validate_skills", BASE / "scripts/validate-skills.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for relative in validator.REQUIRED:
            file = self.root / relative
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("placeholder\n", encoding="utf-8")
        self.skill = self.root / "skills/self-check-validation/SKILL.md"
        self.original = (
            "\n".join(validator.MANDATORY) + "\n"
            + "https://app.notion.com/431edb2a848a81469e94c27dd4ca694f\n"
        )
        self.skill.write_text(self.original, encoding="utf-8")
        patcher = patch.object(validator, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_complete_evidence_passes(self):
        self.assertEqual([], validator.validate())

    def test_missing_required_file_blocks_release(self):
        (self.root / "AGENTS.md").unlink()
        self.assertTrue(validator.validate())

    def test_missing_mandatory_release_clause_blocks_release(self):
        self.skill.write_text(self.original.replace(
            "if any required test fails, is not run, or lacks valid evidence", ""
        ), encoding="utf-8")
        self.assertTrue(validator.validate())

    def test_corrupted_notion_reference_blocks_release(self):
        self.skill.write_text(self.original.replace(
            "Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b)",
            "Untitled"
        ), encoding="utf-8")
        self.assertTrue(validator.validate())

    def test_missing_skill_blocks_release(self):
        self.skill.unlink()
        self.assertTrue(validator.validate())

if __name__ == "__main__":
    unittest.main()
