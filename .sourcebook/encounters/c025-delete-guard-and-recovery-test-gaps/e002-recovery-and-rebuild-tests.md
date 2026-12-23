---
archived: false
campaign: c025-delete-guard-and-recovery-test-gaps
created_by: John Hoff
created_on: '2026-12-23T02:58:25Z'
depends_on: []
kind: scripted
name: e002-recovery-and-rebuild-tests
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T03:10:11Z'
---

# e002 Recovery and rebuild tests

## Requirements

Complete b031: make the tests fail when `cac.core.recovery` stops restoring or reporting correctly after a failed operation, and when a failed index rebuild is not rolled back.

In `packages/crypts-and-commits/tests/core/test_recovery.py`, check that:

- **q024:** after one file cannot be restored, recovery still restores the others, and the error names every file that failed.
- **q025:** recovery also runs on `KeyboardInterrupt`, which still propagates.
- **q026:** an index that disappears during a failed operation is reported in the combined recovery error, both for an existing record and for one created during the operation.
- **q027:** a snapshot format that disappears is reported as a `RecoveryError` that names the original error and the index key.

In `packages/crypts-and-commits/tests/core/test_index_snapshot.py`:

- **r032:** `test_failed_rebuild_keeps_prior_snapshot_transaction` also notices when a failed rebuild loses the earlier search rows.
- **q029:** `test_rebuild_retains_orphan_encounters` no longer checks that a campaign delete is refused.

Prove q024-q027 and r032 with the mutations listed in the plan. Change no source file and no other test.

## Rationale

The current code is correct. The wanderer runs of 2026-12-22 showed that it could regress without a failing test: each change behind q024-q027 and r032 passed the full suite.

**Why it matters.** Recovery decides whether records and index rows survive a failed operation. If it stopped early, skipped Ctrl+C or misreported a lost index, the sourcebook could be left half-changed without the user being told which records to inspect. A failed rebuild that is not rolled back could leave an empty index that reports fresh, so searches would silently find nothing.

**Why the rebuild test misses this today.** No record changes between its two rebuilds, so the snapshot rows are the same whether or not the second one is rolled back, and the test never looks at the search rows. Changing a record before the failing rebuild makes the snapshot comparison meaningful. Searching afterwards checks the rows. The edited record makes the index stale, so the test puts the original bytes back before its existing freshness check, as `test_external_snapshot_changes_and_switch_back` in the same file does.

**Why remove an assertion (q029).** The orphan test is about rebuilding. Its delete check creates none of the state it needs, and already broke the test once, in c008, when the delete guard changed on purpose. The refusal stays covered by `test_refused_delete_lists_every_referrer_and_changes_nothing` in `test_referrers.py` and `test_delete_campaign_removes_only_its_own_row` in `test_search_index.py`.

**Interrupting safely.** An uncaught `KeyboardInterrupt` would stop the whole pytest run. The q025 test expects it with `pytest.raises(KeyboardInterrupt)`, so a regression fails that one test instead.

**No file-writing mutations.** Every mutation below removes or narrows existing behavior. None adds a file, network, process or environment operation, so the exception in the `crypts-and-commits` region is not needed.

## Plan

1. **Add the recovery tests** to `test_recovery.py`. Each builds the index first and works in `tmp_path`.
   - `test_recovery_continues_after_a_file_cannot_be_restored` (q024): two campaigns are changed inside `Recovery`. Just before the failure is raised, `Path.write_bytes` is patched to raise `PermissionError` for the locked files only. Parametrized over locking the first file and locking both. The test asserts that the error matches "recovery incomplete" and names each locked file, that an unlocked file has its original bytes, and that a locked file keeps its partial change.
   - `test_recovery_runs_on_keyboard_interrupt` (q025): change a record and raise `KeyboardInterrupt`. Assert that it propagates, and that the file's bytes and its index row are the originals.
   - `test_disappeared_index_is_reported_with_the_original_error` (q026): parametrized over an existing record and one created inside the block. The index database is deleted before the failure. Assert that `RecoveryError` matches "recovery incomplete" and contains the original error's text and "index disappeared". The existing record has its original bytes, and the new file is gone.
   - `test_lost_snapshot_format_is_reported_with_the_index_key` (q027): change a record, drop the `index_snapshot.META` table and raise `OSError`. Assert that `RecoveryError` matches "recovery incomplete" and contains the original error's text and the record's index key, and that the record has its original bytes.
