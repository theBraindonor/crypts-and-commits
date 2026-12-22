---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:01:11Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-22T23:42:53Z'
name: q024-recovery-continues-after-file-restore-failure-untested
origin: mutation-testing wanderer run mutation-testing-20261222T224726Z at 1069855
resolution: null
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: mutation-testing-20261222T224726Z
status: promoted
summary: No test checks that Recovery keeps restoring the remaining files after one
  file cannot be restored. Stopping at the first failure passes the full suite, yet
  the later records would stay half-changed and the error would not name them.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:53Z'
wanderer: mutation-testing
---

# Continuing recovery after one file fails is untested

Module: `cac.core.recovery`. Function: `Recovery.__exit__`.

## Mutant

- Original:

  ```python
                  failed.append(f"{path} (expected {'original bytes' if original is not None else 'absent'}): {failure}")
  ```

- Replacement: the same line followed by `break` at the same indentation, so the file loop ends at the first failure.
- Module tests: survived (2 passed). Full suite: survived (2148 passed).

## What would break unnoticed

Recovery restores each file in turn, collecting failures so that one locked or denied file does not stop the rest. With the mutant, every file after the failing one keeps its partial change, and `RecoveryError` does not name those files. The tool reference promises that a `RecoveryError` "names any residual paths or rows that could not be restored".

`tests/core/test_coupling.py::test_failed_rollback_reports_residual_records` makes one restore fail, but still passes. From reading the code, the likely reason is that the campaign it expects to be removed comes before the boss whose restore fails, so nothing is left to skip.

## Check a new test should make

In `tests/core/test_recovery.py`, enter `Recovery` with at least two existing records, change both, and raise. Make restoring the first path fail with `OSError`. Assert that the second file has its original bytes and that the error names the first path. A second case in which both restores fail should assert that the error names both paths.
