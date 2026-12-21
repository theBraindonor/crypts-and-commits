---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T06:33:48Z'
history: []
name: q002-limit-phase-guide-rumor-capture-to-non-wanderer-work
origin: documentation-consistency wanderer run documentation-consistency-20261221T063228Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T063228Z
status: open
summary: Both phase guides say any skill captures rumors, while the Wanderer Guide
  and both wanderer templates restrict runs to quests.
updated_by: John Hoff
updated_on: '2026-12-21T06:33:48Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md:537-545,701-704` and `packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md:560-568` say “Any skill captures rumors”. The planning handoff repeats the claim for “whatever branch the work happens”. Both ownership sections list Wanderer as a skill.
- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:31-34` says “Wanderers capture quests, never rumors or rulings.” Both packaged templates repeat this at `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md:154-155` and `packages/crypts-and-commits/src/cac/core/templates/skills/codex/wanderer/SKILL.md:154-155`.

Qualify the phase-guide capture rule so an agent reading either guide gets the same answer about where to record a finding from a wanderer run.

## Rule owner

`wanderer-guide.md` owns capture eligibility during a run. `development-workflow.md` owns shared capture procedure and `planning-workflow.md` mirrors it and owns subsequent triage. The skill tests cover the wanderer templates' quest tooling and the campaign template's prohibition on quest capture, but do not check the universal rumor wording in the phase guides.
