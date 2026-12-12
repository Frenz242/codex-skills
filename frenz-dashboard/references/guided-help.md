# Guided help

## Introduce the report

On first entry to the landing view or a key report, offer a short, dismissible introduction tailored to the audience's decision. Point out the most important trend or exception, the period and data coverage, and where to inspect the evidence. Derive any observation from the current selection. If the view is empty or the source omits a period, explain what is available.

Track introductions shown by stable view ID for the visit, including direct entry, Back/Forward and reload. Dismiss or Skip suppresses the introduction for the rest of that visit. Give “Don’t show introductions again” its own site-scoped, persistent setting. Help can replay the current introduction and start its tour even after opt-out. Replay leaves the opt-out intact. If storage is unavailable, honor choices for as long as the page can retain them.

Keep the labeled Help launcher reachable on large and small screens, clear of filters, table actions and the navigation toggle. When it floats, offer a keyboard-operable way to dock it at its original position in the document and to float it again. Preserve focus when docking. Limit any gentle attention cue to the first three page visits of the browsing session. Count a page or distinct view entry once, regardless of rerenders or tour steps. Suppress motion for reduced-motion users and omit the cue when the session count cannot be established.

## Tour each distinct view

Inventory the pages, tabs and materially different report views, including views that share a URL. Give each an on-demand arrow-guided tour from Help, including direct entry to that view. Share stops where their targets and meanings match. Resolve each stop from a stable identifier in the currently rendered view. Wait for data-dependent targets to settle. If a filter, missing source or permission removes a target, skip it or point to a visible empty-state or coverage explanation. If no stops apply, explain why and leave Help usable.

Write the stops in the same plain language as the adjacent callouts. For each important chart, metric, filter or evidence link, check the wording against the visible labels, source fields and actual aggregation or query. Tell visitors what they see, where the values come from, how they are counted, grouped or calculated, which dates and filters apply, and how to inspect supporting records. State the gaps or assumptions that change interpretation. Adapt the explanation to the document's own coverage.

For example, suppose a synthetic weekly report counts distinct inspected items and only some records include a reason. A stop beside the count might say “Each item counts once in the selected week, even if it was inspected twice. Open the item list to see which records contributed.” Beside a reason breakdown, explain that items without a recorded reason are missing from that breakdown if that is how the view groups its data. With no matching inspections, point to the date or filter summary and describe the empty selection.

Place the callout and its arrow together after the target is visible. Scroll only as far as needed. Reposition on scroll, resize, zoom and menu changes so the arrow still points to the target and the panel leaves the target and essential controls visible. For a target inside closed navigation, guide the visitor through the visible Menu control or temporarily reveal it and restore the prior state on exit. Re-evaluate the active stop when its target disappears.

Provide labeled Back, Next, Finish and Close or Skip controls as appropriate, a step position and Escape dismissal. Move focus into the tour on entry, announce step changes, and return focus to its launcher on exit or a logical control if the view changed. Keep controls reachable with touch and keyboard at narrow widths. Under reduced motion, use immediate positioning and scrolling.

## Verify guided help

Update the guide, target identifiers and callouts in the same change as their routes, controls, sources, calculations or filter semantics. Compare the guide inventory with the actual routes, tabs and report variants.

- Enter each distinct view directly and through navigation. Exercise first entry, dismissal, revisit, reload, opt-out across sessions, and manual replay with the opt-out still set. Check the attention cue through at least the fourth page visit, including rerenders within a visit.
- Run the tours against representative synthetic populated, filtered and empty states, including a document with narrower coverage and a delayed or absent target. Inspect each arrow against the actual rendered target. Trace the copy and evidence links back to the current selection and data model.
- At desktop and narrow widths, with the rail, expanded sidebar and mobile menu as applicable, exercise launcher docking, keyboard step navigation, Escape, focus return, reopening and reduced motion. Check panel placement after scrolling or resizing.
- At handoff, name the affected views and tested states, summarize the observed results and identify unexercised checks and their limitations.
