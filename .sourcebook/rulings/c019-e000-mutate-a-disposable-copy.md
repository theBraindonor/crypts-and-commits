---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:30Z'
encounter: null
history: []
name: c019-e000-mutate-a-disposable-copy
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: null
status: recorded
summary: The mutation-testing wanderer applies mutations only to a disposable copy
  of the package, never to its worktree's tracked source. Each run first proves that
  the tests import the copy.
updated_by: John Hoff
updated_on: '2026-12-22T05:19:30Z'
---

## Decision

Mutations are applied only to a disposable copy of the package, never to the wanderer worktree's tracked source.

## Context

The worktree runs `cac` from its own source. Mutating `core/` in place would also mutate the tool that manages the run's records, so a `cac` command or MCP server restart could write to the sourcebook with mutated code. The alternative was in-place mutation with a strict rule to restore the source before any `cac` call.

## Consequences

No mutation can leak into a commit. Each run must first prove that the tests import the copy; otherwise every mutant would falsely survive.
