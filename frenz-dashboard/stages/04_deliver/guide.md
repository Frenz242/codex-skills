# Frenz-Dashboard — build and validate the dashboard

## Build and deliver

Use the existing project's stack and conventions when present. For a new dashboard, choose the simplest suitable delivery format within the user's request. Use available dashboard/data, website, or visualization workflows when their capabilities fit; inspect their instructions when applying them. Do not assume a particular plugin, chart library or hosting service is installed. The source dashboard's library and hosting choices are not requirements.

Keep data processing, previews and working files in local non-synced project storage. Use synthetic fixtures for committed examples and tests. Do not embed customer data, credentials, operational exports or source-dashboard records in the reusable skill or generated repository. Creating this design does not authorize public hosting, external sharing, source-data edits or sending messages.

Before handoff, validate the implemented behaviors that matter:

- Reconcile KPI/chart/table totals under the same filters and period; verify aggregation and date boundaries. Verify missing-data behavior, empty and single-value cases, long labels, and dense categories relevant to the dataset.
- Inspect light and dark renderings at desktop and narrow mobile widths. Check readable text and marks, keyboard focus, reduced-motion preferences, touch scrolling and persistent details. Aim for at least 4.5:1 normal text contrast and 3:1 meaningful non-text controls/marks; color alone must not convey meaning.
- Exercise filtering, reset, detail dismissal, Back/Forward and reload. If mutations exist, verify that navigation neither undoes nor replays them.
- Exercise the [navigation checks](../../references/ux-patterns.md#verify-navigation) and [guided help checks](../../references/guided-help.md#verify-guided-help). Record the affected views, states exercised, results and any unavailable checks at handoff.
- Verify every table list sorts before pagination, has page-size controls, remembers explicit choices, honors shared URL values and clamps invalid pages after filtering. Check contextual explanations and accessible notice dismissal.
- Test copied URLs in a fresh tab, malformed query values, direct-entry closing, missing IDs and history restoration. Exercise the URL contract against the site's routing mode on a host with the same direct-load behavior as production.
- Run applicable documented validation commands. Visually inspect actual rendered output when building a dashboard, not just source code. Report unavailable checks and limitations accurately; viewport emulation is not a physical-device test.

Deliver the dashboard and summarize the selected palette, charts and material validation results. When the current request is only a design or plan, deliver that artifact without silently expanding into implementation or deployment.
