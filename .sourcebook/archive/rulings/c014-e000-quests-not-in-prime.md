---
archived: true
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:00:39Z'
encounter: null
history:
- action: canonize
  by: John Hoff
  message: 'Planning 2026-12-20: the world summary''s new Quest entry states that
    quests are triaged on the planning branch alongside rumors and are not part of
    prime.'
  'on': '2026-12-20T17:09:38Z'
name: c014-e000-quests-not-in-prime
origin: Developer (GM), c014 opening session 2026-12-20, answering b015 open question
  3
resolution: 'Planning 2026-12-20: the world summary''s new Quest entry states that
  quests are triaged on the planning branch alongside rumors and are not part of prime.'
status: canonized
summary: 'Quests are not part of the prime bundle, matching rumors: they are a planning-time
  backlog found through quest_list and index_search during planning, not execution-time
  context.'
updated_by: John Hoff
updated_on: '2026-12-20T17:09:45Z'
---

## Decision

Quests do not appear in `prime_get` / `cac prime get`, in any form: no summaries and no count.

## Context

b015 open question 3 asked whether quests should be exposed in prime. Rumors are not. The developer chose the recommended option to match rumors.

## Consequences

- No change to `core/prime.py` for quests.
- Quests are discovered during planning through `quest_list` and through `index_search` (quest becomes a search object type).
