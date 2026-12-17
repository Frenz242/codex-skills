# New Project — workflow

Start with the [skill entry](SKILL.md) and keep its safeguards active. Follow one stage at a time. Resolve the [architect decision](references/icm-architect.md) during scope, before selecting a layout. Apply Git and GitHub steps only where relevant. Preserve existing files and obtain required approvals before migrating existing work.

| Stage | Job |
| --- | --- |
| [01_scope](stages/01_scope/CONTEXT.md) | Choose the workspace and structure |
| [02_repository](stages/02_repository/CONTEXT.md) | Establish repository ownership and workflows |
| [03_structure](stages/03_structure/CONTEXT.md) | Create the workspace and route its policies |
| [04_handoff](stages/04_handoff/CONTEXT.md) | Verify the setup and hand off |

## Handoffs

For file-based work, mirror the numbered stages under a private, ignored run folder in the consuming project's approved local working area. Create only the current step when needed. Never write run data inside an installed skill. A working path is relative to the mirrored stage in that run folder. The first input is the request or a minimal sanitized `request.md` at the run root. Reference paths resolve beside the contract. Commands use the project root unless the guide names another location. Skill resources resolve from this skill's root.

Keep each stage's `result.md` concise. Record decisions, evidence locations and remaining blockers. An agent check writes `check.md` next to it, starting with `pass` or `fail: <reason>`. Stop the affected path on failure. A human decision must come from the person. Resume only from verified current evidence.

For read-only work, dry runs or a workflow with an existing ledger, use the existing request and ledger or response as the handoff. Record the verdict there to respect the write boundary and avoid a duplicate source of truth. Live Git and tracker state remain authoritative.
