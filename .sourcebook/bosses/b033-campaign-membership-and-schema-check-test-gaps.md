---
archived: false
campaign: c027-line-endings-and-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:16:14Z'
depends_on: []
name: b033-campaign-membership-and-schema-check-test-gaps
status: vanquished
summary: 'Add or strengthen tests for four wanderer findings (q030-q033): the order
  of campaign bosses beyond small numbers, reading an out-of-order stored bosses list,
  four malformed stored membership shapes, and the schema check''s no-write test,
  which cannot see a rewritten timestamp. Tests only; no product code change is expected.'
updated_by: John Hoff
updated_on: '2026-12-23T04:52:07Z'
---

# b033 Campaign membership and schema check test gaps

## Goal

Make the `crypts-and-commits` tests catch four kinds of breakage that wanderers showed, or argued from the code, would go unnoticed today. Each quest holds the full evidence and a suggested check.

1. **Order of campaign bosses (q030).** Test `campaign_bosses.validate` with a shuffled list that includes `b999` and `b1000`, two bosses with the same number, and unnumbered names.
2. **Stored order on read (q031).** Test a campaign whose stored `bosses` list is out of order: reading returns the canonical order, and selecting the same bosses again changes no file.
3. **Malformed stored membership (q032).** Add the missing stored shapes to `test_malformed_storage_rejected_without_repair`: a `bosses` value that is not a list, an invalid boss name, `boss` and `bosses` both present with one of them empty, and an empty legacy `boss`.
4. **Schema check never writes (q033).** Change the Git user and the clock before the check in `test_check_schema_version_never_writes`, so that a restamped world file is detected.

## Rationale

The first three protect guards and ordering that decide what a campaign's membership is. Without them, a damaged record could be accepted, and a later write could erase the evidence. The fourth protects the documented promise that bootstrap only reports a schema difference. It has the same cause as q013 and q023, which b028 and b030 fixed elsewhere.

## Evidence

- q030-q032 come from mutation checks: each mutant survived the module tests and the full suite at 3277d4d.
- q033 comes from reading the code and was not run.
- The tests the quests suggest were not run either.

## Likely touch points

- `tests/core/test_campaign_bosses.py` and `tests/core/test_world.py` under `packages/crypts-and-commits`.
- No change to `src/cac` is expected. If a new test fails against the current code, that is a product bug: stop and decide with the developer.

## Success conditions

- Every mutant listed in q030, q031 and q032 makes at least one test fail.
- The restamping change described in q033 makes `test_check_schema_version_never_writes` fail.
- The new tests pass against the unmodified code.
- `uv run pytest -q` passes and ruff is clean.

## Out of scope

- Looking for further gaps in these modules.
- Merging or removing the overlapping world tests in q034, which was dismissed.

## Open questions

None.
