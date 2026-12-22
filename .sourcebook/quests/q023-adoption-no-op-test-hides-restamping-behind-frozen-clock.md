---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T20:59:11Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: renumbered from q014 after a collision between parallel
    wanderer runs, then promoted to b030.'
  'on': '2026-12-22T21:50:54Z'
name: q023-adoption-no-op-test-hides-restamping-behind-frozen-clock
origin: unit-test-smells wanderer run unit-test-smells-20261222T205717Z at e2f3f96
resolution: 'Planning 2026-12-22: renumbered from q014 after a collision between parallel
  wanderer runs, then promoted to b030.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: unit-test-smells-20261222T205717Z
status: promoted
summary: The only test that adopting existing members is read-only compares file bytes
  while the shared fixture freezes the clock and Git user. An all-member adopt_bosses
  request that restamped and rewrote the campaign would produce identical bytes, so
  the documented read-only behavior could break unnoticed.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:54Z'
wanderer: unit-test-smells
---

# The adoption no-op test cannot see a rewritten timestamp

Module: `cac.core.campaign_bosses` (its test file; the behavior itself is in `cac.core.coupling`). Kind of smell: mocking. This finding comes from reading the code; nothing was run.

## Test

`packages/crypts-and-commits/tests/core/test_campaign_bosses.py::test_adoption_keeps_members_and_all_member_request_is_read_only`, lines 426-430:

```python
before = files(tmp_path)

campaign.adopt_bosses(tmp_path, "c001-work", ["b002-goal", "b001"], "Nothing new")

assert files(tmp_path) == before
```

The behavior is documented: the tool reference says a request "whose bosses are all already members is read-only", and the `adopt_bosses` docstring and the MCP and CLI descriptions say the same.

The autouse fixture `_default_identity` in `tests/conftest.py` (lines 16-28) replaces `git_utils.current_git_user` and `frontmatter_utils.utcnow` with fixed values. This test never changes them.

## Change the test would miss

In `adopt_bosses` (`src/cac/core/coupling.py`, lines 406-407), restamp and rewrite the campaign before the early return:

```python
if not added:
    frontmatter_utils.stamp_updated(post, root)
    frontmatter_utils.write_post(root, path, post)
    return path
```

In real use, every all-member request would then change the campaign's `updated_on` and `updated_by`.

Why the test would still pass:

1. The adoption on line 425 stamps the campaign with the fixed user and time, and writes it with `frontmatter_utils.write_post`.
2. On the no-op request, `stamp_updated` sets the same two keys to the same values.
3. `write_post` writes the same metadata and body in the same format, so the file is identical.
4. `files(tmp_path) == before` holds, and the later assertion on `bosses` is unaffected.

Restamping the member bosses with `_write_boss` would be missed in the same way. The test would still catch a no-op that changed anything else, such as an added Log entry.

## Search for other tests that catch it

None found. The only other tests that call adoption are `tests/cli/test_campaign.py::test_adopt_bosses_matches_mcp_membership_and_errors` and `tests/mcp/test_campaign.py::test_adopt_bosses_on_open_campaign_and_reactivated_refusal`. Neither makes an all-member request.

## What a better test would check

Before the no-op request, use the existing `identity` fixture to set a different user and a later time, then compare the file bytes as now.

## Related

- q013 (promoted to b028) is the same cause for repeated boss assignment, in `assign_campaign`. Its fix changed only `test_coupling.py`, and does not reach `adopt_bosses`.
- `test_draft_replacement_noop_release_and_log` (lines 80-83) makes the same frozen comparison for a same-set `set_bosses` request, and changes the user only afterwards. It is not part of this finding, because `test_legacy_reads_and_noop_are_side_effect_free_then_write_normalizes` would catch a campaign rewrite there: its hand-written file has no final newline, and `write_post` adds one. Moving the `identity` call before the no-op would make that check direct.
