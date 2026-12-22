---
archived: true
created_by: John Hoff
created_on: '2026-12-22T22:47:26Z'
name: mutation-testing-20261222T224726Z
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
updated_by: John Hoff
updated_on: '2026-12-22T23:01:34Z'
wanderer: mutation-testing
---

# Travel: mutation-testing-20261222T224726Z

## Log

### Started - 2026-12-22T22:47:26Z - John Hoff

Started mutation-testing at 1069855. Module: recovery. The developer named no module; earlier travels covered rumor and referrers, so recovery was chosen as an eligible, uncovered, small module (90 lines). The smaller uncovered modules (skills, git_utils, paths, campaign_bosses) were passed over because recovery decides whether records and index rows survive a failed operation and has only two tests of its own.

### Progress - 2026-12-22T22:48:42Z - John Hoff

Baselines for recovery: module scope survived (2 passed); full scope survived (2148 passed, 8 parts, 51.6 s).

### Progress - 2026-12-22T22:50:09Z - John Hoff

Focused checks of 17 mutants: 3 killed, 14 survived, 0 broken, 0 timeout, none refused. Stopped at 17 because no other worthwhile candidate was left.

Killed: #6 __exit__ `if failed` -> `if len(failed) > 1`; #10 _restore_index compares row counts instead of content; #13 _restore_index never commits (`as connection, connection` -> `as connection`).

Survived, all judged noticeable because each leaves records or index rows wrong after a failure, or misreports the failure; to be repeated with --full: #1 __exit__ keeps a file the failed operation created (`path.unlink()` -> `pass`); #2 __exit__ does not restore a deleted file; #3 __exit__ does not recreate a missing parent directory; #4 __exit__ stops at the first file it cannot restore (added `break`); #5 __exit__ no longer collects an OSError from restoring a file; #7 __exit__ does not recover on KeyboardInterrupt (`error is None` -> `not isinstance(error, Exception)`); #8 _restore_index ignores a disappeared index (`if False`); #9 _restore_index does not restore the snapshot; #11 _restore_index clears only the first key's rows; #12 __init__ captures only the first key's rows; #14 __exit__ no longer collects a RecoveryError from the index step; #15 the same for ValueError; #16 _restore_index reports a disappeared index only if rows were captured; #17 _restore_index compares only the first key's current rows.

### Progress - 2026-12-22T23:01:33Z - John Hoff

Full-suite repeats, one at a time: #4, #7, #8, #14, #15 and #16 survived (2148 passed each, 41-47 s) and are findings. Killed, so not findings: #1 (34 failing tests), #2 (11), #3 (2), #5 (1), #9 (45), #11 (35), #12 (31) and #17 (4), mostly by the campaign, coupling, boss and index-snapshot failure tests.

Duplicate check: archive-inclusive quest searches for "recovery", "index", "interrupt" and "restore" found only q009 (promoted), which concerns the scope archive_rumor passes to Recovery, not Recovery itself. No duplicates.

Grouping: #4 -> q024; #7 -> q025; #8, #14, #16 -> q026; #15 -> q027.

### Progress - 2026-12-22T23:01:34Z - John Hoff

Run summary. Module covered: recovery. Mutants tried: 17. Focused checks: 3 killed, 14 survived, 0 broken, 0 timeout. Of the 14 survivors, the full suite killed 8 and confirmed 6 as findings. Quests offered: q024 to q027 (four). Duplicates found: none. No cleanup errors, and nothing outside the travel and quests changed. Left undone: the suggested tests come from reading the code and were not run.
