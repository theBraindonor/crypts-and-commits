---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-19T20:45:18Z'
history: []
name: r015-mutation-testing-wanderer
origin: Developer (GM), bug-report branch session 2026-12-19, as the motivating example
  for wanderers (r013)
resolution: null
status: open
summary: 'First example wanderer: a mutation-testing workload that mutates source
  in a worktree, identifies invariants unit tests fail to catch, and reports the gaps
  as quests without committing code changes.'
updated_by: John Hoff
updated_on: '2026-12-19T20:45:18Z'
---

## Idea

A mutation-testing wanderer, run autonomously in its own git worktree:

1. Create mutations of the source.
2. Run the unit tests, and find surviving mutants and the invariants that show gaps in unit testing.
3. Make **no** source-control changes to code or tests. Record each meaningful gap as a quest (r014) instead.
4. Commit only the resulting sourcebook changes and push them as a PR.

## Depends on

r012 (worktree support), r013 (wanderer type and skill), r014 (quest type).

## Things planning should consider

- Tool choice (e.g. mutmut or cosmic-ray for Python) versus agent-generated mutations, plus runtime cost and how to scope by region or path.
- Mutations must never leak into commits: the worktree has to be reset before committing, or the work done somewhere disposable.
- Grouping and deduplicating findings so one gap yields one quest, not one quest per mutant.
