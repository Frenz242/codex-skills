# Sync After Merge — workflow

Start with the [skill entry](SKILL.md) and keep its safeguards active. Follow one stage at a time. Treat the verified merge map as the basis for every change. An unsafe checkout blocks local changes only. Reconcile independently verifiable issue state and report the limitation.

| Stage | Job |
| --- | --- |
| [01_discover](stages/01_discover/CONTEXT.md) | Identify verified merges |
| [02_sync](stages/02_sync/CONTEXT.md) | Synchronize safely |
| [03_reconcile](stages/03_reconcile/CONTEXT.md) | Reconcile issue state |
| [04_report](stages/04_report/CONTEXT.md) | Report synchronization |

## Handoffs

For file-based work, mirror the numbered stages under a private, ignored run folder in the consuming project's approved local working area. Create only the current step when needed. Never write run data inside an installed skill. A working path is relative to the mirrored stage in that run folder. The first input is the request or a minimal sanitized `request.md` at the run root. Reference paths resolve beside the contract. Commands use the project root unless the guide names another location. Skill resources resolve from this skill's root.

Keep each stage's `result.md` concise. Record decisions, evidence locations and remaining blockers. An agent check writes `check.md` next to it, starting with `pass` or `fail: <reason>`. Stop the affected path on failure. A human decision must come from the person. Resume only from verified current evidence.

For read-only work, dry runs or a workflow with an existing ledger, use the existing request and ledger or response as the handoff. Record the verdict there to respect the write boundary and avoid a duplicate source of truth. Live Git and tracker state remain authoritative.
