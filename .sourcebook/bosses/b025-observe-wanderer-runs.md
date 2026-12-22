---
archived: false
created_by: John Hoff
created_on: '2026-12-22T15:50:17Z'
depends_on:
- b026-unit-test-smell-wanderer
name: b025-observe-wanderer-runs
status: available
summary: 'Reserve six wanderer runs over time, two each for the documentation-consistency,
  mutation-testing and unit test smell wanderers, and review each one together (developer
  and assistant). Observations about the wandering itself are captured as new rumors;
  the wanderers'' own findings stay quests. Making wanderers more reliable is out
  of scope: that needs reports from the projects that use CAC. Depends on b026, so
  the mix includes subjective findings.'
updated_by: John Hoff
updated_on: '2026-12-22T20:40:57Z'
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

## Decisions (planning 2026-12-22)

- The goal is to observe and report, not to improve reliability.
- b026 comes first, so the runs give a mix of subjective and objective results.
- **Runs:** six, two for each wanderer. The developer starts each one, with no fixed schedule. For each wanderer, the first run's quests are merged before its second run, so duplicate matching is tested. At least one mutation-testing run is outside auto mode.
- **Modules:** `mutation-testing` and `unit-test-smells` normally choose a module they have not covered, so two unguided runs would look at different code and show neither duplicates nor variation. For each of these two wanderers, the developer names no module for the first run, so it chooses its own. For the second run the developer names that same module, before anything the first run reported is fixed. If the first run offers no quests, the second still shows variation, but not duplicate matching.
- **Between runs:** the campaign is paused so other work can continue, since a checkout can have only one open campaign. Accepted cost: its rumors stay on the campaign branch until that branch is merged.

## Success conditions

- The six runs are done, and each was reviewed by the developer and the assistant together.
- Each distinct observation is captured as a rumor. A run with nothing to report still counts.

## Open questions

None at goal level.
