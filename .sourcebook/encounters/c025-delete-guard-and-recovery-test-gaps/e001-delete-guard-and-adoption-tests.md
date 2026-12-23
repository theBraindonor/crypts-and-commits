---
archived: false
campaign: c025-delete-guard-and-recovery-test-gaps
created_by: John Hoff
created_on: '2026-12-23T02:46:47Z'
depends_on: []
kind: scripted
name: e001-delete-guard-and-adoption-tests
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T02:57:59Z'
---

# e001 Delete guard and adoption tests

## Requirements

Complete b030: make the tests fail when `cac.core.referrers` stops protecting references or refuses a valid delete, and when adopting only existing members rewrites the campaign.

In `packages/crypts-and-commits/tests/core/test_referrers.py`, check that:

- **q014:** an encounter in a later campaign blocks deleting its region, when an earlier campaign has no encounters and another has only an unrelated one.
- **q015:** an encounter of any status in an unarchived campaign blocks deleting its region.
- **q016:** disabled lore still blocks deleting a region it is assigned to.
- **q017:** a wanderer blocks deleting its region whether it is disabled or enabled.
- **q018:** a ruling of one campaign does not block deleting another campaign.
- **q019:** lore, encounters and wanderers that name `backend-api` do not block deleting `backend`.

In `packages/crypts-and-commits/tests/core/test_campaign_bosses.py`:

- **q023:** `test_adoption_keeps_members_and_all_member_request_is_read_only` notices a campaign rewrite that changes only `updated_by` and `updated_on`.

Prove each one with the mutations listed in the plan. Change no source file and no other test.

## Rationale

The current code is correct. The wanderer runs of 2026-12-22 showed that it could regress without a failing test. For q014-q019, each change passed the full suite. q023 was found by reading the code.

**Why it matters.** Without q014-q017, a region could be deleted while records still name it. Without q018 and q019, a valid delete could be refused, with an error naming unrelated records.

**Why q023's test misses a rewrite.** It compares file bytes before and after the request, but the autouse fixture `_default_identity` in `tests/conftest.py` freezes the Git user and the clock. A rewrite with the same stamps leaves identical bytes. Setting another user and a later time through the `identity` fixture just before the request makes it visible. c022/e001 fixed the same weakness in `test_coupling.py` this way.

**Why new tests instead of a larger fixture.** The `linked` fixture in `test_referrers.py` is shared by several exact-list assertions. Adding records to it would change what those tests check, so each new test builds only the records it needs.

**The file-writing mutation.** q023's mutation rewrites a campaign file. The `crypts-and-commits` region allows this in a campaign encounter when the finding is about an unwanted write. The plan must name the exact mutation, which may write only through existing `cac` functions on the folder the test passes in, and every test that reaches the changed code must first be confirmed to use a temporary folder. Steps 3 and 5 meet those conditions, so no new exception is needed.

## Plan

1. **Add the referrer tests.** Import `wanderer`. Each refusal check asserts the exact `region_referrers` list, then that `region.delete_region` raises `ReferencedRecordError` and the region still exists.
   - `test_region_referrers_scan_every_campaign` (q014): three campaigns in name order: one without encounters, one whose encounter names another region, and one whose encounter names the region. Only the third campaign's encounter is listed.
   - `test_live_encounter_of_any_status_blocks_region_delete` (q015): parametrized over `config.ENCOUNTER_STATUSES`. The encounter reaches each status through the `encounter` functions, and the test asserts that status before checking the guard.
   - `test_disabled_lore_blocks_region_delete` (q016): assign the lore, disable it, then check.
   - `test_wanderer_blocks_region_delete_whether_enabled_or_not` (q017): parametrized over disabled and enabled, with the state set through `wanderer.set_enabled`.
   - `test_campaign_delete_ignores_other_campaigns_rulings` (q018): a ruling is recorded in the first of two campaigns. The second has no referrers and is deleted. The first still lists the ruling.
   - `test_region_match_is_exact` (q019): one lore entry, one encounter and one wanderer name only `backend-api`. `backend` has no referrers and is deleted. `backend-api` lists all three.
