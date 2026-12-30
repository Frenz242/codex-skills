# Process Issues — publish and check review readiness

## 8. Commit, push, and open draft pull requests

After linking a PR or changing draft, review or label state, [recheck native fields](../../references/issue-board.md) on the affected issues. GitHub automation can move cards independently of labels.

For a correction or branch refresh, reuse the existing PR and verified head ref. Skip commit, push and creation steps for an already published result. Update evidence on the same draft, retain existing links and apply all readback, review and readiness checks.

1. Create logical, reviewable commits that follow repository instructions. Include only files belonging to the issue group.
2. [Recheck the target](../../references/integration-branch.md#check-the-live-target), push the feature branch without force and set its upstream.
3. Reconfirm the authorized integration branch. For new work only, open one draft per completed group with `gh pr create --draft --base <integration-branch>`. [Verify the returned base and head](../../references/integration-branch.md#check-the-live-target) immediately and before each readiness transition. Include:
   - a clear summary with the integration target and any separately gated promotion or deployment;
   - addressed issue numbers;
   - a `## Verification` section that separately records automated checks, runtime or behavioral commands, output or artifact review, and the acceptance-evidence ledger;
     For each regression test required by [section 7](../05_verify/guide.md), step 2, identify the issue or criterion, test name and path, buggy and fixed revisions, and commands. Give the observed baseline failure that demonstrates the defect, the fixed pass, and how the ordinary suite discovered and passed the test. For an exception, include its limitations, substitute evidence and approval status. Record required runtime and artifact evidence separately.
   - an **ICM impact** entry in Verification summarizing the [assessment](../05_verify/guide.md#icm-impact) for this revision, including any no-impact or not-applicable reason. Use only details safe to publish. Require current evidence and independent confirmation before readiness. Missing evidence, stale affected guidance or a failed required check blocks readiness;
   - exact failures, checks not run, criteria marked `not verified`, and runtime steps marked `not applicable` with reasons;
   - risks and limitations;
   - migration, compatibility, or security notes when safe and applicable; and
   - explicitly excluded follow-up work; and
   - a dedicated `## Human input required` section. List each decision, approval, manual test, or other human action separately; state whether it blocks implementation or merge, give the relevant options or acceptance signal, and include a recommended answer with concise rationale when one option is clearly best. Write `None` when no specific input is required beyond ordinary code review.
   - Include a dedicated `## Issues` section in every pull request body. Put one issue reference on each line, such as `Fixes #123`, `Fixes #456`, or `Refs #789`. Do not use both `Fixes` and `Refs` for the same issue. For an issue in another repository, use the fully qualified form, such as
   `Fixes owner/repository#123`.
4. Apply the [completion and sync rules](../../references/integration-branch.md#completion-and-sync) for the actual base. Use `Fixes #123` only when closing references apply and the pull request fully resolves that issue and satisfies its acceptance criteria. Use `Refs #123` for partial, exploratory, blocked, or informational work.
   When a grouped pull request completely resolves some issues but only partially addresses others, use eligible closing references only for the completed issues. Use `Refs` for every partially addressed issue and explain its incomplete acceptance criteria in the pull request body. Do not represent the entire group as completed.
5. Comment on every selected issue with the draft pull request URL. Verify closure after integration. Leave automatic closure to GitHub where applicable. In yeet mode proceed to the merge gates after the review-ready transition and applicable evidence delivery.
6. After publishing, set exactly one primary workflow state for each still-open issue based on the work that remains:
   - retain `agent:in-progress` only while the agent is still actively investigating, implementing, testing, or correcting the work;
   - replace `agent:in-progress` with `agent:needs-review` when the pull request is marked ready for review on GitHub and human or coding-agent review, approval, testing, or another human action remains; identify the ready pull request and exact action;
   - replace `agent:needs-review` with `agent:waiting-on-merge` only after required review and human actions are complete and the sole remaining dependency is approved work reaching the integration branch; identify the pull request, branch, or dependency being awaited;
   - replace `agent:in-progress` with `agent:waiting-on-merge` only when repository policy requires no review or all required review already occurred before publication and only completed work reaching the integration branch remains; or
   - replace `agent:in-progress` with `agent:blocked` when work cannot continue because another unresolved prerequisite.

If implementation or required verification is incomplete and the agent is continuing to work, retain `agent:in-progress` and do not misrepresent the group as complete. If work cannot continue, use `agent:blocked`, not `agent:waiting-on-merge`. Either keep incomplete work unpublished and report why, or open a clearly scoped draft using `Refs` only when doing so is useful and consistent with repository policy.

If implementation is abandoned after `agent:in-progress` was applied:

1. Comment on each affected issue with the reason work stopped.
2. Remove `agent:in-progress`.
3. Apply `agent:ready` when unfinished work remains actionable and unblocked, `agent:blocked` for an unresolved prerequisite, or `agent:needs-review` when completed agent work requires a specific human action. Add supplemental `needs:decision` only when a decision is actually required.
4. Leave the branch in place only when it contains useful, recoverable work.
5. Record the branch and its disposition in the final report.

Do not leave an issue marked `agent:in-progress` after active agent work stops. An open issue, branch, or pull request alone is not evidence of active work.

### Publish review-ready pull requests

Recheck the [live target and mergeability](../../references/integration-branch.md#check-the-live-target) before readiness, at handoff and before any merge request. Route drift or conflicts through [branch repair](../../references/review-feedback-triage.md#7-refresh-and-repair-pr-branches) and repeat verification on the resulting pair. Continue checking feedback on existing ready PRs.

1. Before marking the PR ready, snapshot the head SHA, PR conversation comments, submitted review bodies, inline review threads with all replies, and linked-issue comments. Paginate each source. Use stable IDs, edit timestamps or content fingerprints, and thread resolution state to detect changes. Triage existing actionable feedback too.
2. Once ready, check the configured code review for the current head immediately. In an ordinary run, proceed without waiting or polling if GitHub shows the review queued or running. If review is unconfigured, status is unavailable, or no request is visible, report what GitHub shows. Green CI and a result on an older commit cannot establish completion.

   At handoff, re-read the head, review status and all feedback sources. Apply the feedback workflow to new, edited or unresolved items before reporting. If the review is still queued or running, report the observed status with the PR link and leave the PR ready and its issue in `agent:needs-review` when no other blocker exists. Continue other eligible work. In Yeet mode continue monitoring the current head through the merge gates in [Yeet Mode](../../references/yeet-mode.md#review-and-merge).
3. Treat a comment as important when, after verifying its claim against the repository, it identifies an in-scope correctness, security, privacy, data-integrity, compatibility, or material regression; an unmet acceptance criterion; a failure of required verification; or another defect that should block review or merge. Style preferences, unsupported claims, duplicates, questions already answered, and out-of-scope requests are not important unless investigation establishes one of those impacts.
4. Process every new or edited comment through the [feedback workflow](../05_verify/guide.md#process-issue-and-pull-request-feedback) and record its disposition. If an important finding is confirmed, run `gh pr ready --undo <number>`, verify the pull request is draft, move linked issues back to `agent:in-progress`, implement the smallest complete fix, add or update regression coverage where appropriate, run the required verification, push the fix, and reply with the disposition and evidence. Resolve pull request threads only under the [feedback rules](../05_verify/guide.md#process-issue-and-pull-request-feedback); issue comments themselves remain unresolvable.
5. Mark the pull request ready again only after all confirmed important findings are fixed and verified and no blocking feedback remains. Snapshot the corrected head and repeat the immediate review and feedback check.
6. If an important finding cannot be fixed within the authorized scope, requires a human decision, or cannot be verified, keep the pull request draft and use `agent:blocked`, `needs:decision`, or the other applicable state. Report the exact comment, impact, and required next action instead of declaring the pull request ready.

Check readiness initially and once after each correction that returns the PR to ready, including the last pass allowed by the [shared correction limit](../../references/review-feedback-triage.md#6-correction-passes-and-review-polling). If important findings remain, preserve the accurate PR and issue states and report the remaining work.

When implementation is complete, the change is coherent and reviewable, acceptance evidence is recorded, and every required verification step has passed:

1. Run `gh pr ready <number>`.
2. Verify with `gh pr view <number> --json isDraft` that `isDraft` is `false`.
3. Move linked issues to `agent:needs-review` while human or coding-agent review, approval, testing, or another human action remains. Identify the ready pull request and each exact action.
4. Move an issue from `agent:needs-review` to `agent:waiting-on-merge` only after required reviews and human actions are complete and the sole remaining dependency is approved work reaching the integration branch.

This review-ready transition takes precedence over the generic post-publication state rules above. A pull request must be marked ready on GitHub before reporting it ready, asking for review, or moving linked issues to `agent:needs-review`. Keep it as a draft while agent implementation, correction, or required verification remains. If unresolved human input prevents the change from becoming reviewable, document it in `## Human input required`, apply the appropriate issue state and `needs:decision` when applicable, and do not mark the pull request ready prematurely.

Only verification explicitly classified as optional or `not applicable` may be disclosed without blocking review readiness. Any failed, blocked, or incomplete required verification keeps the pull request in draft and the linked issue in `agent:in-progress` while the agent can continue, or `agent:blocked` when it cannot.

### Publish opted-in review evidence

During yeet runs, publish [PR Hub progress updates](../../references/yeet-mode.md#keep-the-pr-review-hub-current) from the first draft through disposition. The timing below governs final evidence and review readiness.

If recording failed, [publish the verified screenshots](../../references/review-capture.md#screenshot-only-delivery) with the limitation and verify the receipt. Keep the UI demonstration `not verified` and enforce any required video, functional and human checks independently.

When a PR needs an owner test or confirmation, put the instructions in the PR
Review Hub as an [inline owner runbook](../../references/review-site-publication.md#write-the-owner-runbook).
Verify the copy controls and direct source, scenario and reporting links on the
private entry before linking to it from GitHub.

Follow [review Site publication](../../references/review-site-publication.md#publish-and-retain-a-receipt). When delivery is optional, publish after a ready feedback check with no known blockers. When required acceptance includes hosted evidence, publish and verify it while draft before entering that ready transition. Refresh GitHub head/status after the check; changed or unavailable heads make evidence stale or unknown. Use the retained finalized bundle for publish-only retries. Publication never resets the correction budget, expands ownership/scope, or authorizes merging. Keep code readiness and delivery results separate; missing required evidence follows the existing blocking rules.
