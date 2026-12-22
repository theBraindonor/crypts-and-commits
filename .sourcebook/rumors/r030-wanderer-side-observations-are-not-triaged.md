---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-22T20:28:02Z'
history: []
name: r030-wanderer-side-observations-are-not-triaged
origin: c021/e004, verifying travel unit-test-smells-20261222T195340Z, 2026-12-22
resolution: null
status: open
summary: A wanderer that notices something useful outside its defined findings can
  only write it in its travel, and planning never triages travels, so the observation
  is effectively lost. The first `unit-test-smells` run showed this with a possible
  weakness in a coupling test (r031).
updated_by: John Hoff
updated_on: '2026-12-22T20:28:02Z'
---

# Wanderer side observations are not triaged

## Observation

A wanderer's definition limits what it may offer as a quest. In its first run, `unit-test-smells` noticed a possible weakness that matched none of its three smells. It followed its definition: it logged the observation in the travel under "OUTSIDE THE THREE SMELLS (not offered)" and offered no quest.

Planning triages quests, rumors and rulings, but not travels, and a travel is archived from the start. The run's pull request text did not mention the observation either. It was found only because c021/e004 read the whole travel.

## Things planning should consider

- Keeping quests strict is deliberate: it keeps noise down. Any change should not turn side observations into weak quests.
- One option is to have a run list side observations in its final report and pull request text, so that the developer sees them and can ask for a rumor.
- Another is to accept the loss, since b025 already has every observed run reviewed together.
- It would affect every wanderer, so it probably belongs in the Wanderer Guide and skill rather than in one definition.
