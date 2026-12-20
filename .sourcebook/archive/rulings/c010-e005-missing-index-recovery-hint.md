---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T01:44:11Z'
encounter: e005-agents-rebuild-index
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: implemented in code and docs in c010/e005
    (recovery points at cac index rebuild; missing index carries a recovery diagnostic).
    No lore, region or world change needed.'
  'on': '2026-12-20T02:36:45Z'
name: c010-e005-missing-index-recovery-hint
origin: Developer (John Hoff), c010/e005 drafting, 2026-12-19
resolution: 'Planning session 2026-12-19: implemented in code and docs in c010/e005
  (recovery points at cac index rebuild; missing index carries a recovery diagnostic).
  No lore, region or world change needed.'
status: noted
summary: 'b010 open question settled: the stale `recovery` text is reworded to point
  at `cac index rebuild`, and a missing index (built=false) gains the same kind of
  `recovery` diagnostic in index_status and index_search. prime_get gets no index-freshness
  hint.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:58Z'
---

## Decision

b010 asked whether `index_status` or `prime_get` should give an explicit hint when the index is stale.

- The stale diagnostic's `recovery` text is reworded from "Ask the developer…" to point at `cac index rebuild`.
- A missing index gains a `recovery` diagnostic too (`code: "missing_index"`):
  - `index_status` with `freshness: "missing"`;
  - `index_search` with `built: false`.

  The field is additive and documented in `tool-reference.md`.
- `prime_get` is unchanged. It gets no index-freshness hint, which would cost a freshness check on every orientation and change the prime contract and budget.

## Context

The developer chose the recommended option, "Also hint when missing", while e005 was being scoped.
