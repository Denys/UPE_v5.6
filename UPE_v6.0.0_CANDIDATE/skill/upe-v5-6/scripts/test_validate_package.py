import hashlib
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml
from validate_package import FULL_REFERENCE, VERSION, validate


class EvidenceValidation(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "skill"
        shutil.copytree(Path(__file__).resolve().parents[1], self.root)
        self.cases_path = self.root / "evals/acceptance_cases.yaml"
        self.cases = yaml.safe_load(self.cases_path.read_text(encoding="utf-8"))

    def check_rejected(self, message):
        self.cases_path.write_text(yaml.safe_dump(self.cases), encoding="utf-8")
        errors = validate(self.root)
        self.assertTrue(any(message in error for error in errors), errors)

    def test_unknown_declared_result(self):
        self.cases["execution_status"] = "PARTIAL"
        self.cases["verified_on_codex"] = ["UNKNOWN-ID"]
        self.check_rejected("unknown verified case ID")

    def test_empty_partial_result(self):
        self.cases["execution_status"] = "PARTIAL"
        self.cases["verified_on_codex"] = []
        self.check_rejected("PARTIAL requires a nonempty proper subset")

    def write_valid_record(self, version=VERSION):
        self.cases["execution_status"] = "PARTIAL"
        self.cases["verified_on_codex"] = ["UPE-600-01"]
        evidence = {
            "framework_version": version,
            "runtime_version": "test-runtime",
            "model": "test-model",
            "instruction_sha256": {
                relative: hashlib.sha256((self.root / relative).read_text(encoding="utf-8").encode()).hexdigest()
                for relative in ("SKILL.md", FULL_REFERENCE)
            },
            "results": [{"id": "UPE-600-01", "outcome": "PASS", "observations": "Fixture evidence"}],
        }
        (self.root / "evals/codex_results.yaml").write_text(yaml.safe_dump(evidence), encoding="utf-8")

    def test_accepts_current_pass(self):
        self.write_valid_record()
        self.cases_path.write_text(yaml.safe_dump(self.cases), encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_rejects_wrong_version(self):
        self.write_valid_record("5.6.0.4")
        self.check_rejected("framework version mismatch")

    def test_rejects_outdated_instruction_digest(self):
        self.write_valid_record()
        skill = self.root / "SKILL.md"
        with skill.open("a", encoding="utf-8") as handle:
            handle.write("\nUpdated instructions.\n")
        self.check_rejected("instruction digest mismatch: SKILL.md")

    def test_missing_passing_record(self):
        self.cases["execution_status"] = "PARTIAL"
        self.cases["verified_on_codex"] = ["UPE-600-01"]
        (self.root / "evals/codex_results.yaml").write_text("results: []\n", encoding="utf-8")
        self.check_rejected("requires a recorded PASS")


if __name__ == "__main__":
    unittest.main()
