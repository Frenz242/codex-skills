# 03_reconcile — Reconcile issue state

## Inputs

- Working input from the preceding stage in this run, `../02_sync/result.md` — verified merge map, sync outcome and live issues.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Trace each issue against the verified merge map and read back the minimal authorized updates.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`03_reconcile/result.md` in the run folder holds the issue changes, unresolved dependencies and applicable cleanup results.

## Check

Read back each changed issue, record native Status and Type results or gaps for affected issues and confirm that every released dependency reached the default branch. Continue to [04_report](../04_report/CONTEXT.md) on pass.