2. **Edit the adoption test (q023).** Add the `identity` fixture and call `identity(user="Jane Doe", when=datetime(2026, 8, 1, tzinfo=UTC))` after `before` is captured and just before the all-member request, with one short comment saying why. Import `UTC` and `datetime`. Change no assertion.
3. **Confirm that q023's write is safe before running it.** List every test in the package that reaches `adopt_bosses`, directly or through the CLI or MCP, and confirm that each uses a temporary folder. If one does not, stop and bring it to the developer.
4. **Prove the referrer tests** with `mutant_check.py`, one mutation per command. `baseline referrers` must report `survived`. Each check below must report `killed`, with the named test among the failing tests. If another test also fails, explain why.

   | Gap | Text replaced in `referrers.py` | Replacement | Test that must fail |
   | --- | --- | --- | --- |
   | q014 | `continue`, with the following `for path in sorted` line | `break`, same line | `test_region_referrers_scan_every_campaign` |
   | q014 | `in campaign.list_campaigns(root):` | `in campaign.list_campaigns(root)[:1]:` | the same test |
   | q015 | `if name in (frontmatter.load(path).get(encounter.REGIONS_KEY) or []):` | `if (post := frontmatter.load(path)).get("status") != "STATUS" and name in (post.get(encounter.REGIONS_KEY) or []):` | the `STATUS` case of the q015 test |
   | q016 | `if name in (metadata.get(lore.ASSIGNED_REGIONS_KEY) or []):` | `if metadata.get("enabled") and name in (...)` | `test_disabled_lore_blocks_region_delete` |
   | q017 | `if name in (metadata.get(wanderer.REGIONS_KEY) or []):` | `if not metadata.get("enabled") and name in (...)` | the enabled case of the q017 test |
   | q018 | `if metadata.get("campaign") == name:` | `if metadata.get("campaign"):` | `test_campaign_delete_ignores_other_campaigns_rulings` |
   | q019 | the region check for lore, for encounters and for wanderers, one at a time | `if any(item.startswith(name) for item in (...)):` | `test_region_match_is_exact` |

   `(...)` stands for the original list expression, unchanged.

   - q015 is checked once for each of the five statuses. The quest tried only `completed`. Its mutation loaded the file twice; this form loads it once, as the current code does, and ignores the same encounters.
   - q017 is also checked with `if metadata.get("enabled") and name in (...)`, which must fail the disabled case.
   - q019's lore and wanderer mutations are new, because the quest tried only the encounter check.
5. **Prove the adoption test.** In `cac.core.coupling`, replace

   ```python
       if not added:
           return path
   ```

   with

   ```python
       if not added:
           frontmatter_utils.stamp_updated(post, root)
           frontmatter_utils.write_post(root, path, post)
           return path
   ```

   Use `--full`, because a plain check runs only `test_coupling.py`. `baseline coupling --full` must report `survived`. The mutation must report `killed`, with the edited adoption test as the only failure. If another test fails, explain why.

   Then repeat the mutation in the session's scratch folder, on a copy of the files `mutant_check.py` needs, with only the new `identity` call removed. It must report `survived`. This confirms the gap, which has so far only been found by reading. If running the copied script is not permitted, stop and bring it to the developer.
6. **Run the full checks** listed under Verification.

If a new test fails on the current code, stop. Capture the defect as a rumor and ask the developer how to proceed.

## Verification

- The diff outside `.sourcebook` touches only the two test files. No existing assertion is changed or removed.
- The tests found in step 3 are listed by file, with the conclusion that all use temporary folders, before step 5 runs.
- Both baselines report `survived`, and every mutation in steps 4 and 5 reports `killed` with the intended test failing. The completion record lists the failing tests for each.
- The control run without the `identity` call reports `survived`.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean.

