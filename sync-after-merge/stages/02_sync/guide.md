# Sync After Merge — synchronize safely

## 3. Synchronize the local repository safely

Use the detected default branch and authoritative remote; do not assume either is named `main` or `origin`.

### Clean worktree on the default branch

Fast-forward the local default branch to the remote default branch with an explicit fast-forward-only operation. Do not use a merge strategy that can create a merge commit. If the branches have diverged, preserve both histories and report the divergence instead of forcing synchronization.

### Clean worktree on a merged PR branch

Verify from GitHub that the current branch is the head branch of a merged pull request. Switch to the existing local default branch and fast-forward it. If no local default branch exists, create a tracking branch from the unambiguous remote default only when repository instructions allow it and doing so cannot disturb user work.

### Clean worktree on an unmerged feature branch

Do not switch, merge, rebase, reset, or rewrite the branch merely to run this workflow. Fetch the latest remote default, compare the feature branch with it, inspect any repository-defined integration method, and report whether newer upstream commits may need incorporation. Make the integration only when repository instructions unambiguously require a safe method as part of synchronization; otherwise leave the branch unchanged.

### Dirty worktree, detached HEAD, or unsafe divergence

Preserve everything. Fetching may continue when safe, but do not switch branches or modify tracked local files. Report the exact condition preventing a clean local synchronization. Continue read-only GitHub analysis and perform clearly authorized issue reconciliation when the repository identity and relationships remain verified.

After local synchronization, record the branch, commit, status, and ahead/behind counts again.
