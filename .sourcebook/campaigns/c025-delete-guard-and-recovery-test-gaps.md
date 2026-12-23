---
archived: false
bosses:
- b030-delete-guard-and-adoption-test-gaps
- b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-23T02:43:06Z'
name: c025-delete-guard-and-recovery-test-gaps
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T03:10:16Z'
---

# c025 Delete guard and recovery test gaps

## Objective

Complete b030 and b031: make the tests fail if the delete guards, campaign adoption, recovery or index rebuilding stop working correctly. The current code is correct, so this campaign changes tests only. Together the two goals cover twelve quests (q014-q019, q023-q027, q029) and one rumor (r032).

## Tactics

Two scripted encounters, one per goal. They edit different test files and do not depend on each other. Only one is open at a time.

1. **Delete guards and adoption (b030).** Edit `tests/core/test_referrers.py` for q014-q019 and `tests/core/test_campaign_bosses.py` for q023.
2. **Recovery and rebuild (b031).** Edit `tests/core/test_recovery.py` for q024-q027 and `tests/core/test_index_snapshot.py` for r032 and q029.

Each encounter works the same way:

- Read the quests or rumor behind each gap, and extend an existing test where that is clearer than adding one.
- Confirm that the new and changed tests pass on the current code.
- Apply each recorded change with `mutant_check.py` and confirm that the intended test fails, not only that some test fails.

q029 has no change to apply. It is checked by reading the edited test.

## Settle in encounter design

- **q023's mutation writes a file.** The `crypts-and-commits` region allows this only if the encounter's plan names the exact mutation, and every test that reaches the changed code is first confirmed to use a temporary folder.
- **How to prove cases that share a test.** pytest stops a test at its first failure, and `mutant_check.py` names failing tests but not where they failed. Use separate or parametrized cases, or a control run as in c022/e001.
- **q025 raises `KeyboardInterrupt`.** The test must catch it, so that a regression fails the test instead of stopping the whole run.

## Out of scope

- Source changes. If a new test shows a real defect, capture it as a rumor and ask the developer how to proceed.
- `test_draft_replacement_noop_release_and_log`, and other tests the wanderer logs mention without offering them.
- Wanderer memory (b032) and the 0.5.0 release.

## Success conditions

- The new and changed tests pass on the current code.
- With each change described in q014-q019, q023-q027 and r032 applied, at least one of the intended tests fails.
- The orphan rebuild test no longer uses `referrers` or `campaign.delete_campaign`.
- No source file changes.
- `uv run pytest -q` passes and ruff is clean.

## Log

### Completed - 2026-12-23T03:10:16Z - John Hoff

b030 and b031 are achieved in the two planned encounters, covering q014-q019, q023-q027, q029 and r032. Only four test files changed.

- **Delete guards and adoption (e001):** tests now fail if a region can be deleted while an encounter, lore entry or wanderer still names it, if an unrelated record blocks a valid delete, or if adopting existing members rewrites the campaign.
- **Recovery and rebuild (e002):** tests now fail if recovery stops at the first file it cannot restore, skips Ctrl+C or misreports a lost index, or if a failed rebuild is not rolled back. The orphan rebuild test no longer depends on the delete guard.

Verification: the intended test caught every one of the 22 mutations tried. A control run confirmed q023's gap, which had only been found by reading. 2,203 tests pass and ruff is clean. No defect was found in the code.

What worked: writing each exact mutation into the plan let both independent reviews trace the expected failures before any work started.

Limits: the tests are proven against the listed changes, not against every way this code could break.

What remains: the promoted quests and r032 can be archived in planning. b032 is the only available goal left and is planned for after the 0.5.0 release.
