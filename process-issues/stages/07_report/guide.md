# Process Issues — report outcomes and actions

## 9. Report the run

Before handoff, [verify native fields](../../references/issue-board.md) against final labels, including on a no-work run. Include meaningful changes and unresolved gaps in the summary. Keep detailed counts and exceptions in the ledger.

When evidence publication succeeds, include the verified direct review link and exact outstanding viewing/phone action. On failure, report the precise delivery limitation separately from code/PR state; never invent a URL or claim local artifacts were delivered. If the review-hub choice remains unanswered or an opted-in setup/capture/publication step is incomplete, explicitly report that status and the next action. Distinguish screenshots, video capture, hub-entry creation and verified delivery; do not silently replace hub delivery with a branch preview. A saved opt-out needs no repeated question or routine warning.

End with a short, action-first summary in plain language, not a workflow-report table. Lead with the outcome and actual PR state, linking relevant PRs or issues. Make clear whether work is ready for review, blocked, or waiting only on merge.

Use this order, omitting empty categories and routine zero/`None` entries. These are optional bold labels, not a requirement to fill every section:

- **🚨 Critical**: reserve for verified urgent impact or a credible urgent concern requiring immediate attention. Identify the source, impact, confidence, action underway, whether the fix remains unmerged, and exact user action. Do not present an ordinary blocker as an emergency.
- **⚠️ Your action needed**: put decisions, approvals, code review, and manual checks before progress details. Order actions by what unblocks work first. Combine overlapping decisions and blockers into one item rather than repeating them under separate labels.
- **✅ Progress**: summarize meaningful outcomes, fixes, and created or updated PRs with links and accurate draft/ready status. Include TODO imports or synchronization only when entries actually changed or synchronization failed; omit absent inboxes and no-op checks. Mention useful follow-up issues, existing work that prevented duplication, and remaining ready work when it affects what happens next.
- **Validation**: briefly distinguish automated checks from runtime/output verification. State material failures, skipped required checks, and unverified behavior with the reason and consequence. Synthetic evidence must not imply live acceptance. Link detailed evidence rather than listing every command and criterion in chat.

For each human action, provide enough information to act without searching through the history:

- State the specific action and link its issue, PR, or relevant finding. Say whether it blocks implementation, review readiness, or merge.
- For a decision, phrase the actual question and explain the available options and practical consequences. Give a recommended option and brief reason when evidence supports one; otherwise identify the missing fact needed to recommend. Do not invent policy or preferences.
- For a review or manual test, identify what to inspect or run, the relevant artifact or comparison, and the expected result that counts as passing. For ordinary code review, identify the ready PR and the important review focus.
- Replace vague phrases such as "financial evidence," "confirm compatibility," or "attribution decision" with the actual discrepancy, requested evidence, test, or choice. If details could not be established, say exactly what is missing and who or what can supply it when known.
- Put recommendations beside the actions they support. Do not repeat those actions elsewhere in the summary.

Keep non-human blockers visible with their exact dependency and next step. Report unfinished work when a budget is exhausted, including what remains and how to resume. Routine budget consumption does not belong in the summary.

Apply the [conflict proof gate](../../references/review-feedback-triage.md#prove-a-blocker-before-escalation) to progress updates and final reports. Omit routine sync and repair details. For inconclusive work give only the actual PR state and outstanding verification. Never turn that into a conflict alert or a request for user intervention.

Retain detailed evidence in the running ledger and required issue/PR records or structured worker handoff: exact validation commands and per-criterion evidence, feedback dispositions and response links, pagination/authorization details, observed review status, correction counts, branch names/SHAs, and routine workflow-state changes. This summary format does not relax those workflow requirements or authorize extra comments solely to hold report detail. Surface any inspection failure or uncertainty that materially limits the outcome. Provide full audit detail when the user requests it.

Use short paragraphs or bullets and scale length to actual outcomes and unresolved actions. Do not hide an important action to meet a word limit. A run with nothing actionable can be one or two sentences. Never report an issue as fixed merely because it was imported, triaged, placed on a branch, or referenced by a draft pull request.