**Limits.** The checks show that these tests catch the listed changes, not every way the guards or adoption could break. Restamping the member bosses instead of the campaign, which q023 also mentions, is not tried separately; the same byte comparison covers their files.

## Log

### Review - 2026-12-23T02:48:38Z - John Hoff

Independent review: PASS-WITH-NOTES, recommend PROCEED. The encounter honors clean-tests-and-lint: full pytest and ruff gates, no weakened assertions, and a stop-and-ask rule if a new test exposes a defect. cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth are not triggered, because only two test files change and all source mutations stay in disposable copies. The q023 file-writing mutation meets the region's exception: it is named exactly, writes only through existing cac functions on the test's root, and is preceded by a temporary-folder check of every test that reaches adopt_bosses. By reading, not running, the reviewer confirmed that each replaced text occurs once and that the mutations should fail the intended tests. Notes: (1) the step 5 control run must use --full, since a plain coupling check would report survived without running the adoption test; (2) the q018 test must open the first campaign before recording its ruling; (3) the draft case of the q015 mutation will probably also fail existing tests, to be explained as step 4 requires. Not verified: the contents of b030 and the quests, and whether running a scratch copy of mutant_check.py is permitted, for which the plan already has a stop condition. Proceeding is recommended because the scope is narrow, the proof steps are specific, and the notes can be handled during execution.

### Message - 2026-12-23T02:48:40Z - John Hoff

Responses to the review notes, all handled during execution. (1) The step 5 control run uses --full, and the completion record gives the exact command. (2) The q018 test opens the first campaign before recording its ruling. (3) Existing tests that also fail under the q015 draft mutation, or under any other, are listed and explained in the completion record. If the scratch copy of mutant_check.py may not be run, execution stops there and the developer decides.

### Opened - 2026-12-23T02:49:11Z - John Hoff

Developer approved opening after the passing independent review, 2026-12-22.

### Completed - 2026-12-23T02:57:59Z - John Hoff

Developer confirmed completion, 2026-12-22. All seven gaps in b030 are closed.

Change. test_referrers.py: six new tests (11 cases), one shared helper and the imports. test_campaign_bosses.py: one import, the identity fixture, one identity call and one comment. No existing assertion changed and no source file changed. The first version of the disabled-lore test read a field that does not exist; it was corrected before any mutation ran.

Safe writes. Before q023's mutation ran, the tests that reach adopt_bosses were confirmed to be in core/test_campaign_bosses.py, cli/test_campaign.py and mcp/test_campaign.py. All use tmp_path, directly or through the autouse fixture that changes into it. mcp/test_server.py only lists the tool name.

Referrer mutations (check referrers, 21 tests), with failing tests as reported:
- q014, break instead of continue: test_region_referrers_scan_every_campaign.
- q014, first campaign only: the same test.
- q015, draft: the draft case of test_live_encounter_of_any_status_blocks_region_delete, plus test_refused_delete_lists_every_referrer_and_changes_nothing (region case), test_region_match_is_exact, test_region_referrers_list_lore_and_live_encounters and test_region_referrers_scan_every_campaign. Those four use draft encounters.
- q015, reviewed, open, completed and abandoned, each alone: only the matching case.
- q016: test_disabled_lore_blocks_region_delete.
- q017, enabled ignored: the enabled case of test_wanderer_blocks_region_delete_whether_enabled_or_not.
- q017, disabled ignored: the disabled case, plus test_region_match_is_exact, whose wanderer is disabled.
- q018: test_campaign_delete_ignores_other_campaigns_rulings.
- q019, lore, encounters and wanderers, each alone: test_region_match_is_exact.

Adoption mutation (check coupling --full, 2,164 tests): killed, only test_adoption_keeps_members_and_all_member_request_is_read_only. Control: the same command from a scratch copy without the identity call and its comment survived, which confirms the gap.

Baselines: referrers and coupling --full both survived. Full checks: uv run pytest -q passes (2,197); ruff check and ruff format --check are clean. No deviations from the plan.
