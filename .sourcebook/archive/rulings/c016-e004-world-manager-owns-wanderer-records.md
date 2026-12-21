---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T04:37:42Z'
encounter: e004-wanderer-integration-guidance
history:
- action: note
  by: John Hoff
  message: The integrated world-manager skill flavors already own wanderer record
    changes, with world-planner and campaign-manager routing to them. Existing workflow
    lore records the guide ownership.
  'on': '2026-12-21T05:28:43Z'
name: c016-e004-world-manager-owns-wanderer-records
origin: Developer (John Hoff), c016 e004 second review response
resolution: The integrated world-manager skill flavors already own wanderer record
  changes, with world-planner and campaign-manager routing to them. Existing workflow
  lore records the guide ownership.
status: noted
summary: 'The world-manager skill (both flavors) owns changes to wanderer records:
  create, update, enable, disable, delete, and assign or unassign regions, next to
  regions and lore. world-planner and campaign-manager route wanderer definition changes
  to world-manager in a planning session or a campaign encounter. The wanderer skill
  only reads its definition.'
updated_by: John Hoff
updated_on: '2026-12-21T05:28:44Z'
---

## Decision

Both world-manager templates gain a Wanderers section, next to regions and lore. It covers the `wanderer_*` record tools: create, update, get/list, enable, disable, delete, and assign or unassign region, each with its CLI fallback. world-planner and campaign-manager each get a line saying that wanderer definitions change through world-manager, during a developer-confirmed planning session or a campaign encounter (ruling `c016-e004-wanderer-definitions-change-in-planning-or-encounters`). The wanderer skill keeps only reading its definition during a run.

## Context

The second independent review of e004 returned REJECT. Ruling 2 puts wanderer record changes in planning sessions and encounters, but no skill template routes the wanderer mutation tools. That gap has existed since e001. The options were world-manager ownership within e004, splitting the work into a new e005, or a GM override. The developer chose world-manager ownership within e004, because wanderers are region-like definitions.

## Consequences

e004's plan adds the world-manager section (both flavors), the routing lines in world-planner and campaign-manager (both flavors), and tests pinning them. The templates are deployed by the developer.
