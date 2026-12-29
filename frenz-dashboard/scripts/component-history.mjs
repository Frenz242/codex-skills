import { readFileSync, realpathSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const outcomes = ['worked', 'failed', 'unverified'];
const identifier = value => typeof value === 'string' && /^[a-zA-Z0-9@_./:-]+$/.test(value);
const note = value => typeof value === 'string' && value.trim().length > 0;

export function componentCounts(history) {
  if (!Array.isArray(history)) throw new Error('Expected an array of component attempts');
  const seen = new Set();
  const active = new Set();
  const counts = new Map();
  for (const [index, row] of history.entries()) {
    const { component, placement, attempt, inUse, outcome, evidence, requestedChange, why, next } = row ?? {};
    const requireField = (valid, message) => {
      if (!valid) throw new Error(`Row ${index + 1}: ${message}`);
    };
    requireField(identifier(component) && identifier(placement), 'supply component and placement IDs');
    requireField(Number.isSafeInteger(attempt) && attempt > 0, 'attempt must be a positive integer');
    const key = `${placement}#${attempt}`;
    requireField(!seen.has(key), 'duplicate placement and attempt');
    seen.add(key);
    requireField(typeof inUse === 'boolean', 'inUse must be true or false');
    requireField(!inUse || !active.has(placement), 'multiple active attempts at one placement');
    if (inUse) active.add(placement);
    requireField(outcomes.includes(outcome) && note(evidence), 'supply outcome and evidence');
    requireField(requestedChange === undefined || note(requestedChange), 'describe the requested change or omit it');
    requireField(outcome !== 'failed' || (note(why) && note(next)), 'failed attempts need why and next');

    const total = counts.get(component) ?? { inUse: 0, tried: 0, changeRequested: 0, worked: 0, failed: 0, unverified: 0 };
    if (inUse) total.inUse++;
    total.tried++;
    if (requestedChange !== undefined) total.changeRequested++;
    total[outcome]++;
    counts.set(component, total);
  }
  for (const { placement, attempt } of history) {
    if (attempt > 1 && !seen.has(`${placement}#${attempt - 1}`)) {
      throw new Error(`${placement}: missing attempt ${attempt - 1}`);
    }
  }
  return counts;
}

// Keep feedback in a single plain-text Markdown cell.
const cell = text => text.trim().replace(/\s+/g, ' ').replace(/[&<>|\\`*_~\[\]]/g, c => `&#${c.charCodeAt(0)};`);

export function renderHistory(history) {
  const counts = componentCounts(history);
  const lines = [
    '# Component counts', '',
    'Derived from [component history](component-history.json). Change requests can overlap any outcome.', '',
    '| Component | In use | Tried | Change requested | Worked | Failed | Unverified |',
    '| --- | ---: | ---: | ---: | ---: | ---: | ---: |',
  ];
  for (const name of [...counts.keys()].sort()) {
    const { inUse, tried, changeRequested, worked, failed, unverified } = counts.get(name);
    lines.push(`| \`${name}\` | ${inUse} | ${tried} | ${changeRequested} | ${worked} | ${failed} | ${unverified} |`);
  }
  const lessons = history.filter(row => row.requestedChange || row.outcome === 'failed');
  if (lessons.length) {
    lines.push('', '## Changes and lessons', '',
      '| Component | Placement and attempt | Requested change | Why it failed | Try next |',
      '| --- | --- | --- | --- | --- |');
    for (const row of lessons) {
      const failed = row.outcome === 'failed';
      lines.push(`| \`${row.component}\` | \`${row.placement}#${row.attempt}\` | ${cell(row.requestedChange ?? '—')} | ${failed ? cell(row.why) : '—'} | ${failed ? cell(row.next) : '—'} |`);
    }
  }
  return lines.join('\n') + '\n';
}

// Print only after all rows validate. The source history is never modified.
if (process.argv[1] && pathToFileURL(realpathSync(process.argv[1])).href === import.meta.url) {
  const history = JSON.parse(readFileSync(process.argv[2], 'utf8').replace(/^\uFEFF/, ''));
  process.stdout.write(renderHistory(history));
}
