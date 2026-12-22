---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T20:01:14Z'
depends_on:
- e003-define-unit-test-smell-wanderer
kind: scripted
name: e004-verify-first-smell-run
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T20:30:51Z'
---

# e004 Verify the first unit test smell run

## Requirements

- Confirm that the first `unit-test-smells` run followed its definition and the Wanderer Guide, and that its pull request carried only its travel and quests.
- Check independently whether q013, the one quest it offered, is true. The wanderer may not run code, so its finding comes from reading alone.
- Check a sample of the candidates it rejected.
- Record gaps in the wandering itself as rumors. Do not triage or fix q013: that belongs to planning.

## Rationale

b026 is met only by a real run, and this is the last step before c021 can be completed.

**The run.** Travel `unit-test-smells-20261222T195340Z`, on `coupling`, from f277ae7. PR #57 was merged with a merge commit (b755069). The developer reported that it finished without interruption.

**The finding.** q013 says four tests claim that repeating a boss assignment writes nothing, but would miss a retry that restamps the boss, because a shared fixture freezes the clock and the Git user. It names an exact source change, so it can be tested with the mutation script. A survivor on the full suite would confirm both parts: that the four tests miss the change, and that no other test catches it.

**Survival alone is not enough.** The change could survive because the mutated lines never run. A control mutant at the same place, which changes something the tests can see, must be killed. The quest also proposes a better test, and that advice is only useful if such a test passes on today's code and fails on the change.

**A one-time exception to a region rule.** The region allows `mutant_check.py` only for small logic changes that add no file operations, because the script is pre-approved and its copy is not a sandbox. q013 is about a file being rewritten, so its change must write one. The developer approved an exception for the two mutations below in the ruling `c021-e004-mutation-file-write-exception`. The write goes through existing `cac` functions to the folder the test passes in, so it is safe as long as that folder is temporary. That is checked before anything runs.

**The trial must use the changed code.** `cac` is an editable install, so tests in a hand-made copy could load this checkout's source and give a false result. The script already guards against that: it sets the import path and refuses to continue if the tests would not use its copy. The trial therefore runs through the script too.

**Rejected candidates.** A wanderer that rejects real problems is as unhelpful as one that reports false ones, and the log is the only evidence of its judgment. A sample is enough here; b025 will observe more runs.

## Plan

1. **Check the run against its definition and the guide,** from the travel, q013, PR #57 and Git history. Record each item as met, not met, or reported but not verifiable.
   - The pull request has one travel, one quest and no other path. Its commit message names the wanderer and travel, its text says it must be merged with a merge commit, and it was.
   - `run_commit` equals `main` at the start of the run, and q013 names the wanderer, commit and travel.
   - The module was eligible and named by the developer, and the logged count of 23 test functions matches the file.
   - Every candidate has a reason, the final travel entry summarizes the run, and q013 has each item its Outcome section asks for.
   - No existing quest, live or archived, covers the finding, and q013's number is unique.
   - Steps that leave no evidence, such as the index rebuild, the open pull request check and running no code, are reported but not verifiable.
2. **Confirm that the write is safe.** Find every test in the package that reaches `assign_campaign`, directly or through the CLI or MCP, and confirm that each uses a temporary folder. If one does not, stop and bring it to the developer.
3. **Test q013's change** with `mutant_check.py`, each check as its own command, on the execution branch. First confirm that `coupling.py` and its tests are unchanged since f277ae7.
   - Run `baseline coupling --full`. It must report `survived`.
   - **The quest's change.** The text to replace is the start of the retry branch's `return _pair_result(` statement, with enough of the following line to be unique. These lines go immediately before it, at the same indentation. They are q013's snippet, with one line first to get the path that `assign_campaign` discards:

     ```python
     path = boss._load(root, name)[0]
     original = path.read_bytes()
     frontmatter_utils.stamp_updated(goal, root)
     _write_boss(root, path, goal, original)
     ```

     Run it with `--full`. `survived` confirms the finding; `killed` disproves it, and the failing tests are recorded.
   - **Control.** The same text with one more line, `goal["summary"] = "Changed"`, before the `stamp_updated` line. Run it with `--full`. It must be `killed`, with all four tests q013 names among the failures. If one of them passes, explain why before drawing a conclusion.
4. **Try the suggested test.** In the session's scratch folder, copy the parts of the repository the script needs, keeping the layout: the root `pyproject.toml`, and the package's `pyproject.toml`, `README.md`, `src`, `tests` and `tools`. In the copied `test_coupling.py`, set a different user and a later time through the `identity` fixture before each retry in the first two tests q013 names. Then run the copied script, which works on the copied repository:
   - `baseline coupling` must report `survived`;
   - `check coupling` with the quest's change must report `killed`, with both edited tests among the failures.

   Nothing from the copy is kept in the repository.
5. **Sample three rejected candidates** by reading: one of each kind of smell, including the overcoverage pair of `test_second_record_failure_...` and `test_archive_failure_...`, which the wanderer called close. Say whether each reason holds.
6. **Record workflow gaps as rumors,** numbered from the complete rumor list. One is already visible: the wanderer noticed a possible weakness outside its three smells and could only leave it in the travel, which nobody triages. The rumor describes that gap and carries the observation itself, marked as unverified: in `test_archive_collision_preserves_every_record`, the campaign and boss cases may be rejected by earlier checks and never reach the collision check in `_archive_paths`. Bring any other gap to the developer before recording it.
7. **Change nothing else.** No source, test, wanderer definition, region or guide changes, and q013 stays `open`.

