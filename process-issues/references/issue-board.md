# Native GitHub issue fields

Labels control eligibility, ownership and workflow. Mirror them one way to issue Status and Type. Keep all labels, including priority, type and safeguards. Never infer permission, change labels, assign people, edit Projects or close/reopen an issue to place a card. Respect explicit repository overrides and narrower write boundaries.

| Label | Native field | Value |
| --- | --- | --- |
| `agent:ready` | Status | Todo |
| `agent:in-progress` | Status | In progress |
| `agent:needs-review` or `agent:waiting-on-merge` | Status | In review |
| `agent:blocked` | Status | Backlog |
| `type:bug` | Type | Bug |
| `type:enhancement` | Type | Feature |
| `type:maintenance` or `type:documentation` | Type | Task |

Without a primary label, default only an unset Status to Backlog. Preserve existing manual stages. Without a type label, keep Type unchanged. Preserve Draft status and custom values outside the mapping. Report ambiguous or unknown labels and skip that field. Let GitHub set Done on completed closure and preserve other closing reasons.

## Run and verify

Use [issue_board.py](../scripts/issue_board.py) from the trusted skill bundle with Python 3 and authenticated `gh`. Resolve the script relative to this reference, including from a managed installation. Substitute the verified repository and check the active GitHub host. Omit `--apply` for a read-only preview.

- **Process Issues** — on every ordinary and Yeet run, after intake and before selection, reconcile **every open issue**, including blocked, unlabelled and unselected issues. The implementation budget does not limit metadata. Use `python -B SCRIPT --repo OWNER/REPO --all-open --apply`. For explicit write restrictions, parallel lanes or repository-specific mappings, restrict writes to authorized issues and compatible fields. Record deferred coverage. Never broaden the implementation scope.
- **Transitions** — immediately after creation, workflow/type label changes and linked PR transitions, run `python -B SCRIPT --repo OWNER/REPO --issues 12 34 --apply` with the actual affected numbers. Include follow-ups, claims, review, corrections and early stops.
- **Sync After Merge** — use only the targeted command after verifying the merge and affected dispositions, even if a label already matched. Do not claim work. Resolve the bundled sibling from this reference's path.
- **Handoff** — rerun the same authorized scope without `--apply`. Recheck drift against fresh labels, correct authorized discrepancies and verify again. Record scope, totals, before/after changes and gaps. A failed inventory, nonzero exit, skipped field, ignored write or residual mismatch is incomplete for that scope. Continue normal label work. Retry outstanding gaps on the next run.

If the helper is unavailable or the project needs different mappings, use `gh api` with the same safeguards. Discover `repos/OWNER/REPO/planning-statuses` and `issue-types` independently. Paginate open issues before writing, exclude PRs and compare `status.name` and `type.name`. Immediately re-read each candidate, skip moved or closed items, then PATCH only differing supported `status` and `type` names on the issue endpoint. Read back fields, state and labels. Do not race a known close or overwrite concurrent changes. Stop on rate limits and reconcile uncertain responses before retrying. Never create missing definitions or assume a successful response applied a field.
