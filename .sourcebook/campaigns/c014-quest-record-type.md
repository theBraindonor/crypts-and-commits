---
archived: false
bosses:
- b015-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T15:55:16Z'
name: c014-quest-record-type
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T17:03:05Z'
---

# c014 Quest record type

## Objective

Vanquish **b015-quest-record-type**: ship a `quest` sourcebook record type for backlog findings offered by wanderers, distinct from the rumors the GM logs during campaigns. Quests carry a required summary, free-text origin and evidence body; they are triaged on the planning branch (promote to an unassigned proposed/available boss, dismiss with reason, reopen, archive) and are never deleted.

## Tactics

1. **Settle the open questions first** (campaign-level or first-encounter rulings, developer-confirmed):
   - Numbering: `qNNN-slug` with short references and planning-branch renumbering after collisions, mirroring rumors (recommended).
   - Wanderer link: free-text origin only, no validated link to a wanderer record, so b015 stays independent of b016 (recommended).
   - Prime exposure: whether quests appear in prime (rumors do not).
2. **Core** - `core/quest.py` modeled on `core/rumor.py`: storage under `quests/` and `archive/quests/`, status lifecycle (`open` -> `promoted` / `dismissed`, reopen, history), editable only while open, promotion recorded on the quest only, config/paths/reference resolution, search index object type, integrity/recovery coverage.
3. **Interfaces** - `quest_*` MCP tools and `cac quest` commands shipped together (`cli-mcp-parity`), thin wrappers over core, with tests mirroring `src/cac/`.
4. **Skills and docs** - world-planner templates (claude and codex) triage quests alongside rumors; owning workflow docs, mirrors and `tool-reference` updated together (`workflow-doc-source-of-truth`, `skills-authored-only-in-templates`). Deployed skill copies are redeployed by the developer.
5. **Verification** - `uv run pytest -q` and ruff clean per `clean-tests-and-lint`.

## Out of scope

- The wanderer record type and skill (b016) and the mutation-testing wanderer (b017).
- Any validated quest-to-wanderer link.

## Success conditions

Every b015 success condition met: core storage and lifecycle, `quest_*` MCP tools and `cac quest` commands, search type and archival, world-planner triage in both skill flavors, packaged docs and tool-reference updated, tests and ruff clean.

## Log

### Completed - 2026-12-20T17:03:05Z - John Hoff

c014 postmortem: quest record type (b015)

Outcome: b015 is vanquished. Every success condition is met:
- core quest storage and lifecycle (create, update, promote, dismiss, reopen, archive, renumber; no delete), with optional wanderer, run_commit and run_log run details;
- qNNN short references, the quest search object type, and archival;
- nine quest_* MCP tools with matching cac quest commands;
- world-planner triage in both skill flavors;
- the packaged guides and tool-reference updated;
- tests and ruff clean (1940 passed).

Encounters:
- e001 core: rejected on its first review for deferring owning-doc updates, then passed after revision;
- e002 interfaces: passed on the first review;
- e003 skills and docs: passed on the first review.

Decisions: six rulings, all recorded for planning triage:
- c014-e000-quest-numbering-like-rumors;
- c014-e000-quests-not-in-prime;
- c014-e000-quest-run-details;
- c014-e001-phase-guide-cap-release-gate (planning-workflow.md is now 42,351 characters and warns instead of failing);
- c014-e003-quests-captured-by-wanderers-only;
- c014-e003-quest-triage-in-planning-step-3.

Carried to planning:
- triage the six rulings, including designing the release gate and updating the workflow-doc-source-of-truth lore wording;
- triage rumor r021-main-thread-review-recommendation;
- update the world summary and the crypts-and-commits region record for quests;
- b016 (wanderers) can now be assessed for readiness.

Lessons:
- The cli-mcp-parity drift guards caught the missing index_search help text immediately.
- Mirroring an existing record type kept the design work to the new fields.
- Splitting core from interfaces needed an explicit statement of what docs core changes, or the plan looks like it defers documentation.

Follow-up for the developer: after integration, redeploy the skills with cac bootstrap init. The quest_* MCP tools need a new session to appear.
