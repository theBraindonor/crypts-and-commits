---
archived: false
campaign: c022-coupling-retry-test-gap
created_by: John Hoff
created_on: '2026-12-22T20:38:43Z'
depends_on: []
name: b028-coupling-retry-test-gap
status: vanquished
summary: Make the coupling tests notice if repeating a boss assignment rewrites the
  boss. Today a shared fixture freezes the clock and Git user, so a retry that restamped
  the record would leave identical bytes and break the documented read-only behavior
  unnoticed. Two tests change the user and time before each retry. Tests only; the
  current code is correct.
updated_by: John Hoff
updated_on: '2026-12-22T20:54:23Z'
---

# b028 Coupling retry test gap

## Goal

Make the tests fail if repeating an existing boss assignment ever rewrites the boss record.

## Rationale

Promoted from q013, found by the first `unit-test-smells` run and confirmed in c021/e004. The development workflow says that a consistent retry of `boss_assign_campaign` is read-only. The tests check this by comparing file bytes, but a shared fixture freezes the clock and the Git user, so a retry that restamped the boss would write identical bytes. In c021/e004 that change survived all 2,148 package tests.

The current code is correct. This is a test gap, not a bug.

## Scope

- In `packages/crypts-and-commits/tests/core/test_coupling.py`, set a different user and a later time through the existing `identity` fixture before each retry in:
  - `test_assignment_defaults_content_and_retry_bytes`
  - `test_lifecycle_reactivation_and_archived_retry_preserve_boss_body`, for both the completed and the archived retry
- Compare the file bytes as the tests do now.

Out of scope: source changes, and the other two tests q013 names, because these two already cover the draft, completed and archived retries.

## Notes for the campaign

- c021/e004 tried this fix in scratch copies: the edited tests pass on the current code and fail on q013's change.
- Pytest stops at the first failure, so the archived retry needs its own check, with the identity changed only before that retry.
- q013's change writes a file, which the `crypts-and-commits` region does not allow for `mutant_check.py` mutations. The exception in c021/e004 was for that encounter only, so repeating the check needs a new developer decision in the campaign.

## Success conditions

- Both tests pass on the current code.
- With q013's change applied, both tests fail, and the archived retry is shown to catch it separately.
- No source file changes.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level. The mutation exception is decided in the campaign.
