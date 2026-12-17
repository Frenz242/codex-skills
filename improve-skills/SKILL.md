---
name: improve-skills
description: Use when explicitly asked to run $improve-skills, review recent skill performance, improve a named reusable skill from evidence, find evidence-backed new-skill opportunities, or dry-run. Do not use for ordinary coding, explaining another skill, processing a backlog, planning parallel work, or synchronizing merged pull requests.
---

# Improve Skills

Improve reusable skills from generalized evidence. “No change needed” is success.

## Guardrails

- Run only for an explicit request. A successful invocation cannot reveal missed activations.
- Before persistence, reject raw prompts/transcripts, secrets, private identifiers/URLs, customer data, and unnecessary paths.
- A running skill observes only; it cannot modify itself, the evaluator, repository guidance, or another skill.
- Existing-skill changes need frozen criteria/baseline, identical re-evaluation, and regression/holdouts. Degraded evaluation may recommend, never validate.
- Do not implement a proposed new skill; create a human-gated feature request. Validated changes end in draft PRs. Never merge automatically.
- `improve-skills` cannot weaken its own evidence, privacy, evaluation, draft-PR, or human-approval gates.

Dry runs are read-only throughout. Skip persistence, including post-run recording.

## Workflow

Read [CONTEXT.md](CONTEXT.md) for stage order, handoffs and checks. Begin with [Assess evidence](stages/01_review/CONTEXT.md). Follow the current stage's guide before acting. Keep the entry rules active and return here at completion.

## Post-run observation

After substantive work, make one non-blocking `record-run` call through the shared portable launcher: `scripts/run_feedback_store.ps1` on Windows or `scripts/run_feedback_store.sh` on POSIX. Pass `record-run` explicitly before `--skill-path`; the launcher does not add it. Follow the shared [recorder invocation](references/observation-protocol.md#recorder-invocation) examples and confirm JSON `ok: true` before claiming persistence. Record minimal metadata always; include generalized detail only for material evidence. Recording failure must not fail the primary task or trigger self-modification.

This footer records a skill-sourced run. Separately, optional global agent guidance may record material reusable evidence with `--source-kind agent` when no participating skill invocation owns the event. Never record routine success, duplicate one event under both sources, or inject this contract into global guidance automatically.
