---
archived: false
bosses:
- b020-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:31:40Z'
name: c015-main-thread-review-recommendation
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T20:18:17Z'
---

# c015 Main-thread review recommendation

## Objective

Vanquish **b020-main-thread-review-recommendation**: after every independent encounter review, the campaign-manager main thread proposes its own reasoned response to each finding and note before asking to open. A proposed draft change after PASS-WITH-NOTES / PROCEED keeps the encounter in `draft` until the developer decides.

## Tactics

Per ruling c015-e001-port-codex-review-handoff-first, the campaign first tests whether a missing structure, not gate wording, explains the behavior gap.

1. **e001 - port the Codex handoffs.** Copy the Codex campaign-manager template's "Draft handoff" and "Review handoff" sections into the Claude template (adapting tool names only), add a parity test that both flavors carry both sections, and describe the two reports in `development-workflow.md`'s review flow (`workflow-doc-source-of-truth`). No review-gate wording changes. Templates only; the developer redeploys.
2. **Evaluate.** After e001 is completed and committed, the developer redeploys the skills on the c015 branch and restarts the session.
3. **e002 - remaining b020 changes.** Drafted after the redeploy, so its own independent review exercises the ported Claude handoff and shows whether the main thread now recommends a response per note. Its scope is then trimmed or kept with the developer; it likely still carries the planning decision that a proposed draft change keeps the encounter in `draft`, since the reports alone do not change the auto-advance.
4. **Region:** `crypts-and-commits`.
5. **Verification:** `uv run pytest -q` and ruff clean (`clean-tests-and-lint`). Phase guides only need to warn on size.
6. **Further testing during b016:** its multi-encounter campaign exercises the behavior; follow-ups go back to planning as rumors.

## Out of scope

- Changes to the reviewer subagent's prompt or verdicts (b018's work).
- Any enforcement in core code; the review gate stays skill guidance.

## Success conditions

Every b020 success condition is met: both skill versions and the owning guide agree, deployed copies are untouched, and tests and ruff are clean.

## Log

### Completed - 2026-12-20T20:18:17Z - John Hoff

Postmortem: b020 vanquished. Both campaign-manager skill flavors and development-workflow.md now require the main thread, after every independent encounter review (including PASS-WITH-NOTES with PROCEED), to propose a reasoned response to every finding and note (change the draft, handle during execution, record a rumor or ruling, defer to planning) and give its own overall recommendation; a proposed draft change keeps the encounter in draft, and handle-during-execution responses are recorded after the lock. The shared "Actions not separately gated" rule changed identically in both phase guides. Deployed skill copies were redeployed by the developer, not edited. Tests (1945) and ruff are clean.

How it went: e001 ported the Codex draft/review handoffs into the Claude template (ruling c015-e001-port-codex-review-handoff-first) to test whether missing structure explained the gap. Under the redeployed handoff, e002's first review produced per-note responses but no overall main-thread recommendation, so the handoff alone was not enough. The developer then had the gate wording edited directly before re-review (ruling c015-e002-tune-review-gate-templates-before-review), added the overall-recommendation requirement beyond b020's literal wording, and the second review handoff showed both behaviors unprompted.

Lessons and follow-ups: skill-behavior tuning only shows after redeploy in a fresh session, so plan-first iteration lags the behavior under test; the direct-edit exception is captured as a recorded ruling for planning to triage (possibly into lore on behavior-tuning campaigns). planning-workflow.md remains over the 40,000-character release gate (b021). Further behavioral validation continues during b016's multi-encounter campaign.
