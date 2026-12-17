# 01_inventory — Map outcomes to issues

## Inputs

- Working input from the run root, `request.md` — requested outcomes, repository state and issue inventory.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Before a GitHub edit, follow the [mutation safeguards](../03_lanes/guide.md#6-perform-an-independent-concurrency-check) for rereading and verifying affected items. Use [the stage guide](guide.md). Map outcomes to canonical issues and record coverage gaps before adding work.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`01_inventory/result.md` in the run folder holds the coverage ledger of canonical issues, verified work and unresolved decisions.

## Check

Account for every outcome exactly once and check for competing issues or pull requests. Continue to [02_dependencies](../02_dependencies/CONTEXT.md) on pass.
