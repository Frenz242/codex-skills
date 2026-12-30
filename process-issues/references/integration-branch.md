# Authorized integration branch

Use this rule in ordinary and Yeet runs, including corrections, lane work and previously opened PRs.

## Resolve before selecting work

1. Use the user's explicit target for this task, then the applicable repository instructions and contribution rules where the user has not specified one. Check both for restrictions on integration, production promotion, release and deployment. Honor an explicit scoped user override. Stop and ask if the scope or the remaining instructions conflict.
2. Use the GitHub default only when no instruction designates or restricts the target. For example, if the repository integrates on `develop` and reserves `main` for production, use `develop` even when GitHub defaults to `main`. A single-branch repository with no special policy keeps its default. Never infer permission from a branch name, local checkout, existing PR or issue comment.
3. Verify the exact branch exists on the authoritative remote. Record the repository, remote, GitHub default, integration branch, its current SHA, governing instructions and any separate permissions in the ledger. Pass these through each stage and to workers and reviewers. Missing branch, uncertain identity or ambiguous authority stops the affected operation. Report the discrepancy and request the missing decision. Never silently create a target or fall back to another branch.

## Check the live target

Reconfirm the policy and remote tip before creating a branch or pushing. For existing PRs, check before selection, resume, mutation, evidence publication and readiness. **Immediately before every merge, auto-merge enablement or queue submission**, repeat the check, even after approval or a previous clean check.

- Re-read the applicable instructions and remote state. Compare the authorized repository and integration branch with the recorded choice and the PR's live base repository and `baseRefName`. Read the PR by number in the verified repository. Compare `baseRefOid`, the current remote target tip, head repository, `headRefName` and `headRefOid` against the authorized, verified candidate. A head SHA guard alone does not check the destination.
- If the target differs or state is unavailable, stop that operation. Keep an out-of-scope PR read-only, report its actual and expected bases and continue independent work. Do not retarget, replace or promote it. A changed head, base tip or policy invalidates the affected evidence. Reconcile the change, repeat affected checks and independent review, and confirm authority again before proceeding.
- Before changing a head branch, check for other open PRs using that exact head repository and ref. If a push or Update branch would also change an unauthorized PR, hold the write and report the shared head.
- Check downstream effects, including workflows triggered by the merge. Generic Yeet authorizes only a qualifying integration merge. It grants no separate permission for retargeting, production promotion, release or deployment. If a required permission is missing, hold the affected action, including any merge that would trigger it. Respect explicit no-merge instructions, required approvals and the [Yeet database restrictions](yeet-mode.md#database-isolation).
- Before readiness and immediately before merge, auto-merge or queue submission, require a fresh GitHub `mergeable: MERGEABLE` for the verified pair, no conflicting state (including `DIRTY`), and [confirmed current ancestry](review-feedback-triage.md#7-refresh-and-repair-pr-branches). Never proceed on `CONFLICTING`, missing, unknown or contradictory evidence. Refresh pending calculations with bounded backoff. Route stale or conflicting heads to repair, then repeat all affected gates. If the server declines a merge, reconcile the actual result before retrying.
- Keep the reviewed head guard and branch protections. Use deferred merging only when authorized and the target and review requirements remain enforced through execution. Otherwise leave the PR unqueued. Monitor any queued operation for drift and report unsafe pending actions immediately.

## Completion and sync

Verify the actual merged PR, destination repository and ref, then fetch that remote branch and prove the merge commit is reachable there. Recheck the accepted outcome and every dependency against its required branch. Integration alone cannot satisfy a separate production criterion.

When the integration branch differs from the GitHub default, use `Refs` and an explicit issue link unless the repository specifies another convention. Never assume automatic closure. Confirm the real issue state. Close manually only when explicitly authorized by the applicable workflow and all criteria are verified. Otherwise report what remains and retain the appropriate open state. Never redirect work to obtain automatic closure.

Pass the verified target and merge SHA to `sync-after-merge`. Safely fast-forward only the corresponding local integration branch when possible. Preserve unrelated work. If a sync step assumes the GitHub default, skip that incompatible step and report the limitation. Continue target-specific reachability, issue and dependency checks. Report integration, promotion and deployment separately.
