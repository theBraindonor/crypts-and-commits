---
archived: false
campaign: c025-delete-guard-and-recovery-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:42:42Z'
depends_on: []
name: b031-recovery-and-rebuild-test-gaps
status: vanquished
summary: 'Tests only: close the gaps found in `recovery` and index rebuilding by the
  second mutation-testing and unit-test-smells runs (q024-q027, q029, r032). Recovery
  could stop at the first file it cannot restore, skip Ctrl+C, or misreport a lost
  index without a failing test, and a failed rebuild could leave an empty index that
  reports fresh. Also removes an unrelated delete check from the orphan rebuild test.'
updated_by: John Hoff
updated_on: '2026-12-23T03:10:16Z'
---

# b031 Recovery and rebuild test gaps

## Goal

Make the tests fail when `cac.core.recovery` stops restoring or reporting correctly after a failed operation, and when a failed index rebuild is not rolled back. Remove one unrelated assertion from the orphan rebuild test.

## Rationale

The current code is correct. The wanderer runs of 2026-12-22 showed that it could regress without a failing test: each change behind q024-q027 and r032 passed the full suite. Recovery decides whether records and index rows survive a failed operation, so an unnoticed regression there could leave the sourcebook half-changed. q029 was found by reading the code; its assertion already broke the test once, in c008, when the delete guard changed on purpose.

## Scope

In `tests/core/test_recovery.py`:

- **q024:** recovery restores the remaining files after one file cannot be restored, and the error names every file that failed.
- **q025:** recovery also runs on `KeyboardInterrupt`, which still propagates.
- **q026:** an index that disappears during a failed operation is reported in the combined recovery error, both for an existing record and for a record created during the operation.
- **q027:** a snapshot format that disappears is reported as a `RecoveryError` naming the original error and the index key.

In `tests/core/test_index_snapshot.py`:

- **r032:** a failed rebuild keeps the earlier search rows as well as the earlier snapshot.
- **q029:** `test_rebuild_retains_orphan_encounters` creates its orphan by unlinking the campaign file and no longer asserts that the campaign delete is refused. `test_referrers.py` and `test_search_index.py` already cover the refusal.

Out of scope: source changes, and the other tests that the unit-test-smells log mentions without offering them.

## Decisions (planning 2026-12-22)

- **Order:** this goal does not depend on b025. The six wanderer runs are done, so no later run needs to rediscover these gaps.

## Success conditions

- The new and changed tests pass on the current code.
- With each change described in q024-q027 and r032 applied through `mutant_check.py`, at least one of these tests fails.
- The orphan rebuild test no longer uses `referrers` or `campaign.delete_campaign`.
- No source file changes.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level.
