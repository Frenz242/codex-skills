# Process Issues — select eligible issues and review work

## 4. Retrieve, normalize, and triage issues

Before selecting work, including when the inbox or ready queue is empty, [reconcile native issue fields](../../references/issue-board.md) across all open issues. Repeat for each corrected issue after triage. The sweep consumes no implementation slots.

Retrieve all open issues carrying a primary `agent:*` workflow-state label, with enough pagination to avoid silently ignoring results. Inspect each `agent:ready` candidate and any issue whose current state may be stale. Review the body, labels, comments, dependencies, linked work, acceptance criteria, branches, pull requests, checks, reviews, and recent repository history.

Audit `agent:in-progress` issues without blindly migrating them. If the issue history clearly shows that active agent work has stopped and all agent implementation and verification are complete, remove `agent:in-progress` and apply:

- `agent:waiting-on-merge` when only a completed PR, shared branch, prerequisite implementation, or related completed change must reach the integration branch; identify that PR or dependency in a comment when it is not already clear;
- `agent:needs-review` when explicit human review, approval, testing, or another human action is required;
- `agent:blocked` when work cannot continue for another unresolved prerequisite; or
- `agent:ready` when unfinished work remains actionable and no agent is currently working; or
- no primary workflow label when the issue is verified complete and closed according to repository convention.

Leave `agent:in-progress` unchanged when evidence shows active investigation, implementation, testing, or other agent work. If the evidence is ambiguous, do not guess; record the uncertain state in the report.

Before selecting an issue, determine whether it is:

- blocked by an external dependency;
- unclear or missing a material product, security, migration, or compatibility decision;
- a duplicate of another issue;
- already addressed by a local/remote branch, commit, or open pull request;
- security-sensitive or likely to expose vulnerability details;
- a breaking change, migration, destructive change, or other high-risk work;
- labeled `no-agent`.

Search before starting work. Inspect branch names, commit messages, and open pull request titles, bodies, closing references, head branches, and linked issues. Use `gh pr list`, `gh pr view`, `gh search prs`, Git history, and `gh api graphql` when necessary. If existing work already addresses an issue, do not create a competing branch or pull request; record and link the existing work in the report.

Inventory all in-scope PRs, including drafts. [Check each target](../../references/integration-branch.md#check-the-live-target) before selection. Keep a mismatched PR read-only. Never resume, update or ready it, including on a budget retry. Continue eligible work on the integration branch. If the same issue has only an off-target PR, flag the conflict for a decision and avoid competing work.

When an existing open pull request on the authorized base already addresses an `agent:ready` issue:

- Do not create competing work.
- Verify that the issue is actually referenced by the pull request.
- Comment on the issue with the existing pull request when the relationship is not already visible.
- Determine whether agent work is active, complete, blocked, or awaiting a human action; do not use the pull request's open state alone.
- Preserve the [entry exceptions](../../SKILL.md#non-negotiable-safeguards) for unclaimed repairs and budget-deferred drafts. Otherwise replace `agent:ready` and every obsolete primary state with exactly one of:
  - `agent:in-progress` while an agent is still actively working;
  - `agent:waiting-on-merge` when agent work is complete and only completed work reaching the integration branch remains;
  - `agent:needs-review` when completed agent work requires explicit human review or action; or
  - `agent:blocked` when another unresolved prerequisite prevents progress.
- Before making an agent-authored draft ready, follow the [readiness checks](../06_publish/guide.md#publish-review-ready-pull-requests), including head refresh and independent review. Do not change another author's draft state without explicit authorization.
- Do not edit another author's branch or pull request unless the user explicitly requests it.

Apply these dispositions:

- Skip every `no-agent` issue.
- Skip issues already labeled `security-review` or `breaking-change` unless the user explicitly identifies and authorizes that issue during the current invocation.
- Treat issues labeled `agent:blocked`, `agent:waiting-on-merge`, or `agent:needs-review` as ineligible until their dependency is resolved and the primary state is reevaluated.
- Apply `agent:blocked` when missing information, an unresolved design decision, an external dependency, a failed prerequisite, or another issue still requiring implementation prevents work; remove other primary states and do not start a branch.
- Apply supplemental `needs:decision` when human clarification, authorization, disclosure handling, or a material product/technical choice is required. Use primary `agent:blocked` when that decision prevents work, or `agent:needs-review` when agent work is already complete and the requested decision/action is the remaining step. Do not guess.
- Apply `agent:ready` only when the issue is actionable, unblocked, sufficiently specified, and not already being worked.
- Resolve every recorded hard dependency before selecting an issue. Inspect GitHub native dependencies, sub-issues, `Blocked by`/`Blocks` sections, checklists, linked pull requests, comments, and project fields. Verify that each required implementation has reached the integration branch and any additional destination required by that dependency; a closed issue, closed pull request, or completed branch alone is insufficient. If any hard prerequisite remains, replace stale `agent:ready` with `agent:blocked`, record the exact blocker, and do not start implementation.
- For a duplicate, comment with the canonical issue when useful, do not implement it twice, and do not close it unless the user explicitly authorizes that action.
- Apply `security-review` or `breaking-change` when warranted. A generic `$process-issues` invocation may triage these issues but must not create a branch or modify code for them. Implement one only when the user explicitly identifies the issue and authorizes that category of work. Do not reveal sensitive details in public comments, commits, or pull requests. When safe handling or authorization is unclear, apply primary `agent:blocked` plus supplemental `needs:decision` unless agent work is already complete and a specific human action makes `agent:needs-review` accurate.

### Inventory open pull requests before selecting new issue groups

After issue-state reconciliation and before spending the ordinary implementation budget, inventory review work on open pull requests. For an unrestricted invocation, enumerate every open pull request in the verified repository, including drafts and pull requests that are not linked to an `agent:ready` issue. For an explicit issue list, pull-request list, or parallel lane, inspect only associated pull requests; report relevant findings outside that boundary without claiming or implementing them.

Separate permission to read from permission to mutate. Capture each pull request's actual head and base repositories, refs, and SHAs; ownership and active-work evidence; checks and review state; conversation comments; submitted reviews; linked-issue comments; and nested review threads with every thread comment. Paginate both threads and their comments. Use GitHub's `isResolved` state, and investigate outdated unresolved threads against current code. An API failure, incomplete page, or unknown permission is incomplete inspection, not evidence of no findings. Refresh relevant state before every mutation and before final handoff.

Use [review feedback triage](../../references/review-feedback-triage.md) for inventory, classification, corrections and follow-ups. Include [branch refresh and conflict repair](../../references/review-feedback-triage.md#7-refresh-and-repair-pr-branches) even without review findings or new ready issues. Finish inventory before ordinary group selection. A same-account author alone cannot establish ownership.

When a stale or conflicting head reopens authorized work, reevaluate obsolete review or merge waits. Preserve unrelated blockers and active claims. Keep actionable unclaimed repairs eligible like deferred corrections, reserve capacity under [claim rules](../04_claim/guide.md) and resume only on the existing PR branch. Set active state only when work begins.
