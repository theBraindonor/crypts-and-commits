---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:41:44Z'
encounter: e003-define-unit-test-smell-wanderer
history: []
name: c021-e003-overcoverage-is-a-third-smell
origin: Developer (John Hoff), feedback on the c021/e003 draft before its independent
  review, 2026-12-22
resolution: null
status: recorded
summary: 'The unit test smell wanderer also looks for overcoverage: a section of code
  with too many tests, some of which overlap. This adds a third kind of finding to
  the two listed in b026 (mocking and integration drift).'
updated_by: John Hoff
updated_on: '2026-12-22T19:41:44Z'
---

## Decision

Overcoverage is a smell the wanderer looks for: a section of code may have too many tests covering it, and those tests may overlap.

## Context

b026 lists two kinds of finding, mocking and integration drift. The developer raised this third kind while reading the c021/e003 draft, which defines the wanderer.

## Consequences

b026's design is frozen, so its wording stays as it is and this ruling records the wider scope. b026's rule that a finding needs a concrete consequence with evidence applies to this kind too. The exact criteria are set in the wanderer definition in c021/e003.
