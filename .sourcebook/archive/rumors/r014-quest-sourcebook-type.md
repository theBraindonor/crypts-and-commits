---
archived: true
boss: b015-quest-record-type
created_by: John Hoff
created_on: '2026-12-19T20:45:13Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b015 as a distinct record type, per the
    developer''s preference.'
  'on': '2026-12-19T22:36:46Z'
name: r014-quest-sourcebook-type
origin: Developer (GM), bug-report branch session 2026-12-19, alongside the wanderer
  idea (r013)
resolution: 'Planning 2026-12-19: promoted to b015 as a distinct record type, per
  the developer''s preference.'
status: promoted
summary: 'Add a quest record type: backlog notes offered by wanderers (rather than
  rumors logged by the GM during campaigns), triaged during planning and promotable
  to bosses the same way rumors are.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:55Z'
---

## Idea

Wanderers (r013) should report what they find as **quests**, a new record type, instead of rumors. The distinction is in the narrative: the GM logs rumors during campaigns, while wanderers offer quests in the wider world.

## Behavior sketch

- Modeled on rumors: required summary, origin (which wanderer and which run), and a body with the evidence. For mutation testing that would be the mutant, the surviving invariant and where coverage is missing.
- Triaged during planning by world-planner, like rumors: promote to a boss, dismiss with a reason, reopen, archive. No delete.
- Promotion links a quest to an unassigned proposed/available boss, the same way rumor promotion works.

## Things planning should consider

- Whether quests are a separate type or a subtype/variant of rumors. The developer prefers a distinct type.
- Lifecycle and statuses, history messages, the archive location, numbering (`qNNN`?) and short references, renumbering after branch collisions, and a search index object type.
- Whether a quest records which wanderer offered it, and whether that link is validated.
- Prime exposure: rumors are not in prime today; decide whether quests should be.
- Skills: wanderers create quests; world-planner triages them. Packaged docs and MCP/CLI parity.
