---
archived: false
bosses:
- b015-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T15:55:16Z'
name: c014-quest-record-type
status: draft
updated_by: John Hoff
updated_on: '2026-12-20T15:55:16Z'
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
