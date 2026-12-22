---
archived: false
campaign: c020-release-readiness-and-test-gaps
created_by: John Hoff
created_on: '2026-12-22T16:49:50Z'
depends_on: []
kind: scripted
name: e001-record-lifecycle-tests
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T17:13:29Z'
---

# Encounter

## Requirements

Add the missing lifecycle tests for the `rumor`, `quest` and `ruling` core modules (boss b024), and show through `mutant_check.py` that each listed mutant is caught.

- **`rumor`:** add the tests quests q004 to q012 describe. Together they cover 14 mutants that survived the full suite.
- **`quest` and `ruling`:** add the same tests where the equivalent mutant applies and the module's own tests do not already catch it.
- **Tests only.** Files changed: `tests/core/test_rumor.py`, `tests/core/test_quest.py` and `tests/core/test_ruling.py` under `packages/crypts-and-commits/`. If a new test fails on the unchanged source, first check that the test is right. If it is, that is a real bug: record it on this encounter and ask the developer before changing source. A source change would also need the documentation question in the Plan answered again.
- No existing test is weakened, skipped or removed.

### Mutants

Each number is one mutant. "Covered" means that reading the module's tests suggests an existing test already catches it; the first check run confirms or corrects that.

| # | Quest | Behavior removed | rumor | quest | ruling |
| --- | --- | --- | --- | --- | --- |
| 1 | q004 | `*_path` refuses a name that is both live and archived | add | add | add |
| 2 | q004 | the list function refuses that overlap | add | add | covered |
| 3 | q005 | an archived record flagged `archived: false` is rejected | add | add | add |
| 4 | q005 | a promoted record with no boss is rejected; for `ruling`, a resolved record with no `resolution` | add | add | covered |
| 5 | q005 | a promoted record with an empty boss is rejected; for `ruling`, a resolved record with a blank `resolution` | add | add | add |
| 6 | q006 | a whitespace-only promotion message is stored as `None` | add | add | not applicable: no promotion, and narratives are required |
| 7 | q007 | a resolved record cannot be resolved a second way without reopening | add (promoted, then dismiss) | add (promoted, then dismiss) | add (noted, then canonize) |
| 8 | q008 | update refreshes the updated stamps | add | add | add |
| 9 | q008 | renumber refreshes the updated stamps | add | add | not applicable: no renumbering |
| 10 | q008 | archive refreshes the updated stamps | add | add | add |
| 11 | q009 | a failed archival removes the new archived copy | add | add | add |
| 12 | q010 | non-Markdown files are left out of lists | add | add | add |
| 13 | q011 | the get result carries the summary only at the top level | add | covered | add |
| 14 | q012 | an archive-inclusive list is in name order | add | add | add |

That is 40 applicable mutants: 14 in `rumor`, 14 in `quest` and 12 in `ruling`.

Out of scope: repeating the same resolution from its own status, such as dismissing a dismissed rumor. No quest reports it; it is captured as rumor r028.

## Rationale

The first mutation-testing run (travel `mutation-testing-20261222T064617Z`) showed that these behaviors could be removed from `rumor` without any test failing. Several protect the records themselves. Without them, a name conflict after a branch merge could be resolved silently, a dismissed rumor could keep its boss link and become unreadable, or a failed archival could leave two copies.

`quest` and `ruling` share most of this code by copy, so a fix to the `rumor` tests alone would leave the same gaps next door. A ruling has no boss link, but its `resolution` plays the same part: a canonized or noted ruling must carry a nonblank one. The first independent review of this encounter removed the blank check from `ruling` in a disposable copy, and the full suite still passed (2076 tests).

The tests go in each module's own test file rather than in one test shared across the three modules. This repeats some code, but it follows the existing layout, where each source module has a matching test module, and `mutant_check.py` uses that file for its quick check. The modules also differ in names, statuses and setup.

## Plan

