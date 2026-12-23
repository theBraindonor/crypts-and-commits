---
archived: false
boss: b033-campaign-membership-and-schema-check-test-gaps
created_by: John Hoff
created_on: '2026-12-23T03:52:58Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-23T04:16:26Z'
name: q033-schema-check-no-write-test-hides-restamping-behind-frozen-clock
origin: unit-test-smells wanderer run unit-test-smells-20261223T035122Z at 3277d4d
resolution: null
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
run_log: unit-test-smells-20261223T035122Z
status: promoted
summary: The only test that check_schema_version never writes compares the world file's
  text while the shared fixture freezes the clock and Git user. A check that restamped
  and rewrote world.md would produce identical text, so the documented report-only
  behavior could break unnoticed.
updated_by: John Hoff
updated_on: '2026-12-23T04:16:26Z'
wanderer: unit-test-smells
---

# The schema check's no-write test cannot see a rewritten timestamp

Module: `cac.core.world`. Kind of smell: mocking. This finding comes from reading the code; nothing was run.

## Test

`packages/crypts-and-commits/tests/core/test_world.py::test_check_schema_version_never_writes`, lines 393-401. It reads the world file, calls `world.check_schema_version`, and asserts that the text is unchanged.

The behavior is documented: the function's docstring says it compares versions "without writing anything", and the migration guide says bootstrap "only reports".

The autouse fixture `_default_identity` in `tests/conftest.py` (lines 17-28) replaces `git_utils.current_git_user` and `frontmatter_utils.utcnow` with fixed values. The test never changes them.

## Change the test would miss

In `check_schema_version` (`src/cac/core/world.py`, lines 62-75), restamp and rewrite the world after loading it:

```python
path = _existing_world_path(root)
post = frontmatter.load(path)
frontmatter_utils.stamp_updated(post, root)
write_post(root, path, post)
```

In real use, every later `cac bootstrap init` would then change the world's `updated_on` and `updated_by`, leaving a modified tracked file.

Why the test would still pass:

1. `initialize_world` stamps the world with the fixed user and time and writes it with `write_post`.
2. In the check, `stamp_updated` sets the same two keys to the same values.
3. `write_post` writes the same metadata and body in the same format, so the text is identical and the comparison holds.

The test would still catch a check that changed the stored version or the body.

## Search for other tests that catch it

None found. Outside `test_world.py`, only `cac bootstrap init` calls the function, so only `tests/cli/test_bootstrap.py` reaches it:

- `test_init_upgrades_old_guard_registration_and_script` (lines 233-252) compares the world file's bytes across a second init, but under the same frozen values.
- `test_init_does_not_overwrite_existing_world_file` (lines 149-158) checks only that `keep-me` is still in the file.
- The three schema version tests (lines 277-312) check only the exit code and output.

## What a better test would check

Before the check, use the existing `identity` fixture to set a different user and a later time, then compare the file as now. Comparing bytes instead of text would also catch a change of line endings.

## Related

q013 (promoted to b028) and q023 (promoted to b030) are the same cause in `assign_campaign` and `adopt_bosses`. Their fixes do not reach this test.