## Verification

- Each item in step 1 has one of the three results.
- The tests found in step 2 are listed by file, with the conclusion that all use temporary folders.
- The baseline, quest and control results are recorded, with a clear conclusion on whether q013 is confirmed.
- The suggested test's two results are recorded, with the failing tests named.
- The three sampled rejections each have a conclusion.
- `git status` shows only sourcebook changes from this encounter, and each rumor's number is unique.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean.

**Limits.** This is one run on one module, so it shows that the wanderer works, not how reliable its judgment is. Completing c021 and publishing its branch need separate approval after this encounter.

## Log

### Review - 2026-12-22T20:19:05Z - John Hoff

Independent review: PASS-WITH-NOTES; recommended action PROCEED. The plan is consistent with all five applicable lore items: clean-tests-and-lint is in Verification, and the parity, console, skill-template and workflow-doc rules are not engaged because no source, skill or guide changes. The two file-writing mutations depart from the region's mutant_check.py rule, but the ruling c021-e004-mutation-file-write-exception covers exactly these two, and the plan confirms temporary folders before running them. By reading, the reviewer confirmed that the mutation point is unique, that the control should fail all four named tests, that the script's import guard and copied layout work as described, and that PR #57's contents, run commit and merge commit match step 1. Notes for execution: (1) in the lifecycle test, pytest stops at the completed retry, so neither the control nor the suggested-test trial shows anything about the archived retry; record that limit or add a variant that changes the identity only before the archived retry, and use a distinct later time for each retry; (2) run the copied script from this checkout's root and environment, not with uv inside the copy; (3) consider separate rumors for the workflow gap and the unverified archive-collision observation; (4) number rumors from the archive-inclusive list. Recommendation: proceed, because the plan is bounded, authorized and able to disprove the finding, and the notes affect how results are carried out and reported rather than whether the work is sound.

### Message - 2026-12-22T20:19:07Z - John Hoff

Responses to the review notes, all to be handled during execution. (1) The suggested-test trial gets a second variant that changes the identity only before the archived retry, so that retry is tested too, and each retry gets its own later time. The control's result is reported as covering the completed retry only. (2) The copied script runs from this checkout's root and environment, by its scratch path. (3) Two rumors are recorded instead of one: the workflow gap, and the unverified archive-collision observation. (4) Rumors are numbered from the archive-inclusive list.

### Opened - 2026-12-22T20:19:55Z - John Hoff

Developer approved opening after the passing re-review, 2026-12-22.

### Completed - 2026-12-22T20:30:51Z - John Hoff

Developer confirmed completion, 2026-12-22. The first `unit-test-smells` run followed its definition and the Wanderer Guide, and its one finding, q013, is confirmed.

Run checks. Met: PR #57 has one travel and one quest and no other path; its commit names the wanderer and travel; its text asks for a merge commit and it got one (b755069); `run_commit` f277ae7 was `main` at the start; q013 names the wanderer, commit and travel; `coupling` was eligible and named by the developer; the count of 23 test functions matches; every candidate has a reason; the final entry summarizes the run; q013 has every item Outcome asks for; its number is unique and no earlier quest was found that covers it. Reported but not verifiable: the index rebuild, the open pull request check, reading every test, and running no code. Not met: none.

Safe writes. Tests that call `assign_campaign` are in core (test_boss_record, test_campaign_bosses, test_coupling, test_index_snapshot, test_prime, test_quest, test_rumor), CLI (test_coupling, test_prime) and MCP (test_coupling, test_prime). All use `tmp_path`, directly or through the autouse fixture that changes into it. test_boss_docs and test_server only mention the tool's name.

q013. The full baseline passed (2,148 tests). The quest's change survived the full suite. The control was killed with 5 failures: the four tests q013 names and test_campaign_bosses.py::test_group_creation_aliases_ownership_and_frozen_design, which q013 lists as comparing bytes under the same frozen values. In the lifecycle test the control covers the completed retry only. The current code is correct, so this is a test gap and not a bug.

Suggested test, in two scratch copies. Changing the identity before every retry in the first two tests: 56 pass on the current code, and both edited tests fail on the change. Changing it only before the archived retry: 56 pass on the current code, and the lifecycle test fails on the change.

Rejected candidates, by reading; all three reasons hold. Mocking: the `_write_boss` patch in test_second_record_failure_... performs the real write, raises, and then checks real files and index rows. Integration drift: test_unrelated_defect_does_not_block_assignment_or_prime names prime as part of what it checks. Overcoverage: test_second_record_failure_...[archive] and test_archive_failure_...[boss] fail at nearly the same point, but only the first archives a campaign with no encounters.

Rumors r030 (side observations are not triaged) and r031 (the unverified archive-collision observation) were recorded. No source, test, definition or guide changed, and q013 stays open. All 2,181 workspace tests pass, run in nine parallel parts, and ruff is clean.
