# Sync After Merge — identify verified merges

## 1. Establish and snapshot repository state

Perform these checks before any fetch, checkout, issue edit, or other mutation:

1. Locate the repository root with `git rev-parse --show-toplevel`. Stop if the directory is not in a Git repository.
2. Read applicable repository instructions, contribution guidance, issue templates, and documented issue-label or project-status conventions.
3. Record:
   - `git status --short --branch` and the porcelain status;
   - the current branch or detached-HEAD state;
   - configured remotes and their fetch/push URLs;
   - local branches, upstreams, worktrees, and ahead/behind or divergence state;
   - the current local default-branch commit and pre-fetch remote-tracking commit, when present.
4. Use `gh repo view --json nameWithOwner,defaultBranchRef` to identify the GitHub repository and default branch. Corroborate them against the configured remotes. Stop before GitHub mutations on a material repository mismatch.
5. Check GitHub CLI availability and authentication. Distinguish authentication, network, sandbox/approval, repository-permission, and remote-configuration failures.

Do not require arguments. If the user supplied pull-request numbers, dates, or branch context, add them to the investigation set but still verify all relevant state.

## 2. Refresh and discover GitHub state

Fetch all relevant remotes, including the authoritative GitHub remote, and prune stale remote-tracking references where appropriate. Preserve the pre-fetch commit snapshot so the changed range remains observable.

Inspect enough paginated GitHub data to avoid silently truncating results:

- recently merged pull requests, including merges since the pre-fetch remote default commit and a reasonable recent time window;
- currently open pull requests and their head/base branches;
- all open issues, especially `agent:waiting-on-merge`, `agent:blocked`, `agent:needs-review`, and potentially stale `agent:in-progress` issues, plus recently closed issues relevant to the merges;
- PR closing references, linked issues, issue/PR timeline events, branch names, commit messages, and cross-references;
- native issue dependencies, sub-issues, blocker sections, checklists, comments, labels, milestones, assignees, and repository project/status fields;
- repository-specific automation and issue conventions needed to interpret readiness.

Use `gh pr list`, `gh pr view`, `gh issue list`, `gh issue view`, `gh search`, and `gh api graphql` as needed. Do not assume title similarity proves a relationship. Expand the recent-merge window when an open issue cites an older PR or issue as a blocker.

Build a verified relationship map before editing anything:

```text
merged PR -> explicitly completed/referenced issues -> dependent open issues
open PR   -> issues actively worked, awaiting merge, awaiting human action, or otherwise blocked
open issue -> resolved blockers + remaining blockers + readiness disposition
```

Include dependency relationships created by `plan-parallel-work`: GitHub native dependencies or sub-issues, reciprocal `Blocked by`/`Blocks` entries, hard-versus-soft annotations, checklists, and lane metadata. Traverse affected dependents far enough to find indirect consequences of the verified merges, but evaluate every issue against all of its own hard blockers.
