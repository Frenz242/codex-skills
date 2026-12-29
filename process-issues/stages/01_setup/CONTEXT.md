# 01_setup — Verify the repository and workflow

## Inputs

- Working input from the run root, `request.md` — requested scope, repository identity and existing policies.
- Reference for this step, `guide.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use [the stage guide](guide.md). Inspect the checkout and remote, then resolve the hub decision and label definitions before choosing issues.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`01_setup/result.md` in the run folder holds the verified repository, GitHub default, authorized integration branch and SHA, policy and permissions, run mode, hub decision and label inventory.

## Check

Match GitHub identity to Git and check the recorded hub choice before selecting work. Continue to [02_intake](../02_intake/CONTEXT.md) on pass.
