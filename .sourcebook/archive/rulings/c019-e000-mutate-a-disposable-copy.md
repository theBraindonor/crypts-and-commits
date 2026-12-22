---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:30Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'No lore, region or world change needed: mutant_check.py changes only a
    disposable copy and checks that the tests import it, and the mutation-testing
    wanderer definition sends every mutation through the script after a baseline.'
  'on': '2026-12-22T15:42:28Z'
name: c019-e000-mutate-a-disposable-copy
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: 'No lore, region or world change needed: mutant_check.py changes only
  a disposable copy and checks that the tests import it, and the mutation-testing
  wanderer definition sends every mutation through the script after a baseline.'
status: noted
summary: The mutation-testing wanderer applies mutations only to a disposable copy
  of the package, never to its worktree's tracked source. Each run first proves that
  the tests import the copy.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:34Z'
---

## Decision

Mutations are applied only to a disposable copy of the package, never to the wanderer worktree's tracked source.

## Context

The worktree runs `cac` from its own source. Mutating `core/` in place would also mutate the tool that manages the run's records, so a `cac` command or MCP server restart could write to the sourcebook with mutated code. The alternative was in-place mutation with a strict rule to restore the source before any `cac` call.

## Consequences

No mutation can leak into a commit. Each run must first prove that the tests import the copy; otherwise every mutant would falsely survive.
