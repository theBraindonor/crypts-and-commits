---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-19T22:36:21Z'
depends_on: []
name: b015-quest-record-type
status: vanquished
summary: 'Add a quest sourcebook record type: backlog notes offered by wanderers (distinct
  from rumors the GM logs during campaigns), with summary, origin and evidence body,
  triaged during planning and promotable to bosses like rumors, with dismiss, reopen
  and archive but no delete. MCP/CLI parity, search type, skills and docs.'
updated_by: John Hoff
updated_on: '2026-12-20T17:03:05Z'
---

## Goal

A new **quest** record type for findings offered by wanderers (b016). In the narrative, the GM logs rumors during campaigns while wanderers offer quests in the wider world. Source: r014.

## Behavior sketch

- Modeled on rumors: required summary, free-text origin (which wanderer and which run), and a body with the evidence.
- Triaged during planning by world-planner: promote to an unassigned proposed/available boss, dismiss with a reason, reopen, archive. No delete.
- The developer prefers a distinct type rather than a rumor subtype.

## Success conditions

- Core storage and lifecycle, `quest_*` MCP tools and `cac quest` commands shipped together (`cli-mcp-parity`), a search object type, and archival.
- world-planner skill templates triage quests alongside rumors; packaged docs and tool-reference updated.
- Tests and ruff clean.

## Open questions

- Numbering (`qNNN`?), short references, and renumbering after branch collisions.
- Whether a quest records which wanderer offered it, and whether that link is validated (that would make it depend on b016).
- Prime exposure: rumors are not in prime; should quests be?