1. Run `baseline` for `rumor`, `quest` and `ruling` with `uv run python packages/crypts-and-commits/tools/mutant_check.py`. Each must report `survived`, meaning the unchanged tests pass from the copy.
2. Before adding tests, check the 26 `quest` and `ruling` mutants against each module's own tests, one check per command. Record which survive. A mutant that is already killed needs no new test. The 14 `rumor` survivors are already confirmed and are not re-run at this point.
3. Add the tests. Each guard that can be lost alone gets its own test or parameter case, so a failure points to one behavior:
   - **Live and archived (1, 2):** archive a resolved record, then write a live copy with the same name. Assert that reading it raises the module's error, and separately that listing raises it with and without `include_archived`. The messages differ in case ("is ambiguous" when reading, "Ambiguous live/archive" when listing) and `pytest.raises(match=...)` is case-sensitive, so match each function's own wording.
   - **Damaged metadata (3, 4, 5):** start from an archived record and set `archived` to `False`; for `rumor` and `quest`, start from a promoted record and set `boss` to `None` and to an empty string; for `ruling`, start from a noted record and set `resolution` to whitespace. Assert the module's error, matching the message of the guard under test.
   - **Whitespace message (6):** add `"  "` to the promotion test's message cases. The test now expects `message or None`, which would keep the whitespace, so change the expected `resolution` and history message to `None` for blank text.
   - **Second resolution (7):** assert the refusal and that the file's bytes are unchanged.
   - **Stamps (8, 9, 10):** use the existing `identity` fixture to change both the user and the time immediately before the operation under test, then assert the new `updated_by` and `updated_on`. For archival this must come after the step that resolves the record, because that step also refreshes the stamps and would hide a missing one.
   - **Failed archival (11):** build the index, resolve the record, then make `Path.unlink` raise `OSError` only for the live file, because recovery itself must still be able to delete the archived copy. Assert that the live bytes are unchanged, no archived file exists, the index is `fresh`, and search still finds the record as unarchived.
   - **Stray file (12):** place a `.txt` file beside one record and assert the list with and without a status filter. For `ruling`, give it a valid ruling name such as `c002-e001-notes.txt`, so the test checks the file filter and not name validation.
   - **Get result (13):** assert that the summary is at the top level and not in `metadata`.
   - **Order (14):** archive the lowest-named record and assert the archive-inclusive list is in name order.
4. Run the three test files on the unchanged source. All must pass.
5. Check all 40 applicable mutants against each module's own tests, one check per command. For `rumor`, use the exact original and replacement text from the quests. For the others, use the same change adapted to the module. Each must report `killed` by a test that checks the removed behavior, not by an unrelated failure.
6. Record the results on this encounter: every mutant, its result before and after, and the test that kills it.

No documentation, changelog, CLI, MCP or skill change is needed, because no behavior changes.

## Verification

- All 40 applicable mutants report `killed`, none `broken` or `timeout`, and a listed failing test is one that checks that behavior: the new test, or the existing one for a covered mutant.
- The two `ruling` mutants marked not applicable have a stated reason, checked against the source.
- `git status` shows changes only in the three test files and sourcebook records.
- `uv run pytest -q` passes from the repository root with no new skips, `uv run ruff check .` reports no errors and `uv run ruff format .` leaves no differences.

Limit: a killed mutant shows that the listed change is caught. It does not show that every other fault in these modules would be.

## Log

### Review - 2026-12-22T16:58:22Z - John Hoff

Independent review: PASS-WITH-NOTES, recommend PROCEED. The Plan is consistent with all applicable lore. Verification carries the full pytest and ruff gates (clean-tests-and-lint). The no-documentation decision is justified by there being no behavior change, and is reopened if source changes (workflow-doc-source-of-truth). cli-mcp-parity, console-best-practices and skills-authored-only-in-templates are not engaged by a tests-only change. Checked by reading the source and tests, without running mutants: the 40-mutant count, the two `ruling` exclusions and the three "covered" entries hold, and the setups for ambiguity, stamps, failed archival and stray files target the intended guards. Notes: (1) the mutant 1 tests must match "is ambiguous", because a copied archived record would otherwise raise a different error and hide the missing guard; (2) record the exact adapted original and replacement text for each `quest` and `ruling` mutant. Not verified: the earlier full-suite result for the `ruling` blank-resolution mutant; Plan step 2 re-checks that mutant against the module tests. Rationale: the scope matches b024, each test is tied to one removable behavior, and the results are checked by mutation rather than assumed.

### Message - 2026-12-22T16:58:28Z - John Hoff

