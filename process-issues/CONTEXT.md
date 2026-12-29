# Process Issues — workflow

Start with the [skill entry](SKILL.md) and keep its safeguards active. Follow one stage at a time in the selected mode. Carry the [authorized integration branch](references/integration-branch.md) and its verification evidence through every issue group and stage handoff. Review feedback can return to [verification](stages/05_verify/CONTEXT.md). For a blocker, perform the applicable issue transition and [report](stages/07_report/CONTEXT.md) without claiming a pass.

| Stage | Job |
| --- | --- |
| [01_setup](stages/01_setup/CONTEXT.md) | Verify the repository and workflow |
| [02_intake](stages/02_intake/CONTEXT.md) | Reconcile the inbox |
| [03_triage](stages/03_triage/CONTEXT.md) | Select eligible issues and review work |
| [04_claim](stages/04_claim/CONTEXT.md) | Group and claim work |
| [05_verify](stages/05_verify/CONTEXT.md) | Implement and verify the change |
| [06_publish](stages/06_publish/CONTEXT.md) | Publish and check review readiness |
| [07_report](stages/07_report/CONTEXT.md) | Report outcomes and actions |

## Handoffs

For file-based work, mirror the numbered stages under a private, ignored run folder in the consuming project's approved local working area. Create only the current step when needed. Never write run data inside an installed skill. A working path is relative to the mirrored stage in that run folder. The first input is the request or a minimal sanitized `request.md` at the run root. Reference paths resolve beside the contract. Commands use the project root unless the guide names another location. Skill resources resolve from this skill's root.

Keep each stage's `result.md` concise. Record decisions, evidence locations and remaining blockers. An agent check writes `check.md` next to it, starting with `pass` or `fail: <reason>`. Stop the affected path on failure. A human decision must come from the person. Resume only from verified current evidence.

For read-only work, dry runs or a workflow with an existing ledger, use the existing request and ledger or response as the handoff. Record the verdict there to respect the write boundary and avoid a duplicate source of truth. Live Git and tracker state remain authoritative.
