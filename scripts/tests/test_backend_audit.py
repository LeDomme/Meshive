import copy
import datetime as dt
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
import check_backend_audit as audit


class BackendAuditExceptionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.application = pathlib.Path(self.temp.name)
        self.source = self.application / "images.py"
        self.source.write_text("from PIL import Image, ImageOps\n", encoding="utf-8")
        self.today = dt.date(2026, 12, 24)
        self.report = {
            "dependencies": [
                {
                    "name": "pillow",
                    "version": "13.0.0",
                    "vulns": [
                        {
                            "id": "CVE-2026-137940",
                            "aliases": ["GHSA-rr9w-vmjp-9cg9"],
                            "fix_versions": [],
                        }
                    ],
                },
                {"name": "fastapi", "version": "1.0.0", "vulns": []},
            ],
            "fixes": [],
        }

    def accepted(self):
        return audit.exception_applies(self.report, self.today, self.application)

    def test_exact_unfixed_finding_is_accepted(self):
        self.assertTrue(self.accepted())

    def test_cve_alias_is_accepted(self):
        self.report["dependencies"][0]["vulns"][0]["id"] = "GHSA-rr9w-vmjp-9cg9"
        self.report["dependencies"][0]["vulns"][0]["aliases"] = [audit.CVE]
        self.assertTrue(self.accepted())

    def test_new_fixed_version_blocks(self):
        self.report["dependencies"][0]["vulns"][0]["fix_versions"] = ["13.1.0"]
        self.assertFalse(self.accepted())

    def test_expired_exception_blocks(self):
        self.today = audit.EXPIRES
        self.assertFalse(self.accepted())

    def test_another_vulnerability_blocks(self):
        other = {"id": "CVE-2026-00001", "aliases": [], "fix_versions": []}
        self.report["dependencies"][1]["vulns"].append(other)
        self.assertFalse(self.accepted())

    def test_wrong_package_or_version_blocks(self):
        for key, value in (("name", "other"), ("version", "13.1.0")):
            with self.subTest(key=key):
                original = copy.deepcopy(self.report)
                self.report["dependencies"][0][key] = value
                self.assertFalse(self.accepted())
                self.report = original

    def test_different_cve_blocks(self):
        self.report["dependencies"][0]["vulns"][0]["id"] = "CVE-2026-00002"
        self.assertFalse(self.accepted())

    def test_skipped_dependency_blocks(self):
        self.report["dependencies"][1] = {"name": "fastapi", "skip_reason": "unavailable"}
        self.assertFalse(self.accepted())

    def test_affected_api_reference_blocks(self):
        for source in ("from PIL import ImageMath", "import PIL._imagingmath"):
            with self.subTest(source=source):
                self.source.write_text(source, encoding="utf-8")
                self.assertFalse(self.accepted())

    def test_missing_application_sources_block(self):
        self.source.unlink()
        self.assertFalse(self.accepted())

    def test_no_findings_does_not_activate_exception(self):
        self.report["dependencies"][0]["vulns"] = []
        self.assertFalse(self.accepted())

class BackendAuditGateTests(unittest.TestCase):
    def invoke(self, status, output, approved=False):
        result = subprocess.CompletedProcess(args=[], returncode=status, stdout=output)
        with (
            mock.patch.object(audit.subprocess, "run", return_value=result) as run,
            mock.patch.object(audit, "exception_applies", return_value=approved) as applies,
            mock.patch("builtins.print"),
        ):
            actual = audit.main()
        return actual, run, applies

    def test_clean_audit_passes_without_exception(self):
        actual, _, applies = self.invoke(0, '{"dependencies":[]}')
        self.assertEqual(actual, 0)
        applies.assert_not_called()

    def test_audit_error_is_not_suppressed(self):
        actual, _, applies = self.invoke(2, "error", approved=True)
        self.assertEqual(actual, 2)
        applies.assert_not_called()

    def test_malformed_report_blocks(self):
        actual, _, applies = self.invoke(1, "invalid", approved=True)
        self.assertEqual(actual, 1)
        applies.assert_not_called()

    def test_rejected_finding_blocks(self):
        actual, _, applies = self.invoke(1, '{"dependencies":[]}')
        self.assertEqual(actual, 1)
        applies.assert_called_once()

    def test_approved_finding_passes_but_unfiltered_audit_runs(self):
        actual, run, applies = self.invoke(1, '{"dependencies":[]}', approved=True)
        self.assertEqual(actual, 0)
        self.assertNotIn("--ignore-vuln", run.call_args.args[0])
        applies.assert_called_once()


if __name__ == "__main__":
    unittest.main()
