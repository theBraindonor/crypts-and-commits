---
archived: false
created_by: John Hoff
created_on: '2026-12-22T15:50:17Z'
depends_on:
- b026-unit-test-smell-wanderer
name: b025-observe-wanderer-runs
status: available
summary: Observe six wanderer runs, two each for documentation-consistency, mutation-testing
  and unit-test-smells, and review each one together (developer and assistant). The
  three first runs merged on 2026-12-22 (#62-#64) and await review; three second runs
  remain, before b029 and b030 fix what the first runs found. Observations about the
  wandering become rumors; the wanderers' own findings stay quests. Making wanderers
  more reliable is out of scope.
updated_by: John Hoff
updated_on: '2026-12-22T22:43:04Z'
---

# b025 Observe wanderer runs over time

## Goal

Reserve several wanderer runs, spread over time, and report what we learn from them as new rumors. It is almost a wandering of its own, but a collaborative one: the developer and the assistant review each run together.

## Rationale

Making wanderers "more reliable" will take reports from the projects that use Crypts and Commits. Wanderers address friction in those projects, not necessarily in this one. This repository dogfoods CAC, so everything is tried here first. This goal is that first trial: observe and report, without promising fixes.

Promoted from r023 (four trial runs from one commit gave overlapping but different findings, and duplicate matching across runs was not shown) and r026 (the shared permission entries are untested outside auto mode). r026's other gap, batched checks, was fixed directly in the `mutation-testing` definition on 2026-12-22.

## Scope

- Six runs: two each of the `documentation-consistency`, `mutation-testing` and `unit-test-smells` wanderers. The runs made while each wanderer was being defined (c017, c019 and c021) do not count toward the six.
- After each run, a joint review of what was useful, what was noise, and where the process got in the way.
- Things to watch for:
  - differences between objective and subjective findings;
  - overlap and variation between runs;
  - duplicate matching against quests that are already integrated;
  - a run choosing its own module;
  - permissions outside auto mode, with one command per check.
- Each distinct observation about the wandering is captured as a rumor. The wanderers' own findings remain quests and are triaged as usual.

Out of scope: making wanderers more reliable, and fixing what the runs find. Reports from other projects that use CAC are separate rumors.

## Runs

The first runs were made before any campaign selected this goal. All three started from e2f3f96, and their quests are merged. Planning on 2026-12-22 counted them toward the six. Their joint reviews are still to be done, in the campaign.

| Wanderer | First run (done) | Second run (to do) |
| --- | --- | --- |
| `documentation-consistency` | travel `documentation-consistency-20261222T205650Z`, #62, quests q020-q022 | run as usual |
| `mutation-testing` | travel `mutation-testing-20261222T205634Z`, #64, chose `referrers`, quests q014-q019 | developer names `referrers`; outside auto mode |
| `unit-test-smells` | travel `unit-test-smells-20261222T205717Z`, #63, chose `campaign_bosses`, quest q023 | developer names `campaign_bosses` |

The first runs worked in parallel and all numbered their quests from q014. Planning renumbered four of them, so the travels name the old numbers for q020-q023.

## Decisions (planning 2026-12-22)

- The goal is to observe and report, not to improve reliability.
- b026 comes first, so the runs give a mix of subjective and objective results.
- **Runs:** six, two for each wanderer. The developer starts each one, with no fixed schedule. For each wanderer, the first run's quests are merged before its second run, so duplicate matching is tested. At least one mutation-testing run is outside auto mode; the first run's log does not say, so this falls to the second.
- **Modules:** `mutation-testing` and `unit-test-smells` normally choose a module they have not covered, so two unguided runs would look at different code and show neither duplicates nor variation. Each of these two wanderers chose its own module for its first run. For the second run the developer names that same module.
- **Fixes wait:** b029 and b030 fix what the first runs found, so both depend on this goal. Fixing sooner would leave the second runs nothing to rediscover.
- **Synchronization:** the second runs start after this planning session's changes are merged, so they search the renumbered and promoted quests.
- **Between runs:** the campaign is paused so other work can continue, since a checkout can have only one open campaign. Accepted cost: its rumors stay on the campaign branch until that branch is merged.

## Success conditions

- The six runs are done, and each was reviewed by the developer and the assistant together.
- Each distinct observation is captured as a rumor. A run with nothing to report still counts.

## Open questions

None at goal level.
