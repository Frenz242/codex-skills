import test from 'node:test';
import assert from 'node:assert/strict';
import { decodeState, encodeState, createNavigation } from '../assets/view-state.mjs';

const schema = {
  defaultSection: 'overview', pageSizes: [10, 25, 50, 100], defaultPageSize: 25,
  sections: {
    overview: { sorts: ['name'], defaultSort: 'name', defaultDirection: 'asc', filters: {} },
    entries: { sorts: ['name', 'updated'], defaultSort: 'updated', defaultDirection: 'desc',
      filters: { status: ['open', 'closed'], tag: ['needs review', 'ready'] } },
  },
};
const selected = {
  section: 'entries', filters: { status: 'open', tag: 'needs review' },
  sort: 'name', direction: 'asc', page: 3, pageSize: 50, entry: 'entry_42',
};
// A deterministic browser-history adapter; this is not visual/browser acceptance evidence.
function browserAt(link = '') {
  const browser = new EventTarget();
  let stack = [new URL(link, 'https://example.test/dashboard')];
  let index = 0;
  Object.defineProperty(browser, 'location', { get: () => stack[index] });
  browser.history = {
    state: null,
    get length() { return stack.length; },
    replaceState(_state, _title, url) { stack[index] = new URL(url, stack[index]); },
    pushState(_state, _title, url) {
      stack = stack.slice(0, index + 1);
      stack.push(new URL(url, stack[index]));
      index++;
    },
    back() { if (index > 0) { index--; browser.dispatchEvent(new Event('popstate')); } },
    forward() { if (index + 1 < stack.length) { index++; browser.dispatchEvent(new Event('popstate')); } },
  };
  return browser;
}

test('1. shared query round-trips all view fields independently of local preferences', () => {
  const query = encodeState(selected, schema);
  assert.deepEqual(decodeState(query, schema, 10), selected);
  assert.equal(encodeState(decodeState(query, schema), schema), query);
  assert.match(query, /filter.tag=needs\+review/);
  const browser = browserAt('?' + query);
  const nav = createNavigation(browser, schema, { readPageSize: () => 100 });
  assert.deepEqual(nav.state, selected);
  assert.equal(browser.history.length, 1);
  nav.dispose();
});

test('2. malformed, duplicate, unknown and section-incompatible query values are rejected', () => {
  const state = decodeState('?section=entries&sort=secret&direction=sideways&page=1e3'
    + '&pageSize=999&entry=%3Cscript%3E&filter.status=open&filter.status=closed'
    + '&filter.tag=private&token=secret', schema, 100);
  assert.deepEqual(state, {
    section: 'entries', filters: {}, sort: 'updated', direction: 'desc',
    page: 1, pageSize: 25, entry: null,
  });
  const canonical = encodeState(state, schema);
  assert.ok(!canonical.includes('secret') && !canonical.includes('token'));
  for (const page of ['-1', '0', '1.5', 'Infinity', '9007199254740992']) {
    assert.equal(decodeState('?page=' + page, schema).page, 1);
  }
  assert.equal(decodeState('?section=entries&section=overview', schema).section, 'overview');
  assert.deepEqual(decodeState('?section=overview&filter.status=open&sort=updated', schema).filters, {});
  assert.equal(decodeState('?entry=a&entry=b', schema).entry, null);
});

test('3. Back/Forward and reload restore presentation state without replaying saved-data changes', () => {
  const browser = browserAt('/reports/weekly?' + encodeState(selected, schema) + '#records');
  let savedData = { reviewed: false };
  const nav = createNavigation(browser, schema);
  nav.navigate({ filters: { status: 'closed' }, page: 1, entry: null });
  const next = nav.state;
  assert.equal(browser.location.pathname, '/reports/weekly');
  assert.equal(browser.location.hash, '#records');
  const fromCopy = createNavigation(browserAt(browser.location.href), schema);
  assert.deepEqual(fromCopy.state, next);
  fromCopy.dispose();
  savedData.reviewed = true; // A record write belongs outside navigation.
  browser.history.back();
  assert.deepEqual(nav.state, selected);
  browser.history.forward();
  assert.deepEqual(nav.state, next);
  nav.dispose();
  const reloaded = createNavigation(browser, schema);
  assert.deepEqual(reloaded.state, next);
  assert.deepEqual(savedData, { reviewed: true });
  reloaded.dispose();
});

test('4. explicit page-size selection persists; URLs win and storage failures remain usable', () => {
  let remembered = 10;
  const preferences = { readPageSize: () => remembered, savePageSize: size => { remembered = size; } };
  const nav = createNavigation(browserAt(), schema, preferences);
  assert.equal(nav.state.pageSize, 10);
  nav.navigate({ page: 5 });
  nav.setPageSize('50');
  assert.equal(remembered, 50);
  assert.equal(nav.state.page, 1);
  assert.equal(createNavigation(browserAt(), schema, preferences).state.pageSize, 50);
  const linked = createNavigation(browserAt('?pageSize=25'), schema, preferences);
  assert.equal(linked.state.pageSize, 25);
  assert.equal(remembered, 50);
  linked.setPageSize(999);
  assert.equal(linked.state.pageSize, 25);
  const unavailable = createNavigation(browserAt(), schema, {
    readPageSize: () => { throw Error('blocked'); },
    savePageSize: () => { throw Error('blocked'); },
  });
  unavailable.setPageSize(100);
  assert.equal(unavailable.state.pageSize, 100);
  assert.equal(decodeState('?pageSize=bad', schema, 50).pageSize, 25);
});

