---
archived: false
created_by: John Hoff
created_on: '2026-12-19T22:36:33Z'
depends_on:
- b016-wanderer-record-type
- b023-wanderer-guidance-consistency
name: b017-mutation-testing-wanderer
status: proposed
summary: Follow the read-only documentation consistency run (b022) with a mutation-testing
  wanderer. In its own worktree, temporarily mutate source and run unit tests to find
  surviving mutants and missing invariants. Offer one quest per meaningful test gap
  and publish only the travel and quests.
updated_by: John Hoff
updated_on: '2026-12-22T00:10:12Z'
---

## Goal

A mutation-testing wanderer, run autonomously in its own git worktree. Source: r015.

1. Create mutations of the source.
2. Run the unit tests; find surviving mutants and the invariants that reveal unit-testing gaps.
3. Make **no** source-control changes to code or tests; record each meaningful gap as a quest.
4. Commit only the resulting sourcebook changes and push them as a PR.

## Prerequisites

- b016 (wanderer type and skill), which brings in b014 (worktrees) and b015 (quests).

## Success conditions

- A wanderer record defining this workload, runnable end to end on this repository.
- Mutations never leak into commits (worktree reset before committing, or mutation work done in a disposable location).
- Findings are grouped and deduplicated: one gap yields one quest, not one quest per mutant.

## Open questions

- Tool choice (e.g. mutmut or cosmic-ray) versus agent-generated mutations; runtime cost; scoping by region or path.
