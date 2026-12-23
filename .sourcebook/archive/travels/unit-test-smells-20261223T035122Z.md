---
archived: true
created_by: John Hoff
created_on: '2026-12-23T03:51:22Z'
name: unit-test-smells-20261223T035122Z
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
updated_by: John Hoff
updated_on: '2026-12-23T03:53:11Z'
wanderer: unit-test-smells
---

# Travel: unit-test-smells-20261223T035122Z

## Log

### Started - 2026-12-23T03:51:22Z - John Hoff

Module: world (packages/crypts-and-commits/src/cac/core/world.py, tests in tests/core/test_world.py). No module was named in the run request. Earlier travels covered coupling, campaign_bosses and index_snapshot; among eligible modules not yet covered, a text count of monkeypatch/mock/patch lines ties world, prime and docs at 6. World was chosen because its patches replace functions and constants the module uses, while those in prime and docs only set the response budget or an environment variable. Branch already level with origin/main 3277d4d; no open pull request from this branch. The wanderer had no memory.

### Progress - 2026-12-23T03:52:42Z - John Hoff

Read in full: world.py, all 36 test functions in tests/core/test_world.py, the fixtures in tests/conftest.py, frontmatter_utils.py and git_utils.py. Also read the lore linking functions, the python-frontmatter load and dump code, the bootstrap command and the bootstrap tests that touch world.md.

MOCKING
- OFFERED: the frozen clock and Git user hide a restamping write in test_check_schema_version_never_writes. Searched the bootstrap tests, the only other tests that reach check_schema_version: none would catch it.
- Rejected: the same freeze in test_legacy_world_exposes_missing_defaults_without_writes. It also compares the modification time, and its hand-written file lacks the final newline write_post adds, so a rewrite would be seen.
- Rejected: the four *_propagates_git_identity_error tests. Each forces an error and checks the real raised error. Only the initialize test also checks that nothing was written. In test_assign_lore_propagates_git_identity_error the error comes from the lore write, so the world's own stamp is never reached; test_assign_lore_refreshes_worlds_updated_but_not_created catches a dropped world stamp.
- Rejected: the SOURCEBOOK_SCHEMA_VERSION patch in test_check_schema_version_behind. No older version than 1 is in use, and the comparison itself is real.

INTEGRATION DRIFT (none offered)
- Lore calls and the reads of the lore file: recording the link on both sides is what those tests check.

### Progress - 2026-12-23T03:52:47Z - John Hoff

OVERCOVERAGE
- OFFERED: test_initialize_world_sets_created_and_updated_fields and test_initialize_world_stamps_current_schema_version. Same setup and call as test_read_world_returns_metadata_and_body, which compares the whole metadata dictionary.
- Logged, doubt remained: test_set_attribute_updates_metadata. test_update_body_preserves_metadata covers the stored name and test_branch_override_... the returned value, but only for a key that was absent before. A wrong returned value for an existing key is reached only here.
- Logged, doubt remained: test_update_body_replaces_content. The body case of test_world_writes_... checks the stored body, but compares the returned body only with read_world, which shares _to_world. An error there that added text to the body would be caught only here.
- Rejected: test_update_body_preserves_metadata. The body case of test_world_writes_... uses the template's name, so it would miss a reset to template metadata.
- Rejected: test_new_world_persists_branch_defaults reads the file directly; read_world would hide a missing stored default.
- Rejected: missing-world, missing-lore, refresh and Git identity tests for different operations. Each operation has its own check or stamp call.

STYLE (logged only): the same _raise helper is defined four times; test_assign_lore_updates_world_and_lore has a trivial assertion on the lore name.

OUTSIDE THE THREE SMELLS (not offered)
- test_effective_metadata_is_an_independent_copy cannot fail if _to_world stops copying: read_world loads the file again each time, so a change to the first result never reaches the second. It would only catch a future cache of shared results. From reading only; not run.
- test_check_schema_version_missing_attribute_implies_version_one removes the attribute by text replacement and never checks that it was removed. If the stored format changed, it could pass without testing the missing case.

### Progress - 2026-12-23T03:53:11Z - John Hoff

Summary: covered module world; read all 36 test functions in tests/core/test_world.py. Offered two quests: q030-schema-check-no-write-test-hides-restamping-behind-frozen-clock (mocking) and q031-world-initialization-tests-repeat-the-full-metadata-comparison (overcoverage). Duplicate check over live and archived quests ("clock", "schema_version", "world", "redundant") and all records ("test_world", "check_schema_version", "initialize_world"): no duplicate; q013 and q023 have the same cause as q030 in other operations. No integration drift finding. Two weak tests outside the three smells were logged, not offered. Wrote the wanderer's first memory. No tests or other code were run to check findings, and no source or test file was changed. Nothing left undone.
