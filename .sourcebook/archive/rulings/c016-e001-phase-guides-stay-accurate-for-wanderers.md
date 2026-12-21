---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T02:44:20Z'
encounter: e001-core-wanderer-record-type
history:
- action: note
  by: John Hoff
  message: Both integrated phase guides describe the wanderer record and region relationship.
    The Wanderer Guide owns wanderer procedure, as recorded in the existing workflow
    source-of-truth lore.
  'on': '2026-12-21T05:28:00Z'
name: c016-e001-phase-guides-stay-accurate-for-wanderers
origin: Developer (GM), c016 e001 review response, 2026-12-20, after the independent
  review returned REJECT / REVISE under workflow-doc-source-of-truth
resolution: Both integrated phase guides describe the wanderer record and region relationship.
  The Wanderer Guide owns wanderer procedure, as recorded in the existing workflow
  source-of-truth lore.
status: noted
summary: 'Clarifies c016-e001-wanderer-record-shape item 7: the phase guides get no
  wanderer procedure or semantics section, but their factual statements stay accurate.
  e001 updates both planning-workflow.md and development-workflow.md in sync: the
  record-type count and table gain Wanderer, Connections gains the wanderer-to-region
  link, and the region-referrer sentence includes wanderers.'
updated_by: John Hoff
updated_on: '2026-12-21T05:28:01Z'
---

## Decision

Ruling c016-e001-wanderer-record-shape item 7 ("wanderers themselves do not directly need to be addressed in the planning workflow") means no wanderer procedure or semantics section in the phase guides. It does not mean leaving the guides' existing factual statements wrong. e001 therefore makes factual-accuracy updates, in sync, in both `planning-workflow.md` and `development-workflow.md`:

- "Domain model at a glance": "Nine record types" and a Wanderer row in the table.
- Connections: the one-directional wanderer-to-region link (recorded only on the wanderer), alongside the encounter `regions` bullet.
- The region-referrer sentence: a region is also referenced by wanderers' `regions`.

## Context

The independent review of e001 returned REJECT / REVISE under `workflow-doc-source-of-truth`: step 9 claimed the phase guides do not enumerate delete referrers, but both guides list region referrers, count and tabulate the record types, and list every cross-type connection, all of which e001 would make inaccurate. The main thread proposed these minimal updates and asked whether ruling item 7 allowed them; the developer directed the revision.

## Consequences

- e001 step 9 is revised to include the updates above, plus `cac wanderer delete` in tool-reference's Deletion confirmation list, explicit `index_search` description/help updates for the `wanderer` type, and rewording the `CLAUDE.md` "later goal" statement.
- Wanderer procedure documentation still arrives with the skill in e003.
