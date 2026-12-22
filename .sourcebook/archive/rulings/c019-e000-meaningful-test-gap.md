---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:37Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'No lore, region or world change needed: the mutation-testing wanderer
    definition sets this bar in its Process and Outcome sections, and the rule applies
    only to that wanderer.'
  'on': '2026-12-22T15:42:26Z'
name: c019-e000-meaningful-test-gap
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: 'No lore, region or world change needed: the mutation-testing wanderer
  definition sets this bar in its Process and Outcome sections, and the rule applies
  only to that wanderer.'
status: noted
summary: A mutation-testing quest needs a confirmed survivor that breaks behavior
  a user or a record would notice. Mutants that change nothing observable, or only
  message wording, are logged on the travel and never become quests.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:32Z'
---

## Decision

A quest needs a confirmed survivor that breaks behavior a user or a record would notice, such as a skipped guard or a wrong status change. Mutants that change nothing observable, or only message wording, are logged on the travel and never become quests.

## Context

b017 asks for one quest per meaningful test gap but did not define meaningful. Surviving mutants often include equivalent or cosmetic changes.

## Consequences

The wanderer's definition states this bar. Triage sees fewer low-value quests, and the travel still shows what was discarded.
