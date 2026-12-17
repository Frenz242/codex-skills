# 04_report — Report synchronization

## Inputs

- Working input from the preceding stage in this run, `../03_reconcile/result.md` — verified after-state and reconciliation ledger.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Summarize the local and remote revisions, reconciled issues, remaining blockers and any independent cleanup limitation.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`04_report/result.md` in the run folder holds the sync report including ready work and any remaining blockers.

## Check

Compare reported refs and issue dispositions to actual state and separate any cleanup limitation. Finish through the [skill entry](../../SKILL.md#post-run-observation).
