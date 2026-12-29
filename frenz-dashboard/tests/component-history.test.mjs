import test from 'node:test';
import assert from 'node:assert/strict';
import { componentCounts, renderHistory } from '../scripts/component-history.mjs';

const original = {
  component: 'fluent/Dropdown', placement: 'summary/status', attempt: 1, inUse: false,
  outcome: 'worked', evidence: 'Keyboard selection passed.', requestedChange: 'Show all selected values.',
};
const replacement = {
  component: 'fluent/TagPicker', placement: original.placement, attempt: 2, inUse: true,
  outcome: 'unverified', evidence: 'Touch test pending.',
};
const failed = {
  ...original, placement: 'records/status', outcome: 'failed', evidence: 'Last value clipped at 200% zoom.',
  why: 'The panel had a fixed height.', next: 'Try a flexible height and retest zoom.',
};

test('counts reused components by placement and keeps a successful trial after a requested change', () => {
  const rows = [original, replacement, { ...replacement, placement: 'detail/status', attempt: 1 }];
  const counts = componentCounts(rows);
  assert.deepEqual(counts.get(original.component),
    { inUse: 0, tried: 1, changeRequested: 1, worked: 1, failed: 0, unverified: 0 });
  assert.deepEqual(counts.get(replacement.component),
    { inUse: 2, tried: 2, changeRequested: 0, worked: 0, failed: 0, unverified: 2 });
  assert.deepEqual(componentCounts(rows), counts);
  assert.equal(componentCounts([]).size, 0);
});

test('a corrected retry retains the failure without inferring a user request', () => {
  const { requestedChange, ...first } = failed;
  const retry = { ...replacement, component: first.component, placement: first.placement,
    outcome: 'worked', evidence: 'Passed at 200% zoom.' };
  assert.deepEqual(componentCounts([first, retry]).get(first.component),
    { inUse: 1, tried: 2, changeRequested: 0, worked: 1, failed: 1, unverified: 0 });
});

test('reports change requests and failure recommendations independently and keeps feedback in its cell', () => {
  const rows = [original, replacement, { ...failed, requestedChange: 'Show A | B\n<expanded>' }];
  const report = renderHistory(rows);
  assert.equal(renderHistory(rows), report);
  assert.ok(report.includes('| `fluent/Dropdown` | 0 | 2 | 2 | 1 | 1 | 0 |'));
  assert.ok(report.includes('Show all selected values. | — | — |'));
  assert.ok(report.includes('Show A &#124; B &#60;expanded&#62;'));
  assert.ok(report.includes(`${failed.why} | ${failed.next}`));
});

test('rejects ambiguous counts and incomplete failure records', () => {
  assert.throws(() => componentCounts([original, original]), /duplicate/);
  assert.throws(() => componentCounts([{ ...original, inUse: true }, replacement]), /multiple active/);
  for (const field of ['why', 'next', 'evidence', 'requestedChange']) {
    assert.throws(() => componentCounts([{ ...failed, [field]: ' ' }]), /Row 1/);
  }
  assert.throws(() => componentCounts([{ ...replacement, outcome: 'assumed' }]), /outcome/);
});

test('a missing trial must not silently erase an earlier failure from the report', () => {
  const third = { ...replacement, attempt: 3 };
  assert.throws(() => renderHistory([original, third]), /missing attempt 2/);
  assert.throws(() => renderHistory([replacement]), /missing attempt 1/);
  const second = { ...failed, placement: original.placement, attempt: 2 };
  assert.doesNotThrow(() => renderHistory([third, original, second]));
});
