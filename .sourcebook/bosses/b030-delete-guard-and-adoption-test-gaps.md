---
archived: false
campaign: c025-delete-guard-and-recovery-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:50:45Z'
depends_on: []
name: b030-delete-guard-and-adoption-test-gaps
status: vanquished
summary: 'Tests only: close seven gaps found by the mutation-testing and unit-test-smells
  wanderers (q014-q019, q023). Six let the region or campaign delete guards in `referrers`
  break unnoticed, leaving records that name a deleted region or refusing valid deletes.
  The seventh hides an unwanted campaign rewrite when an adoption request names only
  existing members, because the test clock and user are frozen.'
updated_by: John Hoff
updated_on: '2026-12-23T03:10:16Z'
---

# b030 Delete guard and adoption test gaps

## Goal

Make the tests fail when the delete guards in `cac.core.referrers` stop protecting references or start refusing valid deletes, and when adopting only existing members rewrites the campaign.

## Rationale

The current code is correct. The wanderer runs of 2026-12-22 showed that it could regress without a failing test. For the six `referrers` gaps, each change passed the full suite. The adoption gap was found by reading the code.

## Scope

In `tests/core/test_referrers.py`:

- **q014:** an encounter in a later campaign blocks deleting its region, including when an earlier campaign has no encounters or has only unrelated ones.
- **q015:** an encounter of any status in an unarchived campaign blocks deleting its region.
- **q016:** disabled lore still blocks deleting a region it is assigned to.
- **q017:** both enabled and disabled wanderers block deleting their region.
- **q018:** a ruling of one campaign does not block deleting another campaign.
- **q019:** a record blocks only the exact region it names, not one whose name is a prefix of it. This covers lore, encounters and wanderers.

In `tests/core/test_campaign_bosses.py`:

- **q023:** before the adoption request that names only existing members, the test sets a different user and a later time through the `identity` fixture, so a rewrite changes the file.

Out of scope: source changes, and the frozen-clock comparison in `test_draft_replacement_noop_release_and_log`, which q023 explains is already covered by another test.

## Decisions (planning 2026-12-22)

- **Order:** this goal no longer depends on b025. It waited so that second runs on `referrers` and `campaign_bosses` could rediscover these gaps. The second runs chose other modules and the developer accepted them, so no run is left to wait for.

## Success conditions

- The new and changed tests pass on the current code.
- With each quest's change applied through `mutant_check.py`, at least one of these tests fails. q023's change writes a file, so its encounter follows the exception in the `crypts-and-commits` region.
- No source file changes.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level.
