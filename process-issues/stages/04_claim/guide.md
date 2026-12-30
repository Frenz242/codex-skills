# Process Issues — group and claim work

## 5. Form coherent issue groups

For an explicitly assigned parallel work lane, consider only its listed issues and process them in the stated order. A later issue may begin only after its earlier hard prerequisites satisfy the repository's merge policy. Do not add an issue from another lane merely because it is related or convenient. The normal grouping and reviewability rules still apply; lane membership does not require one branch or pull request when separate review units are safer.

Group issues only when all of the following are true:

- they affect the same subsystem;
- they share a root cause or test surface;
- together they form one coherent, reviewable change;
- every issue's acceptance criteria can still be independently verified;
- the combined change can reasonably be reviewed and reverted as one unit;
- resolving one issue does not require leaving another issue partially complete; and
- the combined scope remains reasonably sized for one pull request.
Never group an issue labeled `no-batch`. A group must fit within both the free concurrent issue slots and the remaining authorized issue count. Keep security-sensitive work, breaking changes, migrations, destructive operations, and other high-risk work in separate single-purpose branches. When in doubt, use one issue per branch.

Do not group issues merely because each one is small.

As a reviewability guideline, split a group when the expected handwritten diff exceeds approximately 800 lines or spans several unrelated directories.
Generated files, lock files, and mechanical snapshot changes do not count toward this guideline, but their effects must still be reviewed.

The primary maintainer owns one ledger across workers, branches and PRs. Count each distinct issue when first admitted for substantive work, including corrections to existing PRs and urgent follow-ups. Resuming the same issue counts once. An authorized correction to an unlinked PR uses one slot under its PR number. Reconcile it with its issue if identified later. Inventory, TODO import and read-only triage do not consume slots. In ordinary mode, obtain the user's explicit confirmation of the larger scope before admitting issue seven. A retry, new wave or urgent finding never resets the count.

Reserve slots before dispatch. Two issues sharing a PR use two slots. Assign each independent group one writer and an isolated worktree. Serialize overlapping edits and dependencies. Refill free slots as work finishes or reaches a documented external handoff. In yeet mode keep actively reviewed or merge-bound issues in their slots through disposition. Share the deadline and assigned scope with workers. The primary maintainer coordinates claims, publication and merges.

## 6. Create branches and claim work

For an authorized existing PR, recheck capacity, hard prerequisites, scope, ownership and the [live target](../../references/integration-branch.md#check-the-live-target). Verify the existing PR and exact head, then resume in isolation without creating another branch or PR. Apply steps 5–6 when active work begins, using the confirmed existing branch and reusing any current claim. For [branch repair](../../references/review-feedback-triage.md#7-refresh-and-repair-pr-branches) carry both pinned IDs through verification and publication.

For new branches follow all steps below.

1. Fetch without overwriting local work. Recheck the recorded policy and start from the current tip of the authorized remote integration branch. Follow repository branch-naming instructions. Otherwise, choose the prefix from the primary issue type:

   - `fix/` for defects
   - `feat/` for enhancements
   - `docs/` for documentation
   - `chore/` for maintenance

   Include the issue number or grouped issue numbers and a concise slug, such as `fix/issues-123-456-mfa-array-output`.
2. Recheck immediately before branch creation that no branch or open pull request now addresses the selected issues.
3. Recheck every hard prerequisite immediately before branch creation and verify that required changes are reachable from the remote integration branch and any separately required destination. If a prerequisite is still unresolved, apply `agent:blocked`, identify the blocker, and stop that issue without crossing into the prerequisite's scope.
4. Create one branch for the group, using a separate worktree when needed to isolate unrelated local changes.
5. Only after the branch is verified and active work begins, remove obsolete primary states and apply `agent:in-progress` on each selected issue.
6. [Mirror the claim](../../references/issue-board.md) and comment on each selected issue with the exact branch name and the grouped issue numbers. Do not claim implementation is complete.

If branch creation fails or active work has not begun, do not apply `agent:in-progress`.
