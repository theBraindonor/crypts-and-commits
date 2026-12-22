---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:01:28Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-22T23:42:55Z'
name: q027-recovery-lost-snapshot-format-report-untested
origin: mutation-testing wanderer run mutation-testing-20261222T224726Z at 1069855
resolution: null
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: mutation-testing-20261222T224726Z
status: promoted
summary: No test makes the index snapshot format disappear before recovery. Not collecting
  the resulting ValueError passes the full suite, yet the user would get a bare ValueError
  instead of a RecoveryError naming the failed operation and unrestored records.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:55Z'
wanderer: mutation-testing
---

# Reporting a lost snapshot format during recovery is untested

Module: `cac.core.recovery`. Function: `Recovery.__exit__`.

## Mutant

- Original: `except (sqlite3.Error, RecoveryError, OSError, ValueError) as failure:`
- Replacement: `except (sqlite3.Error, RecoveryError, OSError) as failure:`
- Module tests: survived (2 passed). Full suite: survived (2148 passed).

## What would break unnoticed

`index_snapshot.restore` raises `ValueError("Index snapshot format disappeared during recovery.")` when the index had a supported snapshot at the start of the operation but no longer does. `Recovery` collects it and raises `RecoveryError`. With the mutant, that `ValueError` escapes instead: its message does not include the original operation's error, the index keys, or any files that also failed to restore.

The existing recovery-failure tests make the index step raise `sqlite3.OperationalError`, never `ValueError`. A search of the tests found no mention of "disappeared".

## Check a new test should make

In `tests/core/test_recovery.py`, build the index, enter `Recovery` for a record, change it, drop the snapshot format table (`index_snapshot.META`) and raise `OSError`. Assert that `RecoveryError` matches "recovery incomplete", contains the original error's text and names the record's index key, and that the record's bytes are restored.
