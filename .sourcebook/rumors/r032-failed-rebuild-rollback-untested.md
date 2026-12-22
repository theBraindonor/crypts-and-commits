---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:42:34Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-22T23:42:59Z'
name: r032-failed-rebuild-rollback-untested
origin: Planning session 2026-12-22, from a side observation in travel unit-test-smells-20261222T224732Z
  that was logged but not offered as a quest
resolution: null
status: promoted
summary: No test notices if a failed index rebuild is not rolled back. Removing the
  transaction start from `search_index.rebuild_index` passes the full suite, yet a
  rebuild that then fails could leave an empty search index that still reports as
  fresh. The current code is correct.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:59Z'
---

# Rollback of a failed index rebuild is untested

## Evidence

In `cac.core.search_index.rebuild_index`, replacing `conn.execute("BEGIN")` with `pass` survived the full suite (2148 passed). This was checked with `mutant_check.py check search_index --full` at dac14ca on 2026-12-22.

`tests/core/test_index_snapshot.py::test_failed_rebuild_keeps_prior_snapshot_transaction` is the test meant to protect this. It makes the second rebuild fail, then compares the snapshot rows and checks freshness. No source changes between the two rebuilds, so the snapshot rows are the same whether or not the rebuild was rolled back, and the test never checks the search rows.

## What would break unnoticed

From reading the code, not observed: by Python's default sqlite3 transaction rules, without `BEGIN` the drop and re-creation of the search table would commit at once, while the later inserts and the snapshot rewrite would roll back. The index would be empty but report fresh.

## Suggested test

Build the index with a known record, change a record, then make the next rebuild fail. Assert that a search hit from before the failure is still found and that the snapshot is unchanged. The index then correctly reports stale, because a record changed.
