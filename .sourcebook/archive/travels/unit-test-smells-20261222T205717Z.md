---
archived: true
created_by: John Hoff
created_on: '2026-12-22T20:57:17Z'
name: unit-test-smells-20261222T205717Z
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
updated_by: John Hoff
updated_on: '2026-12-22T20:59:22Z'
wanderer: unit-test-smells
---

# Travel: unit-test-smells-20261222T205717Z

## Log

### Started - 2026-12-22T20:57:17Z - John Hoff

Module: campaign_bosses (packages/crypts-and-commits/src/cac/core/campaign_bosses.py, tests in tests/core/test_campaign_bosses.py). No module was named in the run request. The one earlier travel covered coupling; among eligible modules not yet covered, a text count of monkeypatch/mock/patch lines puts campaign_bosses first (9 lines, 21 test functions; next is index_snapshot with 7). Branch fast-forwarded from 7360989 to origin/main e2f3f96; no unintegrated commits and no open pull request from this branch.

### Progress - 2026-12-22T20:59:16Z - John Hoff

Read in full: campaign_bosses.py, all 21 test functions in tests/core/test_campaign_bosses.py, its helpers and the autouse fixtures in tests/conftest.py. The module is small; most tests in the file exercise membership through campaign.py and coupling.py, so those and recovery.py were read in full too, with parts of frontmatter_utils, index_snapshot and search_index.

MOCKING
- OFFERED: the frozen clock and Git user hide a rewrite during an all-member adoption (test_adoption_keeps_members_and_all_member_request_is_read_only). Searched the CLI and MCP adoption tests: neither makes an all-member request.
- Rejected: the same comparison for a same-set set_bosses request (test_draft_replacement_noop_release_and_log). test_legacy_reads_and_noop_... would catch a campaign rewrite, because its hand-written file lacks the final newline write_post adds. A rewrite of only the member bosses would be caught there on Windows only, by line endings; logged as doubtful, not offered.
- Rejected: the assignment retry at the end of test_group_creation_aliases_ownership_and_frozen_design. Same cause as q013; test_coupling.py now catches it (c022).
- Rejected: patches of _write_boss, stamp_updated, write_post, Path.unlink, index_snapshot.sync and index_snapshot.restore in the failure tests. Each forces an error, then checks real files, index rows or the raised error.
- Rejected: RESPONSE_BUDGET patches in test_plural_prime_budgets_...; the test checks the real payload.

INTEGRATION DRIFT
- Rejected: test_plural_prime_budgets_... depends on prime, and test_group_completion_... on rumor. The prime payload and untouched rumors are part of what they say they check.
- Rejected: evidence() reads index tables directly; index restoration is what its callers check.

### Progress - 2026-12-22T20:59:20Z - John Hoff

OVERCOVERAGE (none offered)
- test_adopted_bosses_are_vanquished_with_the_campaign: test_adoption_adds_members_... checks the state after adoption and test_group_completion_... checks that completion vanquishes members, so it looks redundant. But only this test completes a campaign whose members were adopted after opening: a completion that used the membership recorded at opening would pass the other two.
- fail_at=2 in test_group_failure_rolls_back_...: cases 1 and 3 seem to catch the same breaks, but it is one position in a sweep, with a different mix of written and unwritten records, and no concrete cost was found beyond run time.
- test_membership_locks_after_draft: set_bosses rejects all six states through one condition, so the cases overlap today. Each is a different lifecycle state and no concrete cost was found.
- test_adoption_failure_... and the replace cases of test_group_failure_...: adopt_bosses and set_bosses each build their own recovery list, so neither covers the other.
- replacement-last in test_group_failure_boundaries_... vs the replace cases: only it fails after the added boss is written.

STYLE (logged only): several tests check many behaviors at once, notably test_group_creation_... and test_group_completion_...; test_group_failure_boundaries_... selects its setup, patch and operation through nested conditions.

OUTSIDE THE THREE SMELLS (not offered): test_adoption_uses_selection_eligibility and test_invalid_group_inputs_fail_before_writes accept broad error types without a message, so they do not show which check refused the request.

### Progress - 2026-12-22T20:59:22Z - John Hoff

Summary: covered module campaign_bosses; read all 21 test functions in tests/core/test_campaign_bosses.py. Offered one quest, q014-adoption-no-op-test-hides-restamping-behind-frozen-clock (mocking). Duplicate check over live and archived quests ("adoption", "membership", "read-only") and all records ("clock", "adopt_bosses", "test_campaign_bosses"): no duplicate; q013 has the same cause in a different operation. No integration drift or overcoverage finding. No tests or other code were run to check findings, and no source or test file was changed. Nothing left undone.
