# Track component decisions in each dashboard's ICM

## Location and ownership

Keep one durable history per dashboard in the consuming project's approved local ICM area. Reuse the dashboard's established location. Otherwise use `icm/dashboards/<dashboard-id>/` under the project root with a stable, non-sensitive ID. Link the counts and source from the nearest project ICM route or `CONTEXT.md`. Keep both files beside that contract or in the linked dashboard folder across runs. Keep the history outside deployment assets, temporary run folders and installed skills.

The builder maintains this inventory from implementation, checks and explicit feedback. Do not add visitor analytics, collect raw prompts or copy customer data, identities or private links. Use brief sanitized observations and project-relative evidence references. Respect project storage and version-control rules. A read-only or planning request may consult the history but cannot create fictitious trials. If records cannot be saved, report the gap and the proposed update.

## Read before choosing

Read `component-counts.md` and the relevant rows of `component-history.json` before selecting or replacing a chart or control. Reuse successes under comparable conditions. Consider earlier requests and recommendations in context. A failed configuration in one view doesn't disqualify that component elsewhere.

For an existing dashboard with no history, inventory the current implementation. Start with observed placements. Record unknown outcomes as `unverified` and state the baseline date and known gaps in the dashboard contract. Never infer past requests or trial counts from the final design.

## Record actual attempts

Use a JSON array, initially `[]`. Each row represents one implemented or genuinely tried component at one logical placement. Include Fluent, third-party and custom controls and charts. Count each intentional use, including independent uses of the same component. A shared navigation rendered across routes counts once. One repeating row template counts once per authored placement. Ignore rerenders, data rows, imports, internal library parts and suggestions that were never tried.

- Use a stable `component` ID qualified by library and a `placement` ID for the view and control role. Use separate placements for separately chosen parts of a composition. IDs may use ASCII letters, digits and `@ _ . / : -`. Normalize aliases and keep IDs stable across label changes.
- Give each placement a positive integer `attempt` starting at 1. Keep the same pair on rechecks and later runs. Append the next number for a replacement, material redesign or distinct retry. Mark a retired row `inUse: false`, preserving it and its outcome. At most one attempt per placement is in use. A removed placement can have none. Restore missing attempts from evidence before recounting. If a gap cannot be resolved, flag it and keep the last valid report.
- Set `inUse` from the current implementation, independently of the result. Set `outcome` to `worked` for a verified success, `failed` for an observed failure or `unverified` when checks are missing or inconclusive. In `evidence`, give the relevant check and result, explicit feedback or pending test. For a failure, give a short `why` and a specific `next` approach to try. When the cause is unknown, describe the symptom and uncertainty and recommend a diagnostic step.
- Add `requestedChange` on the original attempt only when the user explicitly asks to change or replace it. Summarize the request and link the successor by placement and attempt when known. Multiple comments about that attempt count once. A preference change may coexist with a successful result. An agent-initiated fix alone doesn't count as a request.

For example, these synthetic attempts record a preference change and a failed retry separately.

```json
[
  {"component":"fluent/Dropdown","placement":"records/status","attempt":1,"inUse":false,"outcome":"worked","evidence":"Keyboard filtering passed.","requestedChange":"Show the selected values as removable tags. Replaced by attempt 2."},
  {"component":"fluent/TagPicker","placement":"records/status","attempt":2,"inUse":false,"outcome":"failed","evidence":"At 200% zoom the last tag was hidden.","why":"The fixed-height container clipped wrapping tags.","next":"Allow the container to grow and retest at 200%."},
  {"component":"fluent/TagPicker","placement":"records/status","attempt":3,"inUse":true,"outcome":"worked","evidence":"All tags visible and removable by keyboard at 200% zoom."}
]
```

## Recount and check

Update the source during work, including abandoned trials and feedback received after delivery. Recompute totals from the complete history on every change. With Node.js 18+ run the [counter](../scripts/component-history.mjs) from the skill root using the dashboard's actual path.

```sh
node scripts/component-history.mjs "<dashboard-ICM-folder>/component-history.json"
```

After a successful run save its Markdown output as `component-counts.md` beside the JSON. Fix invalid rows before replacing the previous counts. Where Node is unavailable, use equivalent project tooling with the same rules. Keep one count row per component, including retired ones, followed by the requests, failure reasons and recommendations by attempt. Count attempts with `inUse: true`, all attempts tried, attempts with a requested change, then each of the three outcomes. In the example, TagPicker has one in use, two tried, zero change requests, one success, one failure and zero unverified.

Check that worked + failed + unverified equals tried for every component. In-use and change requests overlap those outcomes. Reconcile active placements with source and rendered views, match requests to actual feedback, and check every failure has a useful reason and recommendation. Recounting unchanged data must reproduce the same table. Link both records at handoff and flag missing evidence. Keep the component history separate from the skill's post-run recorder.

For maintenance, run `node --test frenz-dashboard/tests/component-history.test.mjs` from the skills repository root.