2. **Extend the rebuild test (r032).** In `test_failed_rebuild_keeps_prior_snapshot_transaction`, change the campaign's text after the first rebuild. After the failed rebuild, keep the snapshot comparison, assert that the index reports stale, put the original bytes back, keep the freshness check, and assert that searching for the original text finds the campaign.
3. **Simplify the orphan test (q029).** In `test_rebuild_retains_orphan_encounters`, remove the `pytest.raises` block and the `referrers` import. Keep a short comment saying that older libraries could leave orphans behind. Keep the other assertions.
4. **Prove the recovery tests** with `mutant_check.py`, one mutation per command. `baseline recovery` must report `survived`. Each check must report `killed`, with the named test failing. If another test also fails, explain why.

   | Gap | Change in `recovery.py` | Test that must fail |
   | --- | --- | --- |
   | q024 | add `break` after the `failed.append(...)` line in the file loop, at the same indentation | both cases of the q024 test |
   | q025 | `if error is None:` becomes `if not isinstance(error, Exception):` | the q025 test |
   | q026 | `if self.rows or self.snapshot is not None:` becomes `if False:` | both cases of the q026 test |
   | q026 | the same line becomes `if self.rows:` | the created-record case |
   | q026 | `RecoveryError, ` is removed from the `except` around `_restore_index()` | both cases of the q026 test |
   | q027 | `, ValueError` is removed from the same `except` | the q027 test |

5. **Prove the rebuild test.** In `cac.core.search_index`, replace `conn.execute("BEGIN")` with `pass`. Use `--full`, because a plain check runs only `test_search_index.py`. `baseline search_index --full` must report `survived`. The mutation must report `killed`, with the edited rebuild test failing.
6. **Check the orphan test by reading.** Confirm that `test_index_snapshot.py` no longer mentions `referrers` or `delete_campaign`, and that the two tests named in the rationale still check the refusal.
7. **Run the full checks** listed under Verification.

If a new test fails on the current code and the test itself is right, stop. Capture the defect as a rumor and ask the developer how to proceed.

## Verification

- The diff outside `.sourcebook` adds to e001's changes only in `test_recovery.py` and `test_index_snapshot.py`. The only assertion removed is the delete refusal in the orphan test.
- Both baselines report `survived`, and every mutation in steps 4 and 5 reports `killed` with the intended test failing. The completion record lists the failing tests for each.
- The orphan test no longer uses `referrers` or `campaign.delete_campaign`.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean.

**Limits.** The checks show that these tests catch the listed changes, not every way recovery or rebuilding could break. `SystemExit` takes the same path as `KeyboardInterrupt` and is not tried separately.

## Log

### Review - 2026-12-23T03:00:11Z - John Hoff

Independent review: PASS-WITH-NOTES. The plan is test-only and consistent with all five applicable lore items. clean-tests-and-lint is met by the full pytest and ruff checks, with no skips. The single removed assertion (q029) does not dodge a failure and stays covered by two named tests, both read and confirmed. cli-mcp-parity, console-best-practices and skills-authored-only-in-templates are not engaged, and workflow-doc-source-of-truth needs no update because no behavior changes. All mutations are logic-only and within the region's mutant_check limits. By code reading (not executed), each listed mutation should be killed by its intended test, and the r032 rationale about the missing transaction is correct. Notes: (1) `, ValueError` occurs twice in recovery.py, so the q027 `--old` text needs surrounding context to be unique; (2) e001's test changes are still uncommitted, so the completion record should distinguish e002's diff from e001's. Not verified: the wanderer-run results, the c008 history, and coverage of b031 against its own record. Recommendation: PROCEED, because the requirements are specific, the proofs are falsifiable, and neither note requires a draft change.

### Message - 2026-12-23T03:00:12Z - John Hoff

Responses to the review notes, both handled during execution. (1) Each mutation's text to replace includes enough of the surrounding line to be unique; mutant_check.py refuses ambiguous text, so a mistake cannot pass unnoticed. (2) The two encounters edit different test files, so the completion record lists e002's diff by file, separately from e001's.

### Opened - 2026-12-23T03:00:50Z - John Hoff

Developer approved opening after the passing independent review, 2026-12-22.

### Completed - 2026-12-23T03:10:11Z - John Hoff

Developer confirmed completion, 2026-12-22. All six items in b031 are done.

Change, separate from e001's. test_recovery.py: four new tests (6 cases), one helper and the imports; no existing assertion changed. test_index_snapshot.py: the failed-rebuild test changes a record before the failing rebuild and checks that the index is stale, then restores the record and checks freshness and the earlier search hit; the orphan test lost its delete refusal check and the referrers import. No source file changed.

Recovery mutations (check recovery, 8 tests), with failing tests as reported:
- q024, break after the first failure: both cases of test_recovery_continues_after_a_file_cannot_be_restored.
- q025, only Exception subclasses recovered: test_recovery_runs_on_keyboard_interrupt.
- q026, guard disabled: both cases of test_disappeared_index_is_reported_with_the_original_error.
- q026, guard ignores the snapshot: only the created case.
- q026, RecoveryError not collected: both cases.
- q027, ValueError not collected: test_lost_snapshot_format_is_reported_with_the_index_key.

Rebuild mutation (check search_index --full, 2,170 tests), BEGIN replaced with pass: killed, only test_failed_rebuild_keeps_prior_snapshot_transaction.

Baselines: recovery and search_index --full both survived. q029, by reading: test_index_snapshot.py no longer mentions referrers or delete_campaign. The refusal is still checked by test_refused_delete_lists_every_referrer_and_changes_nothing (campaign case) and test_delete_campaign_removes_only_its_own_row.

Full checks: uv run pytest -q passes (2,203); ruff check and ruff format --check are clean. No deviations from the plan.
