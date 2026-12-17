# 02_sync — Synchronize safely

## Inputs

- Working input from the preceding stage in this run, `../01_discover/result.md` — before-state, current worktree and authoritative refs.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Choose the path matching the current checkout. Preserve unrelated changes and divergent history.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_sync/result.md` in the run folder holds the resulting branch, commit, working tree and divergence.

## Check

Verify reachability and confirm unrelated work is intact. Record an unsafe fast-forward as a blocker. Continue to [03_reconcile](../03_reconcile/CONTEXT.md) on pass.
