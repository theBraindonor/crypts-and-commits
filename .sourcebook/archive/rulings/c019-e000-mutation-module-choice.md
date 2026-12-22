---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:19:35Z'
encounter: null
history:
- action: note
  by: John Hoff
  message: 'No lore, region or world change needed: the first run is done, on the
    developer''s choice of rumor, and the mutation-testing wanderer definition covers
    how later runs choose a module and what each travel records.'
  'on': '2026-12-22T15:42:30Z'
name: c019-e000-mutation-module-choice
origin: Developer (John Hoff), c019 campaign refinement, 2026-12-21
resolution: 'No lore, region or world change needed: the first run is done, on the
  developer''s choice of rumor, and the mutation-testing wanderer definition covers
  how later runs choose a module and what each travel records.'
status: noted
summary: The developer picks the module for the first mutation-testing run, a small
  one with its own test file. Later runs choose modules that earlier travels have
  not covered.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:35Z'
---

## Decision

The developer picks the module for the first run: a small one with its own test file, such as `rumor.py` or `travel.py`. Later runs choose modules that earlier travels have not covered.

## Context

b017 left the choice of module to each run. A known, small first target makes the first run easier to check.

## Consequences

The first run's request names its module. Each travel must record the modules it covered, so later runs can tell what is left.
