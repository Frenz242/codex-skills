import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdtempSync, realpathSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const script = fileURLToPath(new URL('../scripts/pr_history.py', import.meta.url));

test('classify pinned Git histories, reproduce a conflict and verify the repair', t => {
  // A test launched by a Git hook can inherit the caller's repository or index.
  for (const key of ['GIT_DIR', 'GIT_COMMON_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY']) {
    assert.equal(process.env[key], undefined, 'Run outside an inherited Git environment: ' + key);
  }
  const cwd = mkdtempSync(join(realpathSync(tmpdir()), 'pr-history-'));
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  const git = (...args) => execFileSync('git', args, { cwd, encoding: 'utf8' }).trim();
  const probe = (head, base) => {
    const result = spawnSync('python', ['-B', script, head, base], { cwd, encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    return [result.stdout.trim(), result.stderr];
  };
  const commit = (path, value) => {
    writeFileSync(join(cwd, path), value + '\n');
    git('add', path);
    git('commit', '-qm', value);
    return git('rev-parse', 'HEAD');
  };
  git('init', '-q', '-b', 'integration');
  git('config', 'user.name', 'Fixture');
  git('config', 'user.email', 'fixture@example.invalid');
  git('config', 'commit.gpgSign', 'false');
  git('config', 'rerere.enabled', 'false');
  git('config', 'core.autocrlf', 'false');
  const root = commit('settings', 'one');
  const base = commit('settings', 'one two');
  assert.equal(probe(base, base)[0], 'current');
  assert.equal(probe(base, root)[0], 'current');
  assert.equal(probe(root, base)[0], 'fast-forward');
  git('switch', '-q', '--detach', root);
  git('merge', '--ff-only', base);
  assert.equal(git('rev-parse', 'HEAD'), base);

  git('switch', '-q', '--detach', root);
  const clean = commit('extra', 'unchanged');
  assert.equal(probe(clean, base)[0], 'diverged');
  const head = commit('settings', 'one three');
  const conflict = probe(head, base);
  assert.equal(conflict[0], 'conflict');
  assert.match(conflict[1], /settings/);
  assert.deepEqual(probe(head, base), conflict);
  assert.equal(git('status', '--porcelain'), '');
  assert.equal(git('rev-parse', 'HEAD'), head);
  assert.equal(spawnSync('git', ['merge', '--no-ff', '--no-commit', base], { cwd }).status, 1);
  assert.match(git('ls-files', '-u'), /settings/);
  const fixed = commit('settings', 'one two three');
  assert.equal(git('ls-files', '-u'), '');
  assert.equal(git('show', 'HEAD:settings'), 'one two three');
  assert.equal(git('show', 'HEAD:extra'), 'unchanged');
  assert.equal(git('show', '-s', '--format=%P'), head + ' ' + base);
  assert.equal(probe(fixed, base)[0], 'current');
  const next = commit('extra', 'new tip');
  assert.equal(probe(fixed, next)[0], 'fast-forward');
  const unrelated = git('commit-tree', git('rev-parse', 'HEAD^{tree}'), '-m', 'unrelated root');
  for (const invalid of ['HEAD', '0'.repeat(40), unrelated]) {
    const result = spawnSync('python', ['-B', script, invalid, base], { cwd, encoding: 'utf8' });
    assert.equal(result.status, 1);
    assert.equal(result.stdout, '');
    if (invalid === unrelated) assert.match(result.stderr, /merge-tree .*history unverified/);
  }
});
