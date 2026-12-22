---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:40Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'No lore, region or world change needed: the mutation-testing wanderer
    definition sets the cap of 20 and limits full checks to survivors that break noticeable
    behavior, and mutant_check.py splits the full suite into parallel parts.'
  'on': '2026-12-22T15:42:27Z'
name: c019-e000-mutant-cap-twenty
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: 'No lore, region or world change needed: the mutation-testing wanderer
  definition sets the cap of 20 and limits full checks to survivors that break noticeable
  behavior, and mutant_check.py splits the full suite into parallel parts.'
status: noted
summary: A mutation-testing run tries at most 20 mutants. The full-suite check runs
  only on survivors that look like meaningful gaps, with the suite split into parts
  that run at the same time.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:33Z'
---

## Decision

A run tries at most 20 mutants.

## Context

The developer first lowered the proposed cap from 20 to 10 to keep runs short until the wanderer has earned confidence. They returned it to 20 after hearing how survivor checks would run: the full suite (about 4 minutes when run whole) is split into parts that run at the same time, and only survivors that look like meaningful gaps are checked against it.

## Consequences

Run time depends mostly on how many survivors need the full-suite check, so the helper script must support the split.
