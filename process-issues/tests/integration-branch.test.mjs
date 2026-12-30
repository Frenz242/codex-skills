import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import test from 'node:test';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const stage = name => read('stages/' + name + '/guide.md');

// The skill executes Markdown instructions. Check the actual command and routes
// a maintainer follows. Exercise the decisions separately with the scenarios.
test('new work and the draft use the integration branch even when main is the default', () => {
  const command = stage('06_publish').match(/`gh pr create [^`]+`/)[0];
  assert.match(command, /--base <integration-branch>/);
  assert.match(stage('04_claim'), /start from the .*integration branch/);
  assert.match(stage('05_verify'), /integration branch.*baseline/);
  assert.match(read('SKILL.md'), /references\/integration-branch\.md/);
  assert.match(stage('01_setup'), /references\/integration-branch\.md/);
  const policy = read('references/integration-branch.md');
  assert.match(policy, /user's explicit target.*repository instructions/);
  assert.match(policy, /GitHub default only when no instruction designates or restricts the target/);
  assert.match(policy, /single-branch repository.*keeps its default/);
});

test('repair follows the existing head through claim and publication', () => {
  const claim = stage('04_claim').split('For new branches')[0];
  assert.match(claim, /existing PR.*head.*without creating/i);
  assert.match(claim, /review-feedback-triage.md#7-refresh-and-repair-pr-branches/);
  const publish = stage('06_publish').split('gh pr create')[0];
  assert.match(publish, /reuse the existing PR/i);
  assert.match(publish, /skip.*already published/i);
});

test('a draft for another target stays out of resume and Update branch', () => {
  assert.match(stage('03_triage'), /read-only.*resume/i);
  assert.match(read('references/review-feedback-triage.md'), /integration branch.*Update branch/);
  assert.match(read('references/integration-branch.md'), /hold the write.*shared head/);
});

test('ordinary and Yeet merge paths share a fresh target check', () => {
  for (const path of ['SKILL.md', 'references/yeet-mode.md']) {
    const source = read(path);
    assert.match(source, /integration-branch\.md#check-the-live-target/);
    assert.doesNotMatch(source, /targets the intended default branch/);
  }
  const policy = read('references/integration-branch.md');
  assert.match(policy, /before every merge, auto-merge.*queue/i);
  assert.match(policy, /baseRefName/);
  assert.match(policy, /target differs or state is unavailable, stop/);
  assert.match(policy, /Do not retarget/);
  assert.match(policy, /promotion.*deployment/);
});

test('completion and dependencies follow verified integration without assuming auto-close', () => {
  for (const name of ['02_intake', '03_triage', '04_claim', '06_publish']) {
    const guide = stage(name);
    assert.doesNotMatch(guide, /reach(?:ed|ing)? (?:the )?(?:detected |remote )?default branch/);
    assert.match(guide, /integration branch/);
  }
  assert.match(stage('06_publish'), /integration-branch\.md#completion-and-sync/);
  assert.match(read('references/yeet-mode.md'), /integration-branch\.md#completion-and-sync/);
  const policy = read('references/integration-branch.md');
  assert.match(policy, /prove the merge commit is reachable/);
  assert.match(policy, /Never assume automatic closure/);
  assert.match(policy, /sync-after-merge.*local integration branch/);
});
