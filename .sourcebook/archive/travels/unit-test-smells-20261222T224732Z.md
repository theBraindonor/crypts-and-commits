---
archived: true
created_by: John Hoff
created_on: '2026-12-22T22:47:33Z'
name: unit-test-smells-20261222T224732Z
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
updated_by: John Hoff
updated_on: '2026-12-22T22:49:29Z'
wanderer: unit-test-smells
---

# Travel: unit-test-smells-20261222T224732Z

## Log

### Started - 2026-12-22T22:47:33Z - John Hoff

Module: index_snapshot (packages/crypts-and-commits/src/cac/core/index_snapshot.py, tests in tests/core/test_index_snapshot.py). No module was named in the run request. Earlier travels covered coupling and campaign_bosses; among eligible modules not yet covered, a text count of monkeypatch/mock/patch lines puts index_snapshot first (7 lines, 14 test functions; next are world and prime with 6). Branch fast-forwarded from 3b6edc5 to origin/main 1069855; no unintegrated commits and no open pull request from this branch.

### Progress - 2026-12-22T22:49:21Z - John Hoff

Read in full: index_snapshot.py, all 14 test functions in tests/core/test_index_snapshot.py, its helpers and the fixtures in tests/conftest.py. Also read search_index.py and recovery.py, and the parts of coupling, campaign, boss, referrers and frontmatter_utils that the tests reach.

INTEGRATION DRIFT
- OFFERED: test_rebuild_retains_orphan_encounters asserts that campaign.delete_campaign raises referrers.ReferencedRecordError. The refused delete creates no state the test needs, and rebuild does not use the delete guard. An intended delete change already broke this test once (c008/e002, commit 4be2376).
- Rejected: the rumor, quest, boss and coupled-lifecycle tests call those modules, but keeping their writes fresh in the index is what the tests check.
- Rejected: test_failure_restores_fingerprints_and_rows patches the private coupling._write_boss, so renaming it would fail the test. Coupling is the operation under test, not unrelated.

MOCKING (none offered)
- Rejected: Path.read_bytes and Path.iterdir patches in test_unverifiable_indexes_... Each forces an access error for one path, then checks the real stale result. Replacing iterdir with glob would be caught, because the patched iterdir would no longer deny access and the index would report fresh.
- Rejected: the _write_boss, sync, restore and Path.unlink patches in the failure tests. Each forces an error, then checks the real snapshot and freshness, or the raised RecoveryError.
- Rejected as mocking, but see the next entry: the initialize patch in test_failed_rebuild_keeps_prior_snapshot_transaction. It calls the real function and then forces an error. The weakness is in what the test compares, not in the patch.
- The frozen clock hides nothing found here: the before/after comparisons involve status, ownership or location changes as well as stamps.

### Progress - 2026-12-22T22:49:27Z - John Hoff

OUTSIDE THE THREE SMELLS (not offered, but the first deserves the developer's attention)
- test_failed_rebuild_keeps_prior_snapshot_transaction cannot tell a rolled-back rebuild from one that was not. No source changes between the two rebuilds, so the snapshot rows are the same either way, and the test never checks the search rows. Specific change: remove conn.execute("BEGIN") from search_index.rebuild_index. By Python's default sqlite3 transaction rules, the drop and re-creation of the search table would then commit at once, while the later inserts and the snapshot rewrite would roll back. The index would be empty but report fresh, and this test would still pass, because assert_fresh only searches for a phrase that never matches. No other test found in the package forces a rebuild to fail after the drop. A better test would change a record before the failing rebuild and also check that a known search hit survives. From reading only; not run.
- test_failure_restores_fingerprints_and_rows says it checks rows, but compares only the snapshot table. test_campaign_bosses.py and test_coupling.py do compare search rows after failures.

OVERCOVERAGE (none offered)
- test_failure_restores_...[archive] and test_index_failures_...[archive-unlink] fail with the same files and index state on disk. Only the second would catch the unlink being moved outside recovery. The first adds almost nothing, but it is one cell of an action sweep, it alone would catch an error from _write_boss being swallowed, and no concrete cost was found.
- test_external_snapshot_changes_...[rename] mostly overlaps the add, delete and archive cases. It alone changes identity and location together; doubt remained and the cost is trivial.
- The edit and metadata cases differ: one changes the body and restores the file times, the other changes only frontmatter.
- The legacy and format cases reach different branches of supported(). test_legacy_incremental_write_... adds a write between the damage and the check.
- snapshot-sync, archive-unlink and test_standalone_boss_archive_failure_... fail before the index commit, after it, and in a separate recovery block.

STYLE (logged only): test_index_failures_... and test_unverifiable_indexes_... choose setup, patch and operation through nested conditions.

### Progress - 2026-12-22T22:49:29Z - John Hoff

Summary: covered module index_snapshot; read all 14 test functions in tests/core/test_index_snapshot.py. Offered one quest, q024-orphan-rebuild-test-depends-on-campaign-delete-refusal (integration drift). Duplicate check over live and archived quests ("orphan", "rebuild", "referrers") and all records ("test_index_snapshot", the test's name): no duplicate; q014-q019 concern gaps in the delete guards' own tests. No mocking or overcoverage finding. One weak test outside the three smells was logged, not offered: test_failed_rebuild_keeps_prior_snapshot_transaction. No tests or other code were run to check findings, and no source or test file was changed. Nothing left undone.
