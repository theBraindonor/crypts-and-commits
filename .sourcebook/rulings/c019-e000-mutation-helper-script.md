---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:33Z'
encounter: null
history: []
name: c019-e000-mutation-helper-script
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: null
status: recorded
summary: The mutation-testing wanderer gets a small helper script that makes the copy,
  applies one mutation, runs the tests and reports the result. The agent still decides
  what to mutate.
updated_by: John Hoff
updated_on: '2026-12-22T05:19:33Z'
---

## Decision

Build a small helper script that makes the disposable copy, applies one mutation, runs the tests and reports killed or survived. The agent still decides what to mutate.

## Context

Without a script, each run would improvise its own copy, edit and test commands, and an unattended run would need general edit and shell permissions.

## Consequences

Runs are more consistent, and a single command can be pre-approved. The script is code to build, test and maintain, so it gets its own encounter before the wanderer's definition.
