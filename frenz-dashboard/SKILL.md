---
name: frenz-dashboard
description: "Create or redesign interactive dashboards with Frenz's preferred UX: a short recommendation-led interview, vivid palettes, system light/dark themes, summary-to-detail exploration, and charts chosen for the data. Use when the user requests Frenz-Dashboard, a dashboard in Frenz's style, or reuse of the WorkTrace dashboard UX. Not for unrelated websites or a standalone static chart."
---

# Frenz-Dashboard

Build a dashboard that answers the user's questions and makes its underlying values easy to inspect. Preserve the interaction principles in the workflow while adapting the layout and visualizations to the actual data. Do not require every site to look unique.

Use **Fluent UI React Components v9** (`@fluentui/react-components`) by default. Choose any component or combination from the [full Fluent v9 catalog](https://react.fluentui.dev/) that best serves the user's task. All component examples in this skill are optional and non-exhaustive. Prefer [bklit-ui for advanced charts](references/chart-selection.md#choose-the-renderer) and consider [Kokonut UI for richer interactions](references/fluent-components.md#when-fluent-composition-falls-short) when a specific need warrants it. Explain any departure from Fluent in terms of the task or host constraints.

Consult and maintain each dashboard's [component history](references/component-history.md) across builds and revisions, including follow-up requests to change a control. Keep the records in the dashboard's own ICM.

## Workflow

Read [CONTEXT.md](CONTEXT.md) for stage order, handoffs and checks. Begin with [Frame the dashboard decision](stages/01_brief/CONTEXT.md). Follow the current stage's guide before acting. Keep the entry rules active and return here at completion.

## Post-run observation

After substantive work completes, make one non-blocking `record-run` call through the shared portable launcher: `../improve-skills/scripts/run_feedback_store.ps1` on Windows or `../improve-skills/scripts/run_feedback_store.sh` on POSIX. Pass `record-run` explicitly before `--skill-path`; the launcher does not add it. Follow the shared [recorder invocation](../improve-skills/references/observation-protocol.md#recorder-invocation) examples and confirm JSON `ok: true` before claiming persistence. Resolve paths from installed skill locations. Record minimal run metadata always; include generalized detailed observations only for material evidence. Never record raw prompts, customer data, credentials or private URLs. If the helper is absent or recording fails, continue the primary task. An observation must never trigger skill modification.
