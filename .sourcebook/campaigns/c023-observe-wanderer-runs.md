---
archived: false
bosses:
- b025-observe-wanderer-runs
created_by: John Hoff
created_on: '2026-12-22T23:48:23Z'
name: c023-observe-wanderer-runs
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T23:48:23Z'
---

# c023 Observe wanderer runs

## Objective

Achieve b025: the developer and the assistant review the six completed wanderer runs together, and each distinct observation about the wandering becomes a rumor.

## Approach

One scripted encounter covers all six runs, because the work is a single conversation and its last part compares the runs with each other.

1. Review the runs wanderer by wanderer, two at a time: `documentation-consistency`, `mutation-testing`, then `unit-test-smells`. For each pair, the assistant reads both travels and their quests and summarizes what the runs found, what planning did with it, and where the process got in the way. The developer says what was useful and what was noise.
2. Compare across the wanderers: objective and subjective findings, overlap and variation, duplicate matching, and how a run chooses its own module. Look again at the dismissed r030 in light of r032.
3. Agree on each observation with the developer, then capture it as a rumor. A run with nothing to report still counts.

## Boundaries

- No new wanderer runs, no changes to wanderer definitions, guides, skills or code, and no fixes for what the runs found.
- The runs' quests are already triaged and stay as they are.
- Rumors are captured here and triaged in the next planning session.

## Success conditions

- Each of the six runs was reviewed by the developer and the assistant together.
- Each distinct observation agreed with the developer is captured as a rumor.
- What the accepted runs left untested stays stated: repeat runs on the same module, and wanderer runs outside auto mode.
