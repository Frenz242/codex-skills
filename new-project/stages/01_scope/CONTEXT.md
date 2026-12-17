# 01_scope — Choose the workspace and structure

## Inputs

- Working input from the run root, `request.md` — requested outcome, existing files and available skills.
- Reference for this step, `guide.md`.
- Reference for the layout decision, `../../references/icm-architect.md`.

## Process

1. Check the input against the current task and the [workflow](../../CONTEXT.md). Resolve missing prerequisites before the affected action.
2. Use the [architect decision](../../references/icm-architect.md) from entry. Run the check now if missing. Use [the stage guide](guide.md). Identify the project boundary, constraints and safe working location before creating anything.
3. Link the evidence for this step and note any unresolved prerequisite.

## Outputs

`01_scope/result.md` in the run folder holds the scope, safe location, architect status, user choices and proposed structure.

## Check

Verify the destination and the architect decision. Resolve required installation, update or migration approvals before the affected action. Continue to [02_repository](../02_repository/CONTEXT.md) on pass.
