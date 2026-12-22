---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:01:23Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-22T23:42:54Z'
name: q026-recovery-disappeared-index-report-untested
origin: mutation-testing wanderer run mutation-testing-20261222T224726Z at 1069855
resolution: null
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: mutation-testing-20261222T224726Z
status: promoted
summary: No test removes the search index during an operation that then fails. Ignoring
  the missing index, reporting it only for records that already had rows, or losing
  the combined recovery error all pass the full suite.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:54Z'
wanderer: mutation-testing
---

# Recovery when the index has disappeared is untested

Module: `cac.core.recovery`. Functions: `Recovery._restore_index` and `Recovery.__exit__`.

## Mutants

Each was tried alone. Module tests: survived (2 passed). Full suite: survived (2148 passed).

1. `_restore_index`, the guard is disabled:
   - Original: `if self.rows or self.snapshot is not None:`
   - Replacement: `if False:`
2. `_restore_index`, the guard ignores the snapshot:
   - Original: `if self.rows or self.snapshot is not None:`
   - Replacement: `if self.rows:`
3. `__exit__`, the guard's error is no longer collected:
   - Original: `except (sqlite3.Error, RecoveryError, OSError, ValueError) as failure:`
   - Replacement: `except (sqlite3.Error, OSError, ValueError) as failure:`

## What would break unnoticed

If an index existed when an operation started but is gone when recovery runs, `Recovery` raises `RecoveryError` because it cannot restore the index rows.

- Mutant 1 hides this: only the original error is raised.
- Mutant 2 hides it when none of the affected records had rows, for example when the operation was creating a new record. The captured snapshot is then an empty list, which is not `None`.
- Mutant 3 still raises "Existing index disappeared", but without the original operation's error in the message, the "recovery incomplete" text or any files that also failed to restore.

## Check a new test should make

In `tests/core/test_recovery.py`, build the index, enter `Recovery` for an existing record, change it, delete the index database file and raise `OSError`. Assert that `RecoveryError` matches "recovery incomplete", contains both the original error's text and "index disappeared", and that the record's bytes are restored.

Repeat for a path that does not exist when `Recovery` starts and is created inside the block, and assert the same error and that the new file is removed.
