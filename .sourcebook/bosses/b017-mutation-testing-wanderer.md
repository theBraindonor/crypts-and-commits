---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-19T22:36:33Z'
depends_on:
- b016-wanderer-record-type
- b023-wanderer-guidance-consistency
name: b017-mutation-testing-wanderer
status: vanquished
summary: Follow the read-only documentation consistency run (b022) with a mutation-testing
  wanderer. In its own worktree, the agent temporarily mutates one or a few core modules
  per run, runs the matching test module, and confirms survivors with the full suite
  to find missing invariants. Offer one quest per meaningful test gap and publish
  only the travel and quests.
updated_by: John Hoff
updated_on: '2026-12-22T15:36:58Z'
---

## Goal

A mutation-testing wanderer, run autonomously in its own git worktree. Source: r015.

1. Create mutations of the source.
2. Run the unit tests; find surviving mutants and the invariants that reveal unit-testing gaps.
3. Make **no** source-control changes to code or tests; record each meaningful gap as a quest.
4. Commit only the resulting sourcebook changes and push them as a PR.

## Prerequisites

- b016 (wanderer type and skill), which brings in b014 (worktrees) and b015 (quests). Completed by c016.
- b023 (wanderer guidance consistency: leftover-run check, stop conditions and pre-approvals). Completed by c018.

## Decisions (planning 2026-12-21)

- **Mutations:** written by the agent, not a mutation tool such as mutmut or cosmic-ray. This adds no dependency and lets the agent target meaningful invariants. Accepted tradeoff: runs are less repeatable and produce no mutation score.
- **Scope:** one or a few `core/` modules per run, chosen by the run and recorded in its travel.
- **Runtime:** run the matching test module for each mutant, then the full suite only on survivors, to confirm the gap is real. Cap the number of mutants per run; the exact cap is settled in encounter design. Measured 2026-12-21: the full suite (2,058 tests) takes about 4 minutes, `tests/core/test_quest.py` about 11 seconds.
- **Order:** a live documentation-consistency run should come before this goal's campaign, because no live run has yet exercised c018's leftover-run check and narrowed permissions. This is a recommended order, not a formal dependency.

## Success conditions

- A wanderer record defining this workload, runnable end to end on this repository.
- Mutations never leak into commits (worktree reset before committing, or mutation work done in a disposable location).
- Findings are grouped and deduplicated: one gap yields one quest, not one quest per mutant.
- Each reported survivor was confirmed against the full suite, and the travel records the modules covered.

## Open questions

None at goal level; the mutant cap and how mutations are isolated from commits are encounter-design choices.
