# New Project — choose the workspace and structure

## Establish the project

- Use the conversation and existing files to identify the intended outcome, project location, existing work, and whether Git or GitHub is needed. Do not create a repository for every task. Ask only for missing decisions that materially affect the work, such as repository ownership or visibility; do not infer permission to publish private material.
- Read applicable user and repository `AGENTS.md` files. Inspect existing layout, setup documentation, and any overlapping project setup skill before creating files. Preserve existing work and conventions.
- Select and read specialized skills relevant to the actual deliverable. Use them for implementation and verification; this skill coordinates setup and does not replace their expertise. Honor the user's requested scope, including continuing to build the project when setup is only its first step.
- Resolve routine implementation choices with judgment. Explain any real blocker, continue independent authorized work, and reuse authorization already given rather than asking again.

## Keep working files local

Use a local, non-synced project folder suitable for Git. Prefer the user's configured project root; discover it from their instructions instead of hard-coding an account or machine path.

Before creating working files, inspect the destination and its parent chain for symbolic links, junctions, aliases, and sync roots. A local-looking path is not sufficient evidence. If it resolves into OneDrive or another synced location, explain the Git/file synchronization concern and propose a local project path. Existing files in a synced folder do not authorize adding working files there.

Keep repositories, source, scripts, dependencies, virtual environments, caches, previews, logs, diagnostics, processing files, intermediate exports, and operational sidecars local. Only completed deliverables and a brief project-location note may go to OneDrive. An outputs-only junction from the local project to OneDrive is acceptable; never expose local tooling or source through links beneath the synced output folder. Apply any explicit storage exception only within its stated scope and applicable policy.
