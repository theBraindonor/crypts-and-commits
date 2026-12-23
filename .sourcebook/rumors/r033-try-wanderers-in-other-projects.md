---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-23T00:06:21Z'
history: []
name: r033-try-wanderers-in-other-projects
origin: Developer (GM) and assistant, joint review of six wanderer runs in c023/e001,
  2026-12-22
resolution: null
status: open
summary: Wanderers worked smoothly in this repository and feel nearly ready for the
  developer's other projects. Release them after b029 fixes the setup gap, then collect
  reports from those projects on how setup, prompts and findings work there.
updated_by: John Hoff
updated_on: '2026-12-23T00:06:21Z'
---

# Try wanderers in other projects

## Observation

All six reviewed runs executed as the developer wanted, without interruption. A big question was how wandering would fit a system that deliberately encourages user prompts. It fit: "Run wanderer NAME" is one approval that covers a run through to opening its pull request, and the developer's decisions come afterwards, when merging it and in planning triage. The three definitions were deliberately loose and simple, and that was enough.

All 16 quests from the six runs were promoted, to b029, b030 and b031. The developer considers the feature nearly ready to release into their other projects.

## Limits of the evidence

- Every run was in this repository, which knows CAC well.
- Running outside auto mode was not demonstrated, because the logs do not record the permission mode.
- No run repeated an earlier run's module, so only `documentation-consistency` showed that it recognizes its own earlier findings.

## Things planning should consider

- Finish b029 first. Its q021 is the setup gap a new project is most likely to hit: setup does not notice that the wanderer's definition has not reached the merge target.
- The latest release is 0.4.0, which came before the quest, wanderer and travel records, so this needs a new release.
- How reports from other projects come back here. b025 expects them as separate rumors.
- What to ask those projects: how setup went, whether prompts interrupted a run, and whether the findings were useful.
