# Sync After Merge — reconcile issue state

## 4. Reconcile issue workflow state

Use repository conventions first. If an available `process-issues` skill or equivalent repository instructions define label and status meanings, apply those conventions only for triage and issue metadata; do not enter its implementation workflow. Do not invent a competing issue format or create a new label taxonomy merely for this sync.

Under `process-issues` conventions, use at most one primary workflow state unless repository policy explicitly requires otherwise. An open issue already participating in the agent workflow should have exactly one primary state when its disposition is verified; ordinary or insufficiently specified issues may have none.

- `agent:ready`: actionable and available for an agent to begin work;
- `agent:in-progress`: an agent is actively investigating, implementing, testing, or otherwise working;
- `agent:waiting-on-merge`: agent work is complete and a completed PR, shared branch, prerequisite implementation, or related change must reach the default branch;
- `agent:blocked`: work cannot continue because of another unresolved prerequisite; and
- `agent:needs-review`: agent work is complete and an explicit human review, approval, testing, or action gate beyond the normal merge of completed work is required.

Treat `needs:decision` and type, priority, risk, or batching labels as supplemental metadata, not primary workflow states. Before each mutation, re-read the current issue to avoid overwriting concurrent changes. Never add or change an issue to `agent:in-progress` during this workflow; synchronization does not begin implementation.

### Reconcile `agent:waiting-on-merge`

Inspect every open issue labeled `agent:waiting-on-merge`. Identify the exact PR, shared implementation, branch, or prerequisite it awaits, and verify whether that completed work has reached the repository's default branch. A closed PR or branch name alone is insufficient; verify the merge target and default-branch reachability.

If the dependency has not reached the default branch, retain `agent:waiting-on-merge` only when agent work for the issue is complete and the remaining wait is specifically for completed work to merge. Correct or add the dependency reference when needed.

If the dependency has reached the default branch, remove `agent:waiting-on-merge` and choose the verified outcome:

- close the issue only when the merged work fully satisfies it under explicit closing references, acceptance criteria, or repository convention;
- add `agent:ready` when additional agent implementation remains and the issue is now actionable;
- retain or reapply `agent:waiting-on-merge` when another completed PR or prerequisite implementation still must reach the default branch, and identify that dependency;
- apply `agent:blocked` when another unresolved prerequisite remains, such as missing information, an unresolved decision, failed prerequisite, external dependency, or work another issue still requires; or
- apply `agent:needs-review` when agent work is complete but a specific human review, approval, test, or action remains.

### Reevaluate `agent:blocked`

Inspect `agent:blocked` issues whose blockers may have been affected by the verified merges. When a merge removes the last blocker, remove `agent:blocked` and either close the issue if the merged work completed it or add `agent:ready` when actionable implementation remains. If a completed change still has not reached the default branch, use `agent:waiting-on-merge`. If any non-merge blocker remains, retain `agent:blocked` and ensure the issue identifies only the current blockers.

For each affected dependency chain, verify default-branch reachability one edge at a time. For example, after foundation `#30` reaches the default branch, reevaluate every issue it directly or indirectly unblocks; mark `#31` or `#32` ready only when each issue has no remaining hard blocker. Do not treat a soft ordering relationship as a blocker, and do not mark a downstream issue ready merely because one upstream dependency merged.

Remove supplemental `needs:decision` only when the merge or subsequent history supplied that exact decision and no other decision remains.

### Reevaluate `agent:needs-review`

Retain `agent:needs-review` while the explicit human action remains outstanding. When GitHub history verifies that the action occurred, remove it and choose the accurate next state: close if complete, `agent:ready` if more agent work is actionable, `agent:waiting-on-merge` if completed work now only awaits default-branch integration, or `agent:blocked` if another prerequisite remains.

### Correct stale `agent:in-progress`

Do not blindly migrate every `agent:in-progress` issue. Verify from issue and PR history, commits, checks, comments, and recent activity that active agent work has actually stopped.

When implementation and verification are complete and the issue is only waiting for related completed work to reach the default branch, remove `agent:in-progress` and add `agent:waiting-on-merge`, identifying the dependency when possible. If work is complete but explicit human action is required, use `agent:needs-review`. If active work stopped because of another prerequisite, use `agent:blocked`. If more work is actionable but no agent is currently working, use `agent:ready`. Preserve `agent:in-progress` when evidence shows active work; this skill may recognize active work but must never assign that state.

### Update issue content and completion state

When a transition resolves or changes dependencies:

- remove or update obsolete blocker/dependency text, native dependency links, and checklists while preserving the issue template and unrelated content;
- replace obsolete primary workflow labels rather than accumulating multiple `agent:*` states;
- update established project/status fields when required;
- add a concise factual comment only when repository convention or audit clarity calls for it; and
- do not mark an issue ready merely because it remains open or because an open PR references it.

Respect issues GitHub already closed. If an issue remains open, close it only when an explicit closing reference, accepted checklist/criteria, or unambiguous repository convention establishes that merged work completed it. Otherwise leave it open and report the relationship without claiming completion. Remove stale active workflow labels from a closed issue when repository conventions treat these labels as live states.

### Mutation discipline

After resolving labels and dependencies, follow [native issue fields](../../../process-issues/references/issue-board.md) in targeted mode for all affected open issues, including unchanged labels. Use the bundled sibling helper. Never start a repository-wide sweep from this skill. Read back closed dispositions without assigning an open status.

- Make the smallest necessary body, label, dependency, status, or comment change.
- Avoid no-op edits and avoid rewriting an entire body when a narrow edit is possible.
- Preserve repository-customized label colors/descriptions; do not update existing label definitions.
- Verify each issue after mutation and record the exact before/after metadata in the ledger.
- Re-query open issues and pull requests after reconciliation so the final ready, waiting, review, and blocked lists reflect current state.

## Optional review-evidence cleanup

When the repository uses the private review-evidence integration and its separate
cleanup policy is enabled, run [merged-PR evidence cleanup](../../../process-issues/references/review-cleanup.md)
after reconciliation. Use the shared script with fresh GitHub merge checks and
native Site metadata; it deletes all hosted revisions and registered local
evidence, preserves small retry receipts, and sweeps aged orphan uploads.
Missing/disabled configuration changes nothing. This maintenance does not start
implementation or authorize merging. Report pending cleanup separately from
successful Git/issue synchronization.
