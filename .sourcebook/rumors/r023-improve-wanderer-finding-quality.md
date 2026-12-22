---
archived: false
boss: b025-observe-wanderer-runs
created_by: John Hoff
created_on: '2026-12-21T23:51:11Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b025, which observes several runs over
    time and reports back as rumors. Improving reliability waits for reports from
    the projects that use CAC.'
  'on': '2026-12-22T15:50:34Z'
name: r023-improve-wanderer-finding-quality
origin: Ruling c017-e002-autonomy-first (developer deferred output improvements at
  c017 closeout); captured in the 2026-12-21 planning session
resolution: 'Planning 2026-12-22: promoted to b025, which observes several runs over
  time and reports back as rumors. Improving reliability waits for reports from the
  projects that use CAC.'
status: promoted
summary: 'Improve the quality of wanderer findings. c017 proved that a long-lived
  worktree can support repeated autonomous runs but deferred output quality: four
  trial runs from the same commit returned overlapping but different findings, so
  a single run does not surface everything in its scope.'
updated_by: John Hoff
updated_on: '2026-12-22T15:50:34Z'
---

## Observation

The c017 trial validated autonomy: a long-lived worktree can be reused for repeated maintenance runs. The developer accepted the limits recorded in c017/e002 and deferred improving the quality of the output (ruling c017-e002-autonomy-first).

Evidence from the four `documentation-consistency` trial runs, all from baseline c775da9 with the same definition:

- They offered 11 quests in total (PRs #38 to #41), and different runs reported different findings. Only the three from PR #41 were integrated.
- PR #40 and PR #41 both reported the missing bootstrap exclusions and the missing `cac docs get` pre-approval.
- PR #38 and PR #39 reported points the integrated run did not, such as handling of a run whose publication failed.
- No trial ran against already integrated quests, so deduplication across runs is not demonstrated.

## Things planning should consider

- What "better" means: coverage, consistency between runs, severity, or usefulness of each finding.
- Whether the fix belongs in a wanderer's definition, the wanderer skill and guide, or both.
- Whether a later run against integrated quests should come first, to test deduplication.
