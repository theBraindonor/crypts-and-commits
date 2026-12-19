---
archived: false
created_by: John Hoff
created_on: '2026-12-19T22:36:33Z'
depends_on:
- b016-wanderer-record-type
name: b017-mutation-testing-wanderer
status: proposed
summary: 'First wanderer: mutation testing run autonomously in its own worktree. Mutate
  source, run the unit tests, find surviving mutants and the invariants tests miss,
  record each meaningful gap as a quest, make no code or test changes, and push only
  the sourcebook changes as a PR.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:39Z'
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
