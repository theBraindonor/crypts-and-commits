---
archived: false
bosses:
- b033-campaign-membership-and-schema-check-test-gaps
- b034-normalize-record-line-endings
created_by: John Hoff
created_on: '2026-12-23T04:22:04Z'
name: c027-line-endings-and-test-gaps
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T04:52:07Z'
---

# c027 Line endings and test gaps

## Objective

Complete b033 and b034 before the 0.5.0 release: fix the Windows line-ending bug in stored records, and close four test gaps that wanderers found.

## Tactics

Two scripted encounters, one per goal. Neither depends on the other. The fix goes first, because it is the part that matters to users of the release.

1. **Record line endings (b034).** Normalize `\r\n` and lone `\r` to `\n` in the body, once, in `core/frontmatter_utils.py::write_post`, before the file is written and before the search index is updated. Cover it through `core` and through the CLI's `--body-file`, and add it to the changelog's unreleased notes.
2. **Test gaps (b033).** Tests only:
   - the order of campaign bosses beyond small numbers (q030);
   - reading a stored `bosses` list that is out of order (q031);
   - the missing malformed membership shapes (q032);
   - the schema check's no-write test, under a different Git user and a later time (q033).

## Settle in encounter design

- Whether summaries, other frontmatter values and log messages need the same normalization as the body.
- How to test the fix on every platform, since the extra carriage return appears only on Windows.
- How to apply the restamping change from q033 with `mutant_check.py`, which makes one text replacement in a disposable copy.

## Constraints

- If a new test for b033 fails against the unmodified code, that is a product bug. Stop and decide with the developer instead of adjusting the test.
- Mutations run only through `mutant_check.py`, in its disposable copy.

## Out of scope

- Repairing records already damaged by the line-ending bug.
- Changing the line endings of files that CAC writes outside the sourcebook.
- Looking for further test gaps, and merging or removing the overlapping world tests from q034.
- The 0.5.0 release itself.

## Success conditions

- Every success condition in b033 and b034 is met.
- Every mutant listed in q030, q031 and q032, and the restamping change in q033, makes at least one test fail.
- The new tests for b034 fail without the fix.
- `uv run pytest -q` passes and ruff is clean.

## After this campaign

The developer can release 0.5.0. After that, r033 (trying wanderers in other projects) can be planned.

## Log

### Completed - 2026-12-23T04:52:07Z - John Hoff

b033 and b034 are achieved in two completed encounters, e001 and e002.

- **Line endings (b034):** record bodies and log messages supplied with Windows line endings or lone carriage returns are stored with plain line breaks, for every record type, through MCP and the CLI. The rule sits once in `write_post`. The check that protects a campaign's recorded log uses the same rule, so it accepts any of the three line endings and still refuses an edit that drops the log. Summaries and other frontmatter values are unchanged, because they were never damaged.
- **Test gaps (b033):** tests now cover the order of campaign bosses, stored lists that are out of order or malformed, and the promise that the schema check never writes. Only tests changed, and no product bug was found.

Verification: all 2,279 tests pass and ruff is clean. All four planned mutations for e001 were caught. All nine for e002 survived before the new tests and were caught after them, which also confirmed q033, until then argued only from reading the code.

What worked: the first independent review of e001 found that the campaign log check would still refuse a lone carriage return. Running e002's mutations before changing any test showed that the gaps were real and not already closed.

Limits: everything ran on Windows only. Records already saved with extra blank lines are not repaired.

What remains: q030-q033 and r036 are promoted to these goals and can be archived in the next planning session. No rulings or rumors came from this campaign. The 0.5.0 release comes next, and after it r033, trying wanderers in other projects.
