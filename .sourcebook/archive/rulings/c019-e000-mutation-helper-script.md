---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:33Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'No lore, region or world change needed for the decision to build the script:
    mutant_check.py exists with its own tests, is described in CLAUDE.md, and the
    mutation-testing wanderer definition requires it while leaving the choice of mutations
    to the agent.'
  'on': '2026-12-22T15:42:29Z'
name: c019-e000-mutation-helper-script
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: 'No lore, region or world change needed for the decision to build the
  script: mutant_check.py exists with its own tests, is described in CLAUDE.md, and
  the mutation-testing wanderer definition requires it while leaving the choice of
  mutations to the agent.'
status: noted
summary: The mutation-testing wanderer gets a small helper script that makes the copy,
  applies one mutation, runs the tests and reports the result. The agent still decides
  what to mutate.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:34Z'
---

## Decision

Build a small helper script that makes the disposable copy, applies one mutation, runs the tests and reports killed or survived. The agent still decides what to mutate.

## Context

Without a script, each run would improvise its own copy, edit and test commands, and an unattended run would need general edit and shell permissions.

## Consequences

Runs are more consistent, and a single command can be pre-approved. The script is code to build, test and maintain, so it gets its own encounter before the wanderer's definition.
