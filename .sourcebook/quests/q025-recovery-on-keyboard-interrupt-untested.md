---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T23:01:16Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-22T23:42:54Z'
name: q025-recovery-on-keyboard-interrupt-untested
origin: mutation-testing wanderer run mutation-testing-20261222T224726Z at 1069855
resolution: null
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: mutation-testing-20261222T224726Z
status: promoted
summary: No test interrupts an operation under Recovery with KeyboardInterrupt. Recovering
  only from Exception subclasses passes the full suite, yet Ctrl+C partway through
  a multi-record change could then leave it half-applied.
updated_by: John Hoff
updated_on: '2026-12-22T23:42:54Z'
wanderer: mutation-testing
---

# Recovery from an interrupted operation is untested

Module: `cac.core.recovery`. Function: `Recovery.__exit__`.

## Mutant

- Original: `if error is None:`
- Replacement: `if not isinstance(error, Exception):`
- Module tests: survived (2 passed). Full suite: survived (2148 passed).

## What would break unnoticed

`Recovery` currently restores files and index rows for any error leaving the block, including `KeyboardInterrupt` and `SystemExit`, which are not `Exception` subclasses. With the mutant, pressing Ctrl+C during a CLI command that changes several records, such as completing or archiving a campaign, would skip recovery. Some records would keep the new state and others the old one, with no `RecoveryError`.

A search of the tests found no use of `KeyboardInterrupt`.

## Check a new test should make

In `tests/core/test_recovery.py`, with a built index, change a record inside `Recovery` and raise `KeyboardInterrupt`. Assert that `KeyboardInterrupt` still propagates, the file has its original bytes, and its index row has the original body.
