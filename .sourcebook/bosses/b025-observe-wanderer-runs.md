---
archived: false
campaign: c023-observe-wanderer-runs
created_by: John Hoff
created_on: '2026-12-22T15:50:17Z'
depends_on:
- b026-unit-test-smell-wanderer
name: b025-observe-wanderer-runs
status: vanquished
summary: 'Review six completed wanderer runs together (developer and assistant), two
  each for documentation-consistency, mutation-testing and unit-test-smells. All six
  merged on 2026-12-22 (#62-#64, #66-#68); only the joint reviews remain. Observations
  about the wandering become rumors; the wanderers'' own findings stay quests. Repeat
  runs on the same module and runs outside auto mode are accepted as untested. Making
  wanderers more reliable is out of scope.'
updated_by: John Hoff
updated_on: '2026-12-23T00:08:57Z'
---

# b025 Observe wanderer runs over time

## Goal

Review several wanderer runs and report what we learn from them as new rumors. It is almost a wandering of its own, but a collaborative one: the developer and the assistant review each run together.

## Rationale

Making wanderers "more reliable" will take reports from the projects that use Crypts and Commits. Wanderers address friction in those projects, not necessarily in this one. This repository dogfoods CAC, so everything is tried here first. This goal is that first trial: observe and report, without promising fixes.

Promoted from r023 (four trial runs from one commit gave overlapping but different findings, and duplicate matching across runs was not shown) and r026 (the shared permission entries are untested outside auto mode). r026's other gap, batched checks, was fixed directly in the `mutation-testing` definition on 2026-12-22.

## Scope

- Joint reviews of the six runs below: what was useful, what was noise, and where the process got in the way. The runs made while each wanderer was being defined (c017, c019 and c021) do not count toward the six.
- Things to look for:
  - differences between objective and subjective findings;
  - overlap and variation between runs;
  - duplicate matching against quests that are already integrated;
  - a run choosing its own module.
- Each distinct observation about the wandering is captured as a rumor. The wanderers' own findings remain quests and are triaged as usual.

Out of scope: more runs, making wanderers more reliable, and fixing what the runs find. Reports from other projects that use CAC are separate rumors.

## Runs

All six are done and merged, before any campaign selected this goal. The first runs started from e2f3f96 and the second runs from 1069855.

| Wanderer | First run | Second run |
| --- | --- | --- |
| `documentation-consistency` | travel `documentation-consistency-20261222T205650Z`, #62, quests q020-q022 | travel `documentation-consistency-20261222T224708Z`, #66, quest q028; recognized q020-q022 as duplicates |
| `mutation-testing` | travel `mutation-testing-20261222T205634Z`, #64, chose `referrers`, quests q014-q019 | travel `mutation-testing-20261222T224726Z`, #68, chose `recovery`, quests q024-q027 |
| `unit-test-smells` | travel `unit-test-smells-20261222T205717Z`, #63, chose `campaign_bosses`, quest q023 | travel `unit-test-smells-20261222T224732Z`, #67, chose `index_snapshot`, quest q029 |

Both rounds ran in parallel and their quest numbers collided. Planning renumbered q020-q023 after the first round, and q028 and q029 (both originally q024) after the second, so the travels name the old numbers.

## Known leads for the reviews

- The second unit-test-smells run logged a weak rebuild test but did not offer it, because it fits none of its three smells. Planning confirmed the gap and captured it as r032. r030 raised the same kind of problem earlier: observations that stay in a travel are not triaged.

## Decisions (planning 2026-12-22)

- The goal is to observe and report, not to improve reliability.
- b026 came first, so the runs give a mix of subjective and objective results.
- **Six runs accepted:** the plan was for the developer to name `referrers` and `campaign_bosses` for the second mutation-testing and unit-test-smells runs, with the mutation-testing run outside auto mode. No module was named, so both chose new ones, and the log does not state the permission mode. The developer accepted the six runs as they are.
- **Left untested by that decision:** whether a repeat run on the same module finds the same gaps and recognizes the earlier quests, and whether the shared permission entries work outside auto mode. Duplicate matching was shown only for `documentation-consistency`.

## Success conditions

- Each of the six runs was reviewed by the developer and the assistant together.
- Each distinct observation is captured as a rumor. A run with nothing to report still counts.

## Open questions

None at goal level.
