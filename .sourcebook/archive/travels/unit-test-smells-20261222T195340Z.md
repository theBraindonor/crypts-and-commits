---
archived: true
created_by: John Hoff
created_on: '2026-12-22T19:53:40Z'
name: unit-test-smells-20261222T195340Z
run_commit: f277ae75a226a5d8fdd9664dc1c9bbc19dfa7040
updated_by: John Hoff
updated_on: '2026-12-22T19:56:38Z'
wanderer: unit-test-smells
---

# Travel: unit-test-smells-20261222T195340Z

## Log

### Started - 2026-12-22T19:53:40Z - John Hoff

Module: coupling (packages/crypts-and-commits/src/cac/core/coupling.py, tests in tests/core/test_coupling.py). Chosen because the developer named it in the run request. First run of this wanderer. Branch was level with origin/main; no open pull request from this branch.

### Progress - 2026-12-22T19:56:17Z - John Hoff

Read in full: coupling.py, all 23 test functions in tests/core/test_coupling.py (56 parametrized cases by count from the source), its helpers, and the autouse fixtures in tests/conftest.py. Collaborators read as needed: recovery, frontmatter_utils, and parts of boss, campaign, encounter, references, search_index and prime.

MOCKING
- OFFERED: frozen clock and Git user hide a write during a "read-only" assignment retry (test_assignment_defaults_content_and_retry_bytes, test_lifecycle_reactivation_and_archived_retry_preserve_boss_body, test_retry_under_tiny_budget_is_read_only, test_assignment_retry_on_legacy_campaign_without_status). Fixing the time is not a finding by itself. It is one here because a changed stamp is the only visible effect of the named change, and the fixture removes it. Searched the package's other assignment retry tests (test_campaign_bosses, cli/test_coupling, mcp/test_coupling): none would catch it.
- Rejected: _write_boss, sync_write, Path.unlink, Path.write_bytes and stamp_updated patches in the failure tests. Each forces an error, then checks real files, index rows or the raised error.

INTEGRATION DRIFT
- Rejected: test_unrelated_defect_does_not_block_assignment_or_prime calls prime.assemble_prime, but its name says prime is part of what it checks.
- Rejected: test_lifecycle_reactivation_... matches "recorded Log", so rewording a campaign.py message would fail it. The campaign module is the subject of the guarded lifecycle, not unrelated.
- Rejected: test_failed_rollback_reports_residual_records and test_archive_failure_restores_whole_encounter_cohort rely on Path.write_bytes / Path.unlink being used by recovery and archival. Those modules are what the tests check.
- Rejected: rows() reads search index columns directly; index restoration is what its callers check.

### Progress - 2026-12-22T19:56:23Z - John Hoff

OVERCOVERAGE (none offered; doubt remained for each)
- test_second_record_failure_...[archive, index built] is close to test_archive_failure_...[boss]: both fail after the archived boss is written and check files and rows. Only the first archives a campaign with no encounters, and it is one cell of an action-by-index matrix. No concrete cost found for keeping it.
- The no-index cases of test_second_record_failure_... overlap across actions, but the source handles a missing index differently and the action paths differ.
- test_related_claimant_defect_still_blocks vs test_damaged_ownership_...[duplicate_goal_claim]: skipping bosses that fail validation would be caught only by the first; claims() returning only its first match only by the second.
- test_damaged_ownership_... cases different_boss, missing_boss and wrong_campaign all end at the same membership mismatch today, but reach later checks differently if it is weakened.
- test_reverse_claim_and_missing_current_campaign, first half, overlaps test_direct_create_cannot_reuse_archives_or_reverse_claims through preflight_campaign_creation. The second half alone reaches the missing-campaign branch of assign_campaign, so the test is not redundant.
- test_abandoned_history_...: available, withdrawn and archived share one branch in Links.current. The available case alone catches a lost retained-name check, and withdrawn alone covers a live withdrawn boss.
- Status cases in test_new_assignment_rejects_..., test_reactivation_state_guards_... and test_unrelated_record_defects_...: each is a different starting state.

STYLE (logged only): several tests check many behaviors at once, notably test_lifecycle_reactivation_... and test_prerequisites_orphans_and_budget_preflight; test_unrelated_record_defects_... uses a long sequence.

OUTSIDE THE THREE SMELLS (not offered): in test_archive_collision_preserves_every_record, the campaign and boss cases are rejected by earlier live/archive ambiguity checks, so only the encounter case reaches the collision check in _archive_paths.

### Progress - 2026-12-22T19:56:38Z - John Hoff

Summary: covered module coupling; read all 23 test functions in tests/core/test_coupling.py. Offered one quest, q013-coupling-retry-tests-hide-restamping-behind-frozen-clock (mocking). Duplicate check over live and archived quests ("updated stamp", "coupling", "clock"): no duplicate; q008 is related but covers rumor stamps that should change. No integration drift or overcoverage finding. No tests or other code were run to check findings, and no source or test file was changed. Nothing left undone.
