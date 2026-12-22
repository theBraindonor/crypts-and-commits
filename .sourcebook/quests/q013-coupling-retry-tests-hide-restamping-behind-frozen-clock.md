---
archived: false
boss: b028-coupling-retry-test-gap
created_by: John Hoff
created_on: '2026-12-22T19:56:34Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b028. c021/e004 confirmed the finding
    and showed that the suggested test catches it.'
  'on': '2026-12-22T20:38:49Z'
name: q013-coupling-retry-tests-hide-restamping-behind-frozen-clock
origin: unit-test-smells wanderer run unit-test-smells-20261222T195340Z at f277ae7
resolution: 'Planning 2026-12-22: promoted to b028. c021/e004 confirmed the finding
  and showed that the suggested test catches it.'
run_commit: f277ae75a226a5d8fdd9664dc1c9bbc19dfa7040
run_log: unit-test-smells-20261222T195340Z
status: promoted
summary: Four coupling tests check that a repeated boss assignment writes nothing
  by comparing file bytes, but the shared fixture freezes the clock and Git user.
  A retry that restamped and rewrote the boss would produce identical bytes, so the
  documented read-only behavior could break unnoticed.
updated_by: John Hoff
updated_on: '2026-12-22T20:38:49Z'
wanderer: unit-test-smells
---

# Coupling retry tests cannot see a rewritten timestamp

Module: `cac.core.coupling`. Kind of smell: mocking. This finding comes from reading the code; nothing was run.

## Tests

All in `packages/crypts-and-commits/tests/core/test_coupling.py`:

- `test_assignment_defaults_content_and_retry_bytes` (lines 76-78)
- `test_lifecycle_reactivation_and_archived_retry_preserve_boss_body` (lines 93-96 and 113-115)
- `test_retry_under_tiny_budget_is_read_only` (lines 416-420)
- `test_assignment_retry_on_legacy_campaign_without_status` (lines 539-542)

Each repeats an existing boss assignment and asserts that every markdown file has the same bytes as before. The behavior is documented: the development workflow says a consistent retry of `boss_assign_campaign` "is read-only".

The autouse fixture `_default_identity` in `tests/conftest.py` (lines 16-28) replaces `git_utils.current_git_user` and `frontmatter_utils.utcnow` with fixed values. None of these tests changes them between the assignment and the retry.

## Change the tests would miss

In `assign_campaign` (`src/cac/core/coupling.py`, lines 233-241), keep the path returned by `boss._load`, and restamp and rewrite the boss just before the retry branch returns:

```python
original = path.read_bytes()
frontmatter_utils.stamp_updated(goal, root)
_write_boss(root, path, goal, original)
```

In real use, every retry would then change the boss's `updated_on` and `updated_by`, even for a completed or archived boss. The same pattern already exists elsewhere: `encounter.assign_dependency` restamps and rewrites when the dependency is already present.

Why the tests would still pass:

1. The first assignment stamps the boss with the fixed user and time and writes it with `_write_boss`. Later lifecycle steps do the same.
2. On the retry, `stamp_updated` sets the same two keys to the same values.
3. `_write_boss` writes the same header and keeps the original line ending and body bytes, so the file is identical.
4. `files(tmp_path) == before` holds. In the tiny-budget test the budget error is still raised after the write.

These tests would still catch a retry that changed anything other than the stamps, such as the campaign body.

## Search for other tests that catch it

None found. The other tests that repeat an assignment are:

- `tests/core/test_campaign_bosses.py::test_group_creation_aliases_ownership_and_frozen_design`: compares file bytes under the same frozen values.
- `tests/mcp/test_coupling.py::test_promotion_lifecycle_and_inspection` and `test_assignment_retry_on_legacy_campaign_without_status`: check only the returned values.
- `tests/cli/test_coupling.py::test_assignment_retry_on_legacy_campaign_without_status`: checks only the exit code and output.

## What a better test would check

Before the retry, use the existing `identity` fixture to set a different user and a later time, then compare the file bytes as now. Doing this in the first two tests would cover the draft, completed and archived retries. Changing the time matters because stamps have one-second precision.

## Related

q008 (promoted to b024) covers the opposite gap for rumors: stamps that should change but are not checked. This quest is about stamps that must not change.
