# Reusable dashboard UX

## Provenance and adaptation

Derived from the merged WorkTrace dashboard revision: [PR #7](https://github.com/Frenz242/WorkTrace/pull/7), merge commit `7f4c680`, especially `sites/worktrace-dashboard/THEME.md`, `app/theme.css`, `app/dashboard.css`, `lib/projects.ts` and the navigation/detail components.

The principles are captured here so normal use does not require access to WorkTrace. Do not copy its records, operational configuration, time-estimation logic or private data. Its Slate & Indigo palette, six-month Chicago reporting default, chart library and particular chart lineup describe that dashboard; the Frenz defaults generalize them as follows.

## Layout and visual hierarchy

- Lead with the dashboard purpose, current scope and actual freshness. A live indicator requires evidence of a live source; a static snapshot should show its update time.
- Put the global period and filters before the views they affect. Follow with a small set of meaningful KPIs, the primary analytical view, supporting views and relevant records.
- Use understated borders, comfortable whitespace, gently rounded cards and a readable sans-serif font. Highlight one leading metric only when its importance warrants it.
- The source used an approximately 230px desktop sidebar, a 1620px maximum main region, 10-12px card corners and an approximately 1.65:1 primary/supporting chart split. These are optional starting proportions, not fixed requirements. A simple dashboard may need no sidebar.
- On mobile, stack content in priority order, keep controls reachable and wrap long labels. Constrain horizontal scrolling to a deliberate chart/table region, not the whole page. Do not simply shrink desktop charts until labels become unreadable.

## Collapsible navigation and reusable components

- Use one reachable three-line hamburger button with an accessible Menu name, visible focus, `aria-expanded` reflecting the current mode and `aria-controls` pointing to the navigation. When a dashboard has shared left navigation, default to the expanded, grouped sidebar on desktop. Collapse it in place to a narrow, single-column Microsoft 365-style rail. Shrink the layout track so the report gains width. Choose sidebar and rail widths and the breakpoint from the report layout, label lengths and touch targets.
- Render both modes from the same destination list, including Home and links added after load. Each icon remains a native link to its destination in one activation. Preserve link names and hrefs, group labels, order, branding and current-page semantics (`aria-current="page"`). Keep expanded-only appearance controls keyboard-reachable in the expanded sidebar, and retain the selected theme when switching modes.
- Use distinct Microsoft Fluent UI System Icons by default. Map icons by stable destination ID so reordering, filtering or translating labels preserves identity. Bundle a pinned release or commit with its license notice. For an unknown destination, show a bundled fallback glyph and keep the link and its full accessible name. Hide decorative glyphs from assistive technology.
- In the rail, keep the full label available to screen readers. Show it visually on hover and keyboard focus, let Escape dismiss it without moving focus, and keep it readable outside clipping containers. Use a visible shape such as an edge bar for the current page. Keep keyboard focus distinguishable from that marker in both themes and forced colors.
- On a small screen, default to a closed menu and full-width report. Open labeled, touch-friendly links in normal page flow. Wrap long labels and let the page scroll through the last link. Closing from inside returns focus to Menu. Closed mobile links and hidden controls leave the tab order. Desktop rail links stay focusable.
- Store the explicit desktop and mobile choices separately. At a breakpoint or reload, restore the choice for the active layout, or its default. Resizing alone must never save a new choice. If storage is blocked, unavailable or invalid, use usable defaults and keep changes in memory for the current page. Keep menu state outside shared URLs and above the menu component. Toggling preserves route, filters, sort, page, page size, open detail and scroll position as far as reflow permits.
- Reuse Menu, table, sorting, pagination/page-size, detail and callout components wherever behavior matches. Share state validation and serialization rather than duplicating them per view; retain specialized components when their behavior differs.

### Verify navigation

With keyboard and pointer or touch, open and close each navigation menu. Check that its toggle stays reachable and hidden controls leave the focus order. Start at a filtered deep link. Toggle the hamburger, then check the URL, history length, report width, scroll and selected appearance. Follow Home and a late-loaded destination from the rail in one click each. Deep-link directly to the delayed destination and reload before its document arrives. Confirm the route, filters and active link resolve correctly. Exercise Back and Forward. Use different desktop and mobile choices, cross the breakpoint in both directions, reload in each layout and repeat with storage blocked.

At short heights, narrow widths and browser zoom, reach the last link and read the longest label. Use the keyboard and a screen reader to check groups, link names, current page, focus return, Escape and the closed mobile tab order. Inspect both themes, forced colors, reduced motion and applicable print layouts. Record any environment or assistive technology you could not exercise.

## Self-documenting views

- Explain tags, warnings and unique/domain terms in nearby plain-English info boxes or callouts. A new reader should understand the view without consulting its author.
- Explain what a tag means and why it applies; for warnings, explain the trigger, practical effect and relevant next step. Define unusual terms where first used, including units or calculation rules when needed. If a definition or threshold is unresolved, say what is unknown and check the authoritative source.
- Repeated labels may use a shared adjacent legend. Expandable callouts can hold secondary details, but essential warning meaning and actions remain visible. Explanations must work with touch and keyboard, not only hover or color.
- Use the same verified explanations in [guided help](guided-help.md) so a visitor can dismiss or skip the tour and still interpret the report.

## Sortable, paginated tables

- Every table list across the site has sorting and pagination, including secondary and detail-view lists. Use semantic table headers, keyboard-operable sort buttons and an announced sort direction such as `aria-sort`. Provide a stable tie-breaker and type-aware numeric/date/text ordering.
- Filter first, sort the full matching dataset, then paginate; server-side sources must apply the same order and return matching counts. Never sort only the visible page.
- Provide a labeled rows-per-page selector, current range/total and accessible page controls. Remember the last explicitly selected page size across the site; a valid shared URL wins for that view without overwriting the saved preference.
- Reset to page 1 on filter/sort/page-size changes; clamp out-of-range pages after data changes, including empty results. A single-page or empty table may disable unneeded page controls but must keep its count and page-size setting understandable.

## Theme and color identity

- Use shared tokens for background, surface, text, muted text, border, accent, focus and semantic states. Theme the logo/favicon, controls, tooltips and charts consistently when those assets are in scope.
- Persist the user's System/Light/Dark preference; System follows changes in OS appearance. Validate both theme renderings.
- Favor solid vivid colors for common categories. Assign by canonical identity, never by an index in the currently filtered or sorted list. The same category should retain its style in charts, legends, tables, themes, navigation and reload.
- The source allocated 20 bright light/dark color pairs to the largest identities in the full snapshot, then added diagonal/dot/crosshatch cues for overflow. Its rankings could change with a new snapshot. Reuse this policy only when useful: choose a visible series count the chart can support, and never rerank colors just because a filter or period changes.
- When cross-refresh identity matters, persist assignments or otherwise define a stable assignment policy. If a deliberate refresh can reassign styles, make that behavior clear. Verified aliases can share identity; do not infer renames from similar labels alone.
- Use contrasting outlines or other cues when bright marks disappear against light surfaces. Patterns, labels, isolation and exact values supplement colors; do not promise unlimited visually distinguishable categories.
- Keep Other visually neutral and inspectable. Use sequential color for intensity and labeled warning/error states rather than treating every color as a category.

## Shared scope and inspection

- Apply the reporting range consistently to relevant KPIs, charts, axes and records. Display any intentionally different scope next to that view. Reset restores the agreed starting view and makes its effect clear.
- Offer date presets appropriate to the task and custom dates when useful. Calendar arithmetic must handle month ends and leap years in the chosen timezone.
- Where a wide chronological chart must scroll on mobile, initially expose recent data when that matches the task. Preserve manual scroll position on ordinary rerenders; do not repeatedly snap the user back.
- Provide named legends and a way to isolate or inspect categories. All contributors and exact values must remain accessible when a dense chart summarizes them.
- Clicking/tapping chart data opens detail that stays open after release. Hover may supplement desktop inspection but cannot be the only path. Preserve page scrolling and pinch zoom on touch layouts.
- Detail panels wrap long names, fit the current viewport including landscape, and scroll their content while keeping essential controls reachable. Provide an explicit close action, Escape, focus management and focus return. Outside click/tap may dismiss where appropriate.

## Navigation is view state

- Back/Forward restore meaningful sections, dates, filters, sorting, pagination and inspected records. Reload restores the current view where persistence is appropriate.
- Coalesce consecutive search typing into one meaningful history step, including the first keystroke if it resets pagination. Replace automatic corrections to invalid pages so Back cannot loop through an impossible page.
- Keep navigation state separate from durable saved data. Going Back must not undo a recorded decision, re-import a snapshot or repeat a write.
- Provide a discoverable way to copy the current view, including the shareable date range, filters, sort, pagination and open detail. Test the copied URL in a fresh tab. Choose the routing format for the host and use the same validated fields for direct load, reload and Back/Forward. Follow the [URL contract](url-state-contract.md).
- Closing details removes only the entry parameter with replace navigation; never rely on Back to close a directly opened entry. After lookup completes, missing/unavailable IDs produce an accessible dismissible notice and the same safe cleanup without changing the rest of the view.
- Keep sensitive data out of URLs and enforce normal access permissions for linked entries. Local persistence supplements URLs for personal preferences such as theme, menu collapse and default page size; it does not replace shareable navigation.

## Useful optional capabilities

Suggest comparison periods, filtered exports, saved views or editable workflows only when they serve the user's decision. Exports should state scope, units and period. Editing needs explicit save/error feedback and appropriate authorization. A static or planning-only deliverable should not pretend to have working live controls.