test('5. direct-entry close and missing-entry notice preserve the view without leaving the page', () => {
  const browser = browserAt('?' + encodeState(selected, schema));
  let rendered;
  const nav = createNavigation(browser, schema, { onChange: value => { rendered = value; } });
  nav.closeEntry();
  assert.deepEqual(nav.state, { ...selected, entry: null });
  assert.ok(!browser.location.search.includes('entry='));
  assert.equal(browser.history.length, 1);
  nav.navigate({ entry: 'missing' });
  nav.entryUnavailable('old-request');
  assert.equal(nav.state.entry, 'missing');
  nav.entryUnavailable('missing');
  assert.deepEqual(nav.state, { ...selected, entry: null });
  assert.match(rendered.notice, /unavailable/);
  assert.ok(!browser.location.search.includes('entry='));
  const url = browser.location.href;
  nav.dismissNotice();
  assert.equal(rendered.notice, null);
  assert.equal(browser.location.href, url);
  nav.dispose();
});

test('static links share and restore state on the served document without a rewrite', () => {
  const path = '/reports/weekly/index.html';
  const browser = browserAt(path);
  const options = { urlMode: 'fragment' };
  const nav = createNavigation(browser, schema, options);
  nav.navigate(selected);
  const copied = browser.location.href;
  assert.equal(browser.location.pathname + browser.location.search, path);
  assert.equal(browser.location.hash, '#?' + encodeState(selected, schema));

  const opened = browserAt(copied);
  const fromLink = createNavigation(opened, schema, options);
  assert.deepEqual(fromLink.state, selected);
  fromLink.closeEntry();
  assert.equal(opened.history.length, 1);
  assert.deepEqual(fromLink.state, { ...selected, entry: null });
  assert.equal(opened.location.hash, '#?' + encodeState(fromLink.state, schema));
  fromLink.dispose();
  const reloaded = createNavigation(browserAt(opened.location.href), schema, options);
  assert.deepEqual(reloaded.state, fromLink.state);

  browser.history.back();
  assert.equal(nav.state.section, 'overview');
  browser.history.forward();
  assert.deepEqual(nav.state, selected);
  assert.equal(browser.location.href, copied);
  nav.dispose();
  reloaded.dispose();
});

test('fragment navigation handles native hash links and publishes each restored view once', () => {
  const browser = browserAt('/reports/index.html#?section=overview&unknown=value');
  browser.history.pushState(null, '', '#?section=entries');
  const renders = [];
  const nav = createNavigation(browser, schema, {
    urlMode: 'fragment', onChange: result => renders.push(result),
  });
  browser.history.back(); // popstate replaces the old entry with its canonical URL.
  browser.dispatchEvent(new Event('hashchange')); // Same traversal.
  assert.equal(nav.state.section, 'overview');
  assert.equal(browser.location.hash, '#?' + encodeState(nav.state, schema));
  assert.equal(renders.length, 2);
  // Simulate a native same-document link changing the hash without calling navigate().
  browser.history.pushState(null, '', '#?' + encodeState(selected, schema));
  browser.dispatchEvent(new Event('hashchange'));
  assert.deepEqual(nav.state, selected);
  assert.equal(renders.length, 3);
  nav.entryUnavailable(selected.entry);
  assert.match(renders.at(-1).notice, /unavailable/);
  assert.equal(browser.location.hash, '#?' + encodeState({ ...selected, entry: null }, schema));
  assert.equal(browser.history.length, 2);
  assert.equal(renders.length, 4);
  nav.dispose();
  browser.history.back();
  browser.dispatchEvent(new Event('hashchange'));
  assert.equal(renders.length, 4);
});

test('fragment mode migrates legacy links and prefers the routed fragment when both exist', () => {
  const legacy = '/reports/index.html?' + encodeState(selected, schema) + '&unknown=private';
  const browser = browserAt(legacy);
  const nav = createNavigation(browser, schema, { urlMode: 'fragment' });
  assert.deepEqual(nav.state, selected);
  assert.equal(browser.location.href, 'https://example.test/reports/index.html#?' + encodeState(selected, schema));
  assert.equal(browser.history.length, 1);

  const mixed = browserAt(legacy + '#?section=overview&entry=a&entry=b&unknown=private');
  const mixedNav = createNavigation(mixed, schema, { urlMode: 'fragment' });
  assert.equal(mixedNav.state.section, 'overview');
  assert.equal(mixedNav.state.entry, null);
  assert.equal(mixed.location.search, '');
  assert.equal(mixed.location.hash, '#?' + encodeState(mixedNav.state, schema));
  nav.dispose();
  mixedNav.dispose();
});
