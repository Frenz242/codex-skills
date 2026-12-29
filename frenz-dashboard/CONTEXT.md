# Frenz-Dashboard — workflow

Start with the [skill entry](SKILL.md) and keep its safeguards active. Follow one stage at a time. Use the brief to select data views and interactions. For an existing dashboard, retain verified decisions and revisit the earliest stage affected by the requested change.

| Stage | Job |
| --- | --- |
| [01_brief](stages/01_brief/CONTEXT.md) | Frame the dashboard decision |
| [02_views](stages/02_views/CONTEXT.md) | Choose measures and views |
| [03_interaction](stages/03_interaction/CONTEXT.md) | Design the interactions |
| [04_deliver](stages/04_deliver/CONTEXT.md) | Build and validate the dashboard |

## Handoffs

Carry the dashboard's [component history location](references/component-history.md#location-and-ownership) through the handoffs. Consult it before choosing charts or controls and update it as trials and feedback occur. For follow-up changes, revisit the affected stage and reconcile the history at delivery.

For file-based work, mirror the numbered stages under a private, ignored run folder in the consuming project's approved local working area. Create only the current step when needed. Never write run data inside an installed skill. A working path is relative to the mirrored stage in that run folder. The first input is the request or a minimal sanitized `request.md` at the run root. Reference paths resolve beside the contract. Commands use the project root unless the guide names another location. Skill resources resolve from this skill's root.

Keep each stage's `result.md` concise. Record decisions, evidence locations and remaining blockers. An agent check writes `check.md` next to it, starting with `pass` or `fail: <reason>`. Stop the affected path on failure. A human decision must come from the person. Resume only from verified current evidence.

For read-only work, dry runs or a workflow with an existing ledger, use the existing request and ledger or response as the handoff. Record the verdict there to respect the write boundary and avoid a duplicate source of truth. Live Git and tracker state remain authoritative.
