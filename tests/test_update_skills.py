"""Synthetic installed-copy scenarios; never touches real installations or network."""
import importlib.util
import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from contextlib import contextmanager, ExitStack
import glob

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('compare_skills', ROOT / 'update-skills/scripts/compare.py')
compare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compare)


class UpdateSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def skill(self, name, script='old'):
        path = self.root / name
        path.mkdir(parents=True)
        (path / 'SKILL.md').write_text('---\nname: demo\ndescription: fixture\n---\n# Demo\n', encoding='utf-8')
        (path / 'run.py').write_text(script, encoding='utf-8')
        return path

    def link(self, source, destination):
        if os.name == 'nt':
            env = dict(os.environ, SKILL_TEST_SOURCE=str(source), SKILL_TEST_DEST=str(destination))
            subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command',
                            "$ErrorActionPreference='Stop'; New-Item -ItemType Junction -Path $env:SKILL_TEST_DEST -Target $env:SKILL_TEST_SOURCE | Out-Null"],
                           check=True, env=env, capture_output=True)
        else:
            destination.symlink_to(source, target_is_directory=True)

    def test_full_tree_script_change_removal_and_customization(self):
        original = self.skill('original')
        installed = self.skill('installed')
        upstream = self.skill('upstream', 'new')
        (original / 'removed.txt').write_text('old')
        (installed / 'removed.txt').write_text('old')
        (upstream / 'reference.md').write_text('added')
        result = compare.compare(installed, upstream, compare.tree(original))
        self.assertEqual(result['status'], 'update available')
        self.assertEqual(result['modified'], ['run.py'])
        self.assertEqual(result['removed'], ['removed.txt'])
        self.assertEqual(result['added'], ['reference.md'])
        (installed / 'run.py').write_text('custom')
        self.assertEqual(compare.compare(installed, upstream, compare.tree(original))['status'], 'locally edited')

    def test_unrelated_repository_change_is_current(self):
        original = self.skill('repository/skill')
        installed = self.skill('installed')
        (original.parent / 'unrelated.md').write_text('irrelevant')
        self.assertEqual(compare.compare(installed, original)['status'], 'current')
        self.assertFalse(compare.compare(installed, original)['baseline_known'])

    @contextmanager
    def execute_modes(self, modes):
        if os.name != 'nt':
            for file, mode in modes.items():
                file.chmod(mode)
            yield
        else:
            # Windows cannot chmod POSIX bits: emulate only that filesystem boundary.
            original_stat = Path.stat
            def posix_stat(file, *args, **kwargs):
                result = original_stat(file, *args, **kwargs)
                if file in modes:
                    fields = {name: getattr(result, name) for name in dir(result) if name.startswith('st_')}
                    fields['st_mode'] = (result.st_mode & ~0o777) | modes[file]
                    return SimpleNamespace(**fields)
                return result
            with patch.object(Path, 'stat', posix_stat), patch.object(compare, 'os', SimpleNamespace(name='posix', scandir=os.scandir)):
                yield

    def test_unreadable_subtree_raises_instead_of_claiming_current(self):
        installed = self.skill('installed')
        upstream = self.skill('upstream')
        hidden = installed / 'private'
        hidden.mkdir()
        (hidden / 'local.txt').write_text('local customization')
        original = os.scandir
        def denied(path):
            if Path(path) == hidden:
                raise PermissionError('synthetic unreadable subtree')
            return original(path)
        with ExitStack() as patches:
            patches.enter_context(patch.object(os, 'scandir', denied))
            if hasattr(glob, '_StringGlobber'):
                patches.enter_context(patch.object(glob._StringGlobber, 'scandir', staticmethod(denied)))
            with self.assertRaisesRegex(PermissionError, 'synthetic unreadable subtree'):
                compare.compare(installed, upstream)

    def test_unreadable_subtree_cli_exits_unsuccessfully(self):
        installed = self.skill('installed')
        upstream = self.skill('upstream')
        (installed / 'private').mkdir()
        (installed / 'private/local.txt').write_text('local customization')
        code = '''import glob, os, pathlib, runpy, sys
original = os.scandir
def denied(path):
    if pathlib.Path(path).name == 'private':
        raise PermissionError('synthetic unreadable subtree')
    return original(path)
os.scandir = denied
if hasattr(glob, '_StringGlobber'):
    glob._StringGlobber.scandir = staticmethod(denied)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
'''
        result = subprocess.run([sys.executable, '-B', '-c', code,
                                 str(ROOT / 'update-skills/scripts/compare.py'), 'compare',
                                 str(installed), str(upstream)], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('synthetic unreadable subtree', result.stderr)
        self.assertNotIn('"status": "current"', result.stdout)

    def test_unreadable_inventory_root_is_unverified(self):
        root = self.root / 'skills'
        root.mkdir()
        original_scan, original_list = os.scandir, os.listdir
        def scan(path):
            if Path(path) == root:
                raise PermissionError('synthetic unreadable root')
            return original_scan(path)
        def listing(path):
            if Path(path) == root:
                raise PermissionError('synthetic unreadable root')
            return original_list(path)
        with patch.object(os, 'scandir', scan), patch.object(os, 'listdir', listing):
            result = compare.inventory([root])
        self.assertEqual(result[0]['status'], 'not verified')
        self.assertIn('synthetic unreadable root', result[0]['error'])

    def test_execute_only_upstream_changes_are_visible_for_owner_group_and_other(self):
        installed = self.skill('installed')
        upstream = self.skill('upstream')
        for bit in (0o100, 0o010, 0o001):
            with self.subTest(execute_bit=oct(bit)), self.execute_modes({
                    installed / 'run.py': 0o644, upstream / 'run.py': 0o644 | bit}):
                result = compare.compare(installed, upstream)
                self.assertEqual(result['status'], 'update available')
                self.assertEqual(result['modified'], ['run.py'])

    def test_execute_only_local_edits_are_preserved_for_owner_group_and_other(self):
        installed = self.skill('installed')
        original = self.skill('original')
        upstream = self.skill('upstream')
        for bit in (0o100, 0o010, 0o001):
            with self.subTest(execute_bit=oct(bit)), self.execute_modes({
                    installed / 'run.py': 0o644 | bit, original / 'run.py': 0o644,
                    upstream / 'run.py': 0o644}):
                result = compare.compare(installed, upstream, compare.tree(original))
                self.assertEqual(result['local_changes'], ['run.py'])
                self.assertEqual(result['status'], 'locally edited')

    def test_unknown_and_unavailable_sources_do_not_hide_other_copies(self):
        known = self.skill('skills/known')
        unknown = self.skill('skills/unknown')
        result = compare.inventory([known.parent, self.root / 'absent'])
        self.assertEqual([r.get('name') for r in result[:2]], ['known', 'unknown'])
        self.assertEqual(result[2]['status'], 'root absent')
        with self.assertRaises(FileNotFoundError):
            compare.compare(unknown, self.root / 'unavailable-source')
        self.assertEqual(compare.compare(known, known)['status'], 'current')

    def test_aliases_and_broken_links_are_accounted_for(self):
        skill = self.skill('skills/real')
        self.link(skill, skill.parent / 'alias')
        target = self.root / 'missing'
        target.mkdir()
        self.link(target, skill.parent / 'broken')
        target.rmdir()
        result = {r['name']: r for r in compare.inventory([skill.parent])}
        self.assertEqual(result['alias']['resolved'], str(skill.resolve()))
        self.assertEqual(result['broken']['status'], 'not verified')

    def test_embedded_links_require_inspection(self):
        skill = self.skill('skill')
        self.link(self.root, skill / 'escape')
        with self.assertRaisesRegex(ValueError, 'Embedded link'):
            compare.tree(skill)

    def test_partial_approval_preserves_refusal_and_moving_revision(self):
        proposals = [dict(copy=name, repository='fixture', subtree=name, revision='a' * 40,
                          installed_files={}, upstream_files={'SKILL.md': name})
                     for name in ('icm-architect', 'ponytail')]
        self.assertEqual(compare.approved_actions(proposals, []), [])
        self.assertEqual(compare.approved_actions(proposals, [proposals[1]]), [proposals[1]])
        self.assertEqual(compare.approved_actions(proposals, proposals), proposals)
        moved = [dict(p, revision='b' * 40) for p in proposals]
        self.assertEqual(compare.approved_actions(moved, proposals), [])
        changed = [dict(p, upstream_files={'SKILL.md': 'changed'}) for p in proposals]
        self.assertEqual(compare.approved_actions(changed, proposals), [])

    def test_review_alone_still_needs_ponytail_and_missing_choices_are_independent(self):
        self.skill('skills/ponytail-review')
        names = {r['name'] for r in compare.inventory([self.root / 'skills'])}
        missing = {'icm-architect', 'ponytail'} - names
        self.assertEqual(missing, {'icm-architect', 'ponytail'})
        proposals = [{'copy': n, 'revision': 'a' * 40} for n in sorted(missing)]
        for approvals in ([], proposals[:1], proposals[1:], proposals):
            self.assertEqual(compare.approved_actions(proposals, approvals), approvals)

    def test_real_owning_installer_changes_only_approved_skill_and_second_check_is_current(self):
        source = self.root / 'source'
        first = self.skill('source/first')
        second = self.skill('source/second')
        destination, store = self.root / 'active', self.root / 'store'
        def install(names):
            subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/install_skills.py'),
                            '--source', str(source), '--dest', str(destination), '--store', str(store),
                            '--skills', *names], check=True, capture_output=True, text=True)
        install(['first', 'second'])
        unchanged = compare.tree(destination / 'second')
        baseline = compare.tree(destination / 'first')
        (first / 'run.py').write_text('new-script-only')
        (second / 'run.py').write_text('unapproved-update')
        proposal = dict(copy='first', revision='a' * 40, installed_files=baseline,
                        upstream_files=compare.tree(first))
        selected = compare.approved_actions([proposal], [dict(proposal)])
        install([p['copy'] for p in selected])
        self.assertEqual(compare.compare(destination / 'first', first)['status'], 'current')
        self.assertEqual(compare.tree(destination / 'second'), unchanged)
        self.assertEqual(compare.compare(destination / 'second', second)['status'], 'update available')
        report = subprocess.run([sys.executable, '-B', str(ROOT / 'update-skills/scripts/compare.py'),
                                 'compare', str(destination / 'first'), str(first)],
                                capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(report.stdout)['status'], 'current')


if __name__ == '__main__':
    unittest.main()
