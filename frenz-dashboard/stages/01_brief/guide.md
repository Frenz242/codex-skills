# Frenz-Dashboard — frame the dashboard decision

## Start with a short interview

Read [defaults.md](../../references/defaults.md) for the agreed preferences. Use facts already supplied or safely available in the current project; do not ask the user to repeat them. Inspect available schemas or representative data before recommending charts when possible.

For a new interactive dashboard, plan for React and the [Fluent v9 suite](https://github.com/microsoft/fluentui). For an existing project inspect its host, framework, lockfile, peer requirements, theme provider and shared components. Reuse compatible v9 work. Treat `@fluentui/react` (v8) and Web Components as different APIs. Keep a required stack or output format, document the constraint and carry over the applicable UX. Avoid silently migrating a project or adding another runtime.

Identify the dashboard's [persistent ICM location](../../references/component-history.md#location-and-ownership). Capture any explicit request to change an existing component against the original attempt before replacing it. Carry the location and preferences into the brief.

Ask a small batch of high-value questions, normally no more than three at once. Present a concrete recommendation beside each question, with a brief reason and one or two meaningful alternatives. Cover only missing essentials:

- Purpose and audience: what decision should the dashboard support, and who will use it?
- Data: source, grain, important measures, refresh cadence, and meaningful time range. Establish definitions, units, aggregation and timezone where they affect correctness.
- Preferences: suggest a vivid palette and relevant layout/interaction options; ask which saved defaults to change. Show color names and hex values or swatches, not only vague mood labels.

For example: "For weekly activity, I suggest cobalt and cyan accents on neutral surfaces, with distinct category colors. Keep that, reuse indigo, or choose another direction?" Derive the suggestion from the actual task rather than always using this example.

After the answers, briefly state the chosen defaults, layout and chart rationale. Continue building when the scope is clear; do not introduce a second approval gate. Wait for answers to material choices the user asked to make, while continuing independent work. If the user explicitly delegates choices, apply the saved defaults and state assumptions. Never treat silence as approval.

Use project-specific choices for the current dashboard. Update this skill's reusable defaults only when the user asks to save or change them globally.
