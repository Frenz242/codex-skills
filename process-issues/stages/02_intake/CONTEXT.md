# 02_intake — Reconcile the inbox

## Inputs

- Working input from the preceding stage in this run, `../01_setup/result.md` — repository scope, optional TODO inbox and existing issues.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Transfer missing context before compacting a marker. Preserve entries whose ownership or completion is uncertain.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_intake/result.md` in the run folder holds the canonical issue list and synchronization results.

## Check

Verify every changed marker against the canonical issue and preserve unsynchronized details. Continue to [03_triage](../03_triage/CONTEXT.md) on pass.
