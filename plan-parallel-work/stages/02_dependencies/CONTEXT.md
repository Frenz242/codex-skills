# 02_dependencies — Trace dependencies and overlap

## Inputs

- Working input from the preceding stage in this run, `../01_inventory/result.md` — coverage ledger, affected files and dependency evidence.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Trace blocking edges, shared interfaces and likely file collisions. Distinguish changes that need ordering from those that can safely overlap.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`02_dependencies/result.md` in the run folder holds the dependency graph and concurrency risks.

## Check

Distinguish verified blockers from ordering preferences and identify shared files, tests and interfaces. Continue to [03_lanes](../03_lanes/CONTEXT.md) on pass.
