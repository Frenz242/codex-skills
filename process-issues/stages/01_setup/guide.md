# Process Issues — verify the repository and workflow

## 1. Establish repository context

1. Locate and read every applicable `AGENTS.md`, starting at the working directory and repository root and including any more-specific file governing a path before editing that path. Read relevant repository documentation, contribution guidance, pull request templates, issue templates, build files, and documented verification commands.
2. Run `git rev-parse --show-toplevel`. If it fails, stop and report that the current folder is not inside a Git repository.
3. Run `gh --version`, `gh auth status`, and `gh api user --jq .login`. Distinguish a missing CLI, authentication failure, network/sandbox restriction, approval requirement, repository permission problem, and bad remote. Do not claim the user is logged out when both authentication checks succeed.
4. Identify the GitHub repository and default branch with `gh repo view --json nameWithOwner,defaultBranchRef` and corroborate the repository against `git remote -v`. Stop on a material mismatch. [Resolve the authorized integration branch](../../references/integration-branch.md) before selecting work.
5. Inspect `git status --short --branch`, local and remote branches, and configured worktrees. Preserve unrelated local work. If the current worktree is dirty, prefer a separate worktree based on the verified remote integration branch; do not switch branches in or modify the dirty worktree. If isolation is not safe or possible, stop and report the conflict.

When the user supplies a `plan-parallel-work` lane, treat its exact issue list and order as the implementation boundary. Verify the lane against live GitHub state rather than trusting stale prompt text. Other Codex threads may own the other lanes.

Before selecting work, run the [review-hub decision preflight](../../references/review-site-onboarding.md) for every repository, including existing projects and new repositories. If no explicit decision exists, ask once whether to opt in or out and persist the answer for that repository across worktrees. Missing configuration is **undecided**, not an opt-out; silence is not consent. Continue independent work while awaiting an answer, but do not configure, capture for, or publish to the hub without opt-in. Honor scoped workflow opt-outs and existing explicit decisions.

For opted-in repositories, follow [review Site publication](../../references/review-site-publication.md) for setup, capture, bundle validation and delivery. Missing setup retains the opt-in and must be reported; a branch preview or screenshots alone do not substitute for a requested hub entry and video. Do not infer authorization from a local bundle or an existing hub. Run [merged-PR evidence cleanup](../../references/review-cleanup.md) only when its separate retention-policy opt-in is enabled.

## 2. Ensure the standard labels

Check [native Status and Type support](../../references/issue-board.md) alongside the label inventory. Use the helper's discovery during the initial sweep. A missing field does not block label processing.

List existing labels before creating anything. Create only missing labels; do not overwrite repository-customized colors or descriptions.

| Label | Default color | Purpose |
|---|---:|---|
| `agent:ready` | `0E8A16` | Actionable and available for an agent to begin work |
| `agent:in-progress` | `1D76DB` | An agent is actively investigating, implementing, or testing |
| `agent:waiting-on-merge` | `FBCA04` | Agent work is complete and waiting for completed work to reach the integration branch |
| `agent:blocked` | `B60205` | Work cannot continue because of an unresolved prerequisite other than a normal merge wait |
| `agent:needs-review` | `D93F0B` | Agent work is complete and explicit human review, approval, testing, or action is required |
| `needs:decision` | `D93F0B` | Human judgment or authorization is required |
| `no-batch` | `5319E7` | Must be handled alone |
| `no-agent` | `6A737D` | Must not be implemented by the agent |
| `security-review` | `D73A4A` | Security-sensitive review is required |
| `breaking-change` | `B60205` | Contains a compatibility-breaking change |
| `type:bug` | `D73A4A` | Defect correction |
| `type:enhancement` | `A2EEEF` | Product improvement |
| `type:maintenance` | `C5DEF5` | Maintenance work |
| `type:documentation` | `0075CA` | Documentation work |
| `priority:high` | `B60205` | High priority |
| `priority:normal` | `FBCA04` | Normal priority |
| `priority:low` | `C2E0C6` | Low priority |

Use `gh label list` and `gh label create` with a description. Do not use a force/update option for labels that already exist.

Treat the five `agent:*` labels above as mutually exclusive primary workflow states unless repository policy says otherwise. Keep `needs:decision`, type, priority, risk, and batching labels as supplemental metadata; for example, an unresolved product decision normally means primary state `agent:blocked` plus supplemental `needs:decision`.

Use this lifecycle:

```text
agent:ready -> agent:in-progress -> closed
                                  -> agent:waiting-on-merge
                                  -> agent:needs-review
                                  -> agent:blocked

agent:waiting-on-merge -> closed | agent:ready | agent:blocked | agent:needs-review
agent:blocked          -> closed | agent:ready | agent:waiting-on-merge | agent:needs-review
agent:needs-review     -> closed | agent:ready | agent:waiting-on-merge | agent:blocked
```

Do not equate an open issue or pull request with active work. Use `agent:needs-review` whenever a review-ready pull request still needs human or coding-agent review, approval, testing, or another human action. Use `agent:waiting-on-merge` only after all required reviews and human actions are complete and the sole remaining dependency is approved work reaching the integration branch. Use `agent:blocked` for missing information, unresolved decisions, external dependencies, failed prerequisites, or another issue that still needs implementation.
