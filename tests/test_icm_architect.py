from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "new-project" / "scripts"))
import check_icm as icm
sys.path.pop(0)


class ArchitectCheckTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / icm.NAME
        self.path.mkdir()
        (self.path / "SKILL.md").write_bytes(b"hello\n")
        self.rev = "a" * 40
        self.tree = {"truncated": False, "tree": [
            {"type": "blob", "mode": "100644", "path": "SKILL.md",
             "sha": "ce013625030ba8dba906f756967f9e9ca394464a"}
        ]}

    def test_missing_incomplete_and_ambiguous_do_not_query_upstream(self):
        other = self.path.parent / "other"
        with patch.object(icm, "api") as api:
            self.assertEqual(icm.inspect([other])["status"], "missing")
            other.mkdir()
            self.assertEqual(icm.inspect([other])["status"], "incomplete")
            self.assertEqual(icm.inspect([self.path, other])["status"], "multiple")
            api.assert_not_called()

    def test_plain_install_matches_pinned_snapshot(self):
        (self.path / ".git").mkdir()
        with patch.object(icm, "api", side_effect=[{"sha": self.rev}, self.tree]) as api:
            result = icm.inspect([self.path])
            self.assertEqual(result["status"], "current")
            self.assertEqual(result["commit"], self.rev)
            api.assert_called_with(f"git/trees/{self.rev}?recursive=1")

    def test_changes_include_nested_files_and_preserve_customizations(self):
        (self.path / "SKILL.md").write_bytes(b"local")
        (self.path / "scripts").mkdir()
        local = self.path / "scripts" / "helper.py"
        local.write_bytes(b"custom")
        self.tree["tree"].append({"type": "blob", "mode": "100644",
                                   "path": "references/core.md", "sha": "b" * 40})
        with patch.object(icm, "api", side_effect=[{"sha": self.rev}, self.tree]):
            result = icm.inspect([self.path])
        self.assertEqual(result["status"], "different")
        self.assertEqual(result["changed"], ["SKILL.md"])
        self.assertEqual(result["installed_only"], ["scripts/helper.py"])
        self.assertEqual(result["upstream_only"], ["references/core.md"])
        self.assertEqual(local.read_bytes(), b"custom")

    def test_supporting_file_change_alone_requires_review(self):
        helper = self.path / "scripts" / "links.py"
        helper.parent.mkdir()
        helper.write_bytes(b"local change")
        self.tree["tree"].append({"type": "blob", "mode": "100644",
                                   "path": "scripts/links.py", "sha": "b" * 40})
        with patch.object(icm, "api", side_effect=[{"sha": self.rev}, self.tree]):
            result = icm.inspect([self.path])
        self.assertEqual(result["status"], "different")
        self.assertEqual(result["changed"], ["scripts/links.py"])

    def test_failed_or_partial_comparison_never_claims_currency(self):
        self.tree["truncated"] = True
        with patch.object(icm, "api", side_effect=[{"sha": self.rev}, self.tree]):
            with self.assertRaises(ValueError):
                icm.inspect([self.path])
        with patch.object(icm, "api", side_effect=subprocess.TimeoutExpired("gh", 30)):
            with patch.object(sys, "argv", ["check_icm.py", "--path", str(self.path)]):
                with patch("builtins.print") as output:
                    self.assertEqual(icm.main(), 1)
                    self.assertIn("unverified", output.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