Responses to the second review's notes, to handle during execution: (1) the mutant 1 tests read the record through `*_path` or `read_metadata` and match "is ambiguous", because a bare `pytest.raises` would pass on the archive-flag error; (2) the results record the exact original and replacement text used for each `quest` and `ruling` mutant. The unverified items (the `ruling` blank-resolution survivor and the three "covered" entries) are settled by the check run in Plan step 2.

### Message - 2026-12-22T17:08:35Z - John Hoff

Execution and verification results.

**Outcome.** All 40 applicable mutants are killed, none `broken` or `timeout`, each only by the test written for that behavior (or the existing one where covered). No new test failed on unchanged source because of a source fault, so no source changed.

**Before (26 `quest` and `ruling` mutants, module scope).** The three baselines reported `survived` (rumor 47, quest 68, ruling 59 passed). 23 mutants survived, including the `ruling` blank resolution. The three marked covered were killed: quest 13 by `test_get_payload_separates_summary`, ruling 2 by `test_list_refuses_live_archive_overlap`, ruling 4 by `test_load_rejects_resolved_status_without_resolution`. The 14 `rumor` mutants had already survived the full suite in the wanderer's run.

**After (all 40, module scope), killed by:**

| # | Test (same name in each module unless noted) |
| --- | --- |
| 1 | `test_reading_refuses_a_name_both_live_and_archived` |
| 2 | `test_list_refuses_live_archive_overlap` (both `include_archived` cases in rumor and quest; existing test in ruling) |
| 3 | `test_archived_record_flagged_unarchived_is_rejected` |
| 4 | `test_promoted_record_without_a_boss_is_rejected[None]`; ruling: existing `test_load_rejects_resolved_status_without_resolution` |
| 5 | `test_promoted_record_without_a_boss_is_rejected[]`; ruling: `test_resolved_record_with_blank_resolution_is_rejected` |
| 6 | the whitespace case of `test_promote_links_only_the_rumor_and_accepts_short_boss_refs` / `..._the_quest_...` |
| 7 | `test_dismiss_refuses_promoted_rumors` / `..._quests`; ruling: `test_canonize_refuses_noted_rulings` |
| 8, 9, 10 | `test_edits_refresh_the_updated_stamps[update]`, `[renumber]`, `[archive]` (no renumber in ruling) |
| 11 | `test_failed_archive_recovers_files_and_index` |
| 12 | `test_list_ignores_files_that_are_not_markdown` |
| 13 | `test_get_payload_separates_summary` (existing in quest) |
| 14 | `test_archive_inclusive_list_is_in_name_order` |

**Exact replacements.** `rumor` uses the text in q004 to q012. `quest` uses the same text, except that mutant 8's context ends in `def update_quest`. `ruling` uses the same text for 1, 2, 3, 10, 11, 12, 13 and 14, and otherwise:

- 4: `resolved != (isinstance(resolution, str) and bool(resolution.strip()))` becomes `resolved != ((resolved and resolution is None) or (isinstance(resolution, str) and bool(resolution.strip())))`
- 5: `(isinstance(resolution, str) and bool(resolution.strip()))` becomes `isinstance(resolution, str)`
- 7: `("recorded",), "canonized"` becomes `("recorded", "noted"), "canonized"`
- 8: the `stamp_updated` line is removed from the block that ends in `def _transition`

The two exclusions were checked against the source: `ruling` has no promotion (6) and no renumbering (9).

**Deviation.** The Plan asks for one check per command. The before run did that. For the after run, one command started all 40 checks, each still its own `mutant_check.py` process with its own disposable copy and time limit, six at a time. It took 40 seconds, well under the command limit, and every check reported.

**Gates.** The full suite passes: 2,148 tests, none skipped (2,109 before, plus 39 new cases). It was run as six parallel parts that together cover every collected test, not as one `uv run pytest -q`. The two warnings are the known phase-guide budget ones (b021). `uv run ruff check .` is clean and `uv run ruff format` leaves no differences. Only the three test files and sourcebook records changed.

### Completed - 2026-12-22T17:13:29Z - John Hoff

Developer confirmed completion. All 40 applicable mutants are killed, 2,148 tests pass and ruff is clean.
