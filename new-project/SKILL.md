---
name: new-project
description: "Set up a new project or bootstrap an existing project's repository with adaptable structure, local storage, documentation, and optional GitHub workflows. Use for requests to start or scaffold a project, create its repository, or explicitly invoke $new-project. Do not use for routine edits in an established project, a standalone document or image, or merely organizing chats in Codex."
---

# New Project

Make project setup consistent while choosing the architecture, tools, languages, layout, and specialized skills that fit the user's actual goal. These instructions specify outcomes and constraints, not a fixed technology stack or an exhaustive list of allowed capabilities. Follow current applicable instructions and tool documentation. Do not add infrastructure merely because this skill mentions it.

Before selecting a layout for any new project, follow the [ICM Architect check](references/icm-architect.md). Use the installed architect by default. Ask before installing it or updating it after a change review.

## Workflow

Read [CONTEXT.md](CONTEXT.md) for stage order, handoffs and checks. Begin with [Choose the workspace and structure](stages/01_scope/CONTEXT.md). Follow the current stage's guide before acting. Keep the entry rules active and return here at completion.

## Post-run observation

After substantive work completes, make one non-blocking `record-run` call through the shared portable launcher: `../improve-skills/scripts/run_feedback_store.ps1` on Windows or `../improve-skills/scripts/run_feedback_store.sh` on POSIX. Resolve the helper and participating skill from their installed locations and use absolute paths. Pass `record-run` explicitly before `--skill-path`; the launcher does not add it. Follow the shared [recorder invocation](../improve-skills/references/observation-protocol.md#recorder-invocation) examples and confirm JSON `ok: true` before claiming persistence. Record minimal run metadata always; include generalized detailed observations only for material evidence. Recording failure must not fail the primary task, and an observation must never trigger skill modification.
