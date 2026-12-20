---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:47:16Z'
encounter: e003-quest-skills-and-docs
history: []
name: c014-e003-quests-captured-by-wanderers-only
origin: Developer (GM), c014 e003 drafting session 2026-12-20
resolution: null
status: recorded
summary: 'Only wanderers capture quests. Until the wanderer skill exists (b016), no
  current skill captures quests as routine procedure: campaign and planning discoveries
  stay rumors. quest_create stays available for a future wanderer.'
updated_by: John Hoff
updated_on: '2026-12-20T16:47:16Z'
---

## Decision

Quests are captured only by wanderers. world-planner, campaign-manager and world-manager do not create quests as routine procedure. Campaign and planning discoveries are captured as rumors, and campaign-manager says so. The `quest_create` / `cac quest create` surface stays available, and b016 (the wanderer record type and skill) adds the wanderer capture procedure.

## Context

The e003 draft had to say who captures quests before any wanderer exists. The developer chose wanderers only, over also letting skills create a quest at the developer's explicit request.

## Consequences

- The campaign-manager templates state that discoveries are rumors, never quests. A test asserts they never instruct `quest_create`.
- The phase guides say quests come from wanderers.
- b016 must define wanderer capture procedure, including numbering on the wanderer's branch.
