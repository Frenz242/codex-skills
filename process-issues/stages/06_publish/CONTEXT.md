# 06_publish — Publish and check review readiness

## Inputs

- Working input from the preceding stage in this run, `../05_verify/result.md` — verified change, release permissions and acceptance evidence.
- Reference for this step, `guide.md`.
- Conditional reference for regressions and reopened feedback, `../05_verify/guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Publish the draft with its evidence. Check the current head and review feedback before and after the ready transition.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`06_publish/result.md` in the run folder holds the PR, review status, linked issue states and evidence receipts.

## Check

Recheck the head, feedback and required delivery evidence. Confirm draft or ready state matches remaining work. Continue to [07_report](../07_report/CONTEXT.md) on pass.
