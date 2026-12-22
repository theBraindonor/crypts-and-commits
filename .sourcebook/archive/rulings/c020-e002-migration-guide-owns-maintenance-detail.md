---
archived: true
campaign: c020-release-readiness-and-test-gaps
created_by: John Hoff
created_on: '2026-12-22T17:52:57Z'
encounter: e002-restructure-phase-guides
history:
- action: canonize
  by: John Hoff
  message: Canonized in the `workflow-doc-source-of-truth` lore, updated during c020/e002
    with developer-approved text. It now says the migration guide owns maintenance
    detail (bootstrap behavior, the deployed Codex guard, the MCP launcher setting
    and schema versioning), the tool reference keeps the exact bootstrap contract,
    and the development guide carries only a short summary of quests, with planning
    owning the rest. No further lore, region or world changes were needed at triage.
  'on': '2026-12-22T18:41:39Z'
name: c020-e002-migration-guide-owns-maintenance-detail
origin: Developer (John Hoff), approval to open c020/e002 with the exact lore replacement
  text, 2026-12-22
resolution: Canonized in the `workflow-doc-source-of-truth` lore, updated during c020/e002
  with developer-approved text. It now says the migration guide owns maintenance detail
  (bootstrap behavior, the deployed Codex guard, the MCP launcher setting and schema
  versioning), the tool reference keeps the exact bootstrap contract, and the development
  guide carries only a short summary of quests, with planning owning the rest. No
  further lore, region or world changes were needed at triage.
status: canonized
summary: The migration guide owns maintenance detail (bootstrap behavior, the Codex
  patch guard, the MCP launcher setting and schema versioning) instead of the planning
  guide, and the development guide carries only a short summary of quests. This is
  how both phase guides were brought within 40,000 characters.
updated_by: John Hoff
updated_on: '2026-12-22T18:41:42Z'
---

## Decision

- Bootstrap behavior, the Codex patch guard, the MCP launcher setting and schema versioning move from the planning guide to the migration guide, which owns them from now on. The Tool Reference keeps the exact bootstrap contract.
- The development guide carries only a short summary of quests. Planning owns their fields, lifecycle and triage.

## Context

Both phase guides were over their 40,000-character budget, and the lore bars condensing text to fit. It also said planning owns maintenance detail and preferred full shared copies in both phase guides, so either move needed the developer's approval. Alternatives considered: a new maintenance guide, moving roadmap adoption, and cutting planning's copies of the campaign and coupling rules.

## Consequences

Both guides are within budget, by about 500 characters each. Maintenance questions go to the migration guide. The replacement text in `workflow-doc-source-of-truth` was approved with the encounter and applied in it, so planning mainly needs to confirm that the lore already reflects this decision.

This ruling was recorded at campaign closeout, not when the decision was made.
