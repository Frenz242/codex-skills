# 05_verify — Implement and verify the change

## Inputs

- Working input from the preceding stage in this run, `../04_claim/result.md` — claimed scope, repository policy, exact checkout and feedback.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Use the issue criteria to choose tests and evidence. Reproduce confirmed defects and inspect actual behavior before handoff.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`05_verify/result.md` in the run folder holds the scoped change, tests, evidence and feedback dispositions.

## Check

Inspect the diff and match each criterion to its proof. Route incomplete work to the documented blocker path. Continue to [06_publish](../06_publish/CONTEXT.md) on pass.
