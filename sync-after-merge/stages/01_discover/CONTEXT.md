# 01_discover — Identify verified merges

## Inputs

- Working input from the run root, `request.md` — repository checkout, PR hints and issue links.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Snapshot local state first. Match GitHub merge records to the actual default branch and affected issues.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`01_discover/result.md` in the run folder holds the before-state and verified merge relationships.

## Check

Match repository, target branch, merge commit and closing references before any synchronization decision. Continue to [02_sync](../02_sync/CONTEXT.md) on pass.
