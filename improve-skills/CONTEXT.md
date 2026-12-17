# Improve Skills — workflow

Start with the [skill entry](SKILL.md) and keep its safeguards active. Follow one stage at a time. Apply dry-run restrictions from the outset. Read the [evaluation rules](references/evaluation-and-publishing.md) before mutation. Report a supported no-change decision as a valid result.

| Stage | Job |
| --- | --- |
| [01_review](stages/01_review/CONTEXT.md) | Assess evidence |
| [02_decide](stages/02_decide/CONTEXT.md) | Choose and evaluate an action |

## Handoffs

For file-based work, mirror the numbered stages under a private, ignored run folder in the consuming project's approved local working area. Create only the current step when needed. Never write run data inside an installed skill. A working path is relative to the mirrored stage in that run folder. The first input is the request or a minimal sanitized `request.md` at the run root. Reference paths resolve beside the contract. Commands use the project root unless the guide names another location. Skill resources resolve from this skill's root.

Keep each stage's `result.md` concise. Record decisions, evidence locations and remaining blockers. An agent check writes `check.md` next to it, starting with `pass` or `fail: <reason>`. Stop the affected path on failure. A human decision must come from the person. Resume only from verified current evidence.

For read-only work, dry runs or a workflow with an existing ledger, use the existing request and ledger or response as the handoff. Record the verdict there to respect the write boundary and avoid a duplicate source of truth. Live Git and tracker state remain authoritative.
