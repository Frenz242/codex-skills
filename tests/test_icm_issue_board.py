"""Exercise both skills' shared board helper without contacting GitHub."""
from contextlib import redirect_stdout, redirect_stderr
from importlib.util import module_from_spec, spec_from_file_location
import io
from pathlib import Path
import unittest
from unittest.mock import patch, call

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "process-issues/scripts/issue_board.py"
spec = spec_from_file_location("issue_board", SCRIPT)
board = module_from_spec(spec)
spec.loader.exec_module(board)
REPO = "repos/owner/repo"
PATH = REPO + "/issues/1"
STATUSES = ["Backlog", "Todo", "In progress", "In review"]
TYPES = ["Task", "Bug", "Feature"]
OPTIONS = [{"name": value} for value in STATUSES + TYPES]
AVAILABLE = {"status": STATUSES, "type": TYPES}


def issue(*labels, **extra):
    return dict({"number": 1, "state": "open", "repository_url": "https://api.github.com/" + REPO,
                 "labels": [{"name": label} for label in labels],
                 "status": {"name": "Backlog"}, "type": None}, **extra)


class BoardTests(unittest.TestCase):
    def test_all_mappings_preserve_supplemental_labels(self):
        for label, value in [("ready", "Todo"), ("blocked", "Backlog"),
                             ("in-progress", "In progress"), ("needs-review", "In review"),
                             ("waiting-on-merge", "In review")]:
            for kind, expected in [("bug", "Bug"), ("enhancement", "Feature"),
                                   ("documentation", "Task"), ("maintenance", "Task")]:
                row = issue("agent:" + label, "type:" + kind, "no-agent", "priority:high", status=None)
                self.assertEqual(board.plan(row, AVAILABLE), ({"status": value, "type": expected}, []))

    def test_manual_and_conflicting_fields_do_not_grant_work(self):
        self.assertEqual(board.plan(issue(status=None), AVAILABLE), ({"status": "Backlog"}, []))
        self.assertEqual(board.plan(issue(status={"name": "Todo"}), AVAILABLE), ({}, []))
        for row in [issue("agent:ready", "agent:blocked", "type:unknown"),
                    issue("agent:ready", "type:bug", type={"name": "Epic"}, status={"name": "Draft"}),
                    issue("type:bug", "type:maintenance")]:
            fields, gaps = board.plan(row, AVAILABLE)
            self.assertFalse(fields)
            self.assertTrue(gaps)

    def run_api(self, responses, expected, numbers=(1,), apply=True):
        with patch.object(board, "api", side_effect=responses) as api, \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(board.reconcile(REPO, numbers, apply), expected)
            return api.call_args_list[2:]

    def test_paginated_sweep_rechecks_before_minimal_write_and_reads_back(self):
        first = [issue(number=i, pull_request={}) for i in range(2, 102)]
        row = issue("agent:ready", "type:bug")
        fresh = issue("agent:blocked", "type:bug")
        after = dict(fresh, type={"name": "Bug"})
        calls = self.run_api([OPTIONS, OPTIONS, first, [row], fresh, {}, after], 0, None)
        self.assertTrue(calls[1].args[0].endswith("page=2"))
        self.assertEqual(calls[2:], [call(PATH), call(PATH, type="Bug"), call(PATH)])
        self.assertEqual(self.run_api([OPTIONS, OPTIONS, after], 0), [call(PATH)])

    def test_preview_closed_moved_and_pull_requests_are_read_only(self):
        row = issue("agent:ready")
        self.assertEqual(self.run_api([OPTIONS, OPTIONS, row], 0, apply=False), [call(PATH)])
        for changed in [dict(row, state="closed"), dict(row, repository_url="other"),
                        dict(row, pull_request={})]:
            self.assertEqual(len(self.run_api([OPTIONS, OPTIONS, [row], changed], 0, None)), 2)

    def test_missing_status_does_not_block_type_and_silent_failure_is_reported(self):
        row = issue("agent:ready", "type:bug")
        calls = self.run_api([OSError(), OPTIONS, row, {}, row], 1)
        self.assertEqual(calls, [call(PATH), call(PATH, type="Bug"), call(PATH)])

    def test_both_skills_route_to_the_same_helper(self):
        for stage in ["process-issues/stages/03_triage", "sync-after-merge/stages/03_reconcile"]:
            guide = ROOT / stage / "guide.md"
            self.assertIn("references/issue-board.md)", guide.read_text(encoding="utf-8"))
        reference = ROOT / "process-issues/references/issue-board.md"
        self.assertIn("](../scripts/issue_board.py)", reference.read_text(encoding="utf-8"))
