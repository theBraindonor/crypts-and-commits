---
archived: true
campaign: c026-wanderer-memory
created_by: John Hoff
created_on: '2026-12-23T03:23:35Z'
encounter: e001-wanderer-memory
history:
- action: note
  by: John Hoff
  message: No further world update is needed. c026/e001 already updated documentation-consistency,
    mutation-testing and unit-test-smells, and all three now name the memory as something
    that persists. The general rule that a memory is always allowed is in the Wanderer
    Guide.
  'on': '2026-12-23T04:14:17Z'
name: c026-e001-update-wanderer-definitions-for-memory
origin: Developer (GM), reply to the c026/e001 draft handoff, 2026-12-22
resolution: No further world update is needed. c026/e001 already updated documentation-consistency,
  mutation-testing and unit-test-smells, and all three now name the memory as something
  that persists. The general rule that a memory is always allowed is in the Wanderer
  Guide.
status: noted
summary: The three existing wanderer definitions are updated in c026/e001 so that
  they allow the wanderer's memory, instead of relying only on the Wanderer Guide's
  rule that the memory is always allowed.
updated_by: John Hoff
updated_on: '2026-12-23T04:14:22Z'
---

# Update the wanderer definitions for memory

## Decision

c026/e001 also updates `documentation-consistency`, `mutation-testing` and `unit-test-smells` so that their text allows the wanderer's memory.

## Context

All three say that only the run's travel and any quests persist, which forbids saving a memory if read literally. The draft already had the Wanderer Guide state that a memory is not part of the definition and is always allowed. The campaign had listed definition changes as out of scope. The assistant recommended updating them, because the developer will run these wanderers next.

## Consequences

- The campaign's scope now includes this one change to the definitions. Other changes to them stay out of scope.
- The guide's rule stays, because definitions in other projects may not mention the memory.
