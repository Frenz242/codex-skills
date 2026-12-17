# Plan Parallel Work — map outcomes to issues

## 1. Establish current repository state

1. Locate the repository root and read applicable instructions, planning material requested by the user, contribution guidance, issue templates, architecture documentation, and documented validation commands.
2. Inspect `git status --short --branch`, remotes, branches, worktrees, and local/default-branch divergence before mutation. Preserve unrelated local changes.
3. Run `gh --version`, `gh auth status`, and `gh api user --jq .login`. Distinguish authentication, network, sandbox/approval, permission, and remote-configuration failures.
4. Identify the authoritative GitHub repository and default branch with `gh repo view --json nameWithOwner,defaultBranchRef`; corroborate them against Git remotes and stop on a material mismatch.
5. Fetch the authoritative remote and prune stale references when safe. Follow an available `sync-after-merge` skill and repository safeguards for local synchronization. Fast-forward only when safe; do not switch branches or modify tracked files in a dirty or unsafe worktree.
6. Inspect open issues, open pull requests, recently merged pull requests, and enough repository history to establish current work before planning.

Continue read-only planning when local synchronization is unsafe but repository identity and remote state remain verifiable. Report the local limitation precisely.

## 2. Inventory and reconcile every requested outcome

Create an internal inventory before creating issues. Include explicit features, bugs, required refactors, tests, documentation, data or schema changes, migrations, generated artifacts, APIs, CLIs, UI, configuration, cleanup, and each actionable requested `TODO-INBOX.md` item.

For each item:

1. Search issues and pull requests using distinctive title terms, component names, errors, and acceptance criteria. Inspect open and closed issues, open and merged pull requests, relevant branches, and recent default-branch history.
2. Treat substantially overlapping desired outcomes and material scope as duplicates even when wording differs.
3. Update a suitable existing issue narrowly when clarification, acceptance criteria, dependency metadata, or current state is missing. Preserve useful discussion.
4. Do not create an issue when merged work already completed the outcome; record the completing pull request or commit.
5. Create a new issue only for a reasonably small, independently understandable and reviewable unit with a clear goal, bounded scope, acceptance criteria, verification approach, and known prerequisites.
6. Combine trivial edits that naturally share one outcome and review surface. Split broad work when parts have distinct goals, ownership, dependencies, or verification.
7. Follow issue templates and repository conventions. Preserve relevant source context without inventing requirements.

When processing `TODO-INBOX.md`, keep imported items unchecked unless completed. Do not delete entries merely because an issue exists. Annotate migrated items with issue numbers only when repository convention permits or requires it.
