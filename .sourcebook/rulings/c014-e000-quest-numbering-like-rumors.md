---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:00:37Z'
encounter: null
history: []
name: c014-e000-quest-numbering-like-rumors
origin: Developer (GM), c014 opening session 2026-12-20, answering b015 open question
  1
resolution: null
status: recorded
summary: Quests use qNNN-slug numbered names with qNNN short references, numbers allocated
  by skills as numeric max+1 over the archive-inclusive inventory, and a quest_renumber
  tool on the planning branch for branch collisions (open or dismissed quests only;
  promoted numbers are settled), mirroring rumors.
updated_by: John Hoff
updated_on: '2026-12-20T16:00:37Z'
---

## Decision

Quests are numbered exactly like rumors:

- Canonical names are `qNNN-slug`; every existing-quest input accepts the `qNNN` short reference (exact canonical names win, archived records included, ambiguity rejected).
- Core never allocates numbers. Skills allocate numeric max+1 over the complete archive-inclusive quest inventory.
- Collisions after branch integration are fixed on the `planning_branch` with a `quest_renumber` tool (and `cac quest renumber`), which accepts open or dismissed quests only. Promoted quest numbers are settled.

## Context

b015 open question 1 asked about numbering, short references and renumbering. The developer chose the recommended option to mirror rumors.

## Consequences

- `references.py` gains a quest inventory and `qNNN` resolution.
- MCP/CLI parity includes renumber.
- world-planner owns quest renumbering during planning triage, alongside rumor renumbering.
