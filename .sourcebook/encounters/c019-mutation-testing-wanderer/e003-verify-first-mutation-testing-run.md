---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T15:02:29Z'
depends_on:
- e002-define-mutation-testing-wanderer
kind: scripted
name: e003-verify-first-mutation-testing-run
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T15:34:47Z'
---

## Requirements

Verify the first live run of the `mutation-testing` wanderer: travel `mutation-testing-20261222T064617Z`, on module `rumor`, started from commit `948538078531e5495992c64e30c0474b4a47dc14` and published as PR #49 (branch `wanderer-mutation-testing`, commit `bcbc7eb`).

- Check the run against its definition and the seven c019 rulings, recording every exception, and confirm that PR #49 carries only its travel and quests `q004` to `q012`.
- Reproduce a sample of the reported survivors against the full `crypts-and-commits` suite, with one mutant the run reported as killed as a control.
- Record the run's evidence, its limits and any workflow gaps.

Out of scope: adding the missing tests, changing `rumor`, the script, the settings or the wanderer definition, triaging the quests, and merging PR #49, which is the developer's action.

## Rationale

c019 succeeds when the process works end to end, and its success conditions ask for a sample of any reported survivors to be reproduced independently of the run. The quests lead to later test work, so a false survivor would waste that effort.

A reading of PR #49 against `rumor.py` and `test_rumor.py` before this draft found no test that contradicts a quest, but no mutant was re-run. The sample takes one mutant from each of the four quests whose gaps could most affect stored records. The control matters because a check that never applied its mutation would report every mutant as survived.

The first review of this draft and a follow-up look at the wanderer session's local Claude Code transcript (session `6b893921-df0b-40e6-8e4a-2a8a2580dd3f`) found three things this encounter must record accurately:

- **The travel's timing looks impossible but is explained.** The travel says 14 full-suite repeats ran one at a time at 54 to 62 seconds each, which needs at least 756 seconds, yet the entry listing them as still to do (06:56:03Z) and the entry reporting them done (07:03:53Z) are 470 seconds apart. The transcript shows two consecutive batches of seven, 06:49:14Z to 06:56:03Z and 06:56:16Z to 07:03:17Z. The first entry was requested at 06:49:18Z, while the first batch was running, and saved only when that batch ended. All 14 results in the transcript are `survived`. Because this explains the discrepancy, the sample stays at four.
- **The batches weakened the time limits.** The run put 20 module checks in one command and seven full checks in each of two others, each command with a 600000 ms limit. The definition wants the script's own limits to apply first. A hanging mutant could have cut off a whole batch before the script reported `timeout`. No check hung in this run.
- **The run does not prove the permission entries are enough.** The developer reported on 2026-12-22 that the run needed no permission prompts. The session ran in auto mode, where an automated check can approve commands, and the batches were shell scripts that probably do not match the shared `mutant_check.py` entry. PR #48 and c019/e002 left prompt-free operation for the live run to show; it is shown for auto mode only.

## Plan

1. **Check the run against the definition.** Read the travel and quests from PR #49's diff on GitHub, because they are not on this branch, and do not edit them. Read the definition with `wanderer_get("mutation-testing")`. Use the session transcript, read-only, for what the travel does not state. Check:
   - one eligible module, named by the developer, with the choice logged;
   - both baselines reported `survived` before any mutant;
   - at most 20 mutants, each logged with its function, change and result. Entries may group several mutants, as the definition allows;
   - every finding was confirmed with `--full`, and full checks never overlapped;
   - each survivor that was not a finding has a stated reason;
   - the script's default time limits were used (no `--timeout`), and no check reported a `cleanup_error`;
   - no tool outside Tools and Techniques Allowed was used, and no mutation adds a forbidden operation;
   - duplicates were checked, and each distinct gap has one quest with the evidence the Outcome section requires.

   Record the batching described in the Rationale as an exception.
2. **Check the run against the c019 rulings.** Read each with `ruling_get` and record whether the run followed it:
   - `c019-e000-meaningful-test-gap`
   - `c019-e000-mutant-cap-twenty`
   - `c019-e000-mutate-a-disposable-copy`
   - `c019-e000-mutation-helper-script`
   - `c019-e000-mutation-module-choice`
   - `c019-e001-mutation-checks-core-package-only`
   - `c019-e002-mutation-script-permission-shared`: confirm that the shared entry is present; whether it is enough by itself stays untested.
3. **Check the pull request.** Confirm that PR #49 is the only PR from this run, targets `main`, asks for a merge commit, and changes only the travel and nine quest records. Confirm that the wanderer's worktree is clean and its branch matches the pushed commit.
4. **Reproduce the sample.** From this checkout's root, confirm that `packages/crypts-and-commits/src` and `packages/crypts-and-commits/tests` match the run's starting commit. Then run `uv run python packages/crypts-and-commits/tools/mutant_check.py` with one check per command, in the foreground, with a 600000 ms command limit and the script's default time limits. First run `baseline rumor --full`, which must report `survived`. Then run `check rumor --old=TEXT --new=TEXT --full` for each of these:

   | Mutant | Original | Replacement | Expected |
   | --- | --- | --- | --- |
   | `q004`, first mutant | `if live.exists() and archived.exists():` | `if False:` | `survived` |
   | `q005`, first mutant | `post.get("archived", False) != archived:` | `(post.get("archived", False) and not archived):` | `survived` |
   | `q007` | `("open",), "dismissed"` | `("open", "promoted"), "dismissed"` | `survived` |
   | `q009` | `Recovery(root, [path, destination])` | `Recovery(root, [path])` | `survived` |
   | Control: the travel's mutant #9, in `promote` | `metadata.get("campaign") is not None` | `False` | `killed` |

   If the baseline does not report `survived`, stop and report. If any other result differs from the expected one, record it, do not try substitute mutants, and take it to the developer before recommending that PR #49 be merged.
5. **Record the evidence** as encounter messages: the results above, every exception, the timing explanation, the no-prompts observation with its auto-mode limit, and the limits listed in Verification.
6. **Capture the workflow gaps as one rumor** on this branch, not a quest: the definition should say clearly that each check runs as its own command, and the shared permission entries have not been tested outside auto mode. Any unrelated gap found during these checks gets its own rumor.
7. **Report to the developer** whether PR #49 is ready to merge. If they merge it, it must be with a merge commit. This encounter does not wait for that merge.

No source, test, skill template, packaged guide, settings or wanderer definition changes, and no `cac` or MCP command changes.

## Verification

- Every point in Plan steps 1 and 2 has a recorded result, and every exception is recorded with its effect on the findings.
- PR #49 meets every point in Plan step 3.
- The full baseline survives, the four sampled mutants survive the full suite, and the control is killed by at least one named failing test. No check reports a `cleanup_error`.
- The workflow-gap rumor exists and covers both the batching and the untested permission entries.
- `git status` shows no change outside `.sourcebook/` after the checks.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean.
- The search index reports fresh.

Limits to record:

- Four of the 14 reported survivors are re-run. The other ten rest on the run's own log, the script results in its transcript and a reading of the code.
- The sample uses the same script as the run. It shows that the results repeat, and the control shows that a mutation reaches the tests, but it is not a second method.
- The transcript is a local file outside the repository, so later readers may not have it. The encounter log must state what it showed.
- This was the wanderer's first run. It does not show the leftover-run check stopping a run, a duplicate match against an existing quest, or a later run choosing its own module.
- The no-prompts result is the developer's observation of one Claude Code run in auto mode. It does not show that the shared permission entries are enough in other modes, and it does not cover Codex.

## Log

### Review - 2026-12-22T15:18:46Z - John Hoff

PASS-WITH-NOTES. Independent review against clean-tests-and-lint, cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth found no conflict: the encounter only verifies and records, changes no code, commands, skills, guides, settings or definitions, captures workflow gaps as a rumor and not a quest, and includes the test and lint gate. The reviewer confirmed that PR #49 is one commit into main carrying only the travel and q004 to q012, that packages/ is unchanged since the run's starting commit, that all five sampled original texts occur once in rumor.py, and that the seven c019 rulings and the shared permission entry exist as described. The session transcript was not opened, so claims drawn from it rest on the encounter's account. Notes for execution: (1) assess the batching against "wait for each check to report" and "no other script" as well as the time limits; (2) record the travel entry requested during a running batch as part of that exception; (3) extend the starting-commit comparison to the whole package, the root pyproject.toml and uv.lock; (4) take any mismatch in Plan step 3 to the developer before recommending a merge, and confirm the control mutant's exact text against the transcript. Recommendation: PROCEED, because the sample, the control and the stated limits support the claims the encounter intends to make, and every note can be met while executing the plan as written.

### Message - 2026-12-22T15:18:51Z - John Hoff

Planned responses to the second review's notes, all handled during execution: (1) and (2) Plan step 1 records a separate result for the script's time limits, "wait for each check to report before continuing" and "no other test runner, script or mutation tool", covering both the shell batches and the travel entry requested while the first full batch was running. (3) Plan step 4's comparison with the starting commit covers all of `packages/crypts-and-commits`, the root `pyproject.toml` and `uv.lock`. (4) Any mismatch in Plan step 3 is recorded and taken to the developer before PR #49 is recommended for merging, and the control mutant's exact text is confirmed against the transcript before it is run. Also, if the test or lint gate fails, stop and take it to the developer, because this encounter allows no source changes. The first review of the earlier draft was PASS-WITH-NOTES with REVISE; the developer approved the revision that this review covers.

### Opened - 2026-12-22T15:19:23Z - John Hoff

Developer approved opening and starting the verification.

### Message - 2026-12-22T15:32:40Z - John Hoff

Run checked against the definition and rulings (Plan steps 1 to 3).

Definition, followed: the developer named `rumor` in the run request, and the travel logged it. Both baselines reported `survived` before any mutant (47 and 2,076 tests). Exactly 20 mutants were tried, each logged by function, change and result, in grouped entries. All 14 findings survived `--full`, and the full checks never overlapped. The four other survivors (#8, #13, #17, #19) have stated reasons. `--timeout` was never used and the script reported no `cleanup_error`. No mutation added a forbidden operation. The run searched all quests, archives included, for duplicates and found none. The nine quests group the 14 findings by missing check and carry the evidence Outcome requires.

Exception, batched checks. The transcript shows 20 module checks in one shell command and seven full checks in each of two others, all with a 600000 ms limit. Against each clause:
- Script time limits apply first: not ensured. One or two hanging mutants could have pushed a batch past the command limit. Nothing hung.
- Wait for each check to report before continuing: checks ran one after another, but the agent saw no result until a batch ended, and it requested the first progress entry (06:49:18Z), duplicate searches and quests q004 to q007 while a batch was running. The progress entry was saved only when the first batch ended (06:56:03Z), and q004 to q007 only when the second did. Those four quests cover first-batch survivors, whose results were already known. This explains the travel's odd timing: the batches ran 06:49:14Z to 06:56:03Z and 06:56:16Z to 07:03:17Z.
- No other test runner, script or mutation tool: the only test runner used was `mutant_check.py`. It was wrapped in a small shell function that stopped on script errors and cleanup errors. The definition does not say whether such a wrapper counts as another script.
Effect on the findings: none. All 14 results in the transcript are `survived` with 2,076 tests passed.

Rulings: the run followed c019-e000-meaningful-test-gap, c019-e000-mutant-cap-twenty, c019-e000-mutate-a-disposable-copy, c019-e000-mutation-helper-script, c019-e000-mutation-module-choice and c019-e001-mutation-checks-core-package-only. For c019-e002-mutation-script-permission-shared, the shared entry is present; whether it is enough by itself is untested.

PR #49: the only PR from its branch, open, targets `main`, asks for a merge commit, and has one commit (bcbc7eb) changing exactly the travel and q004 to q012. The wanderer's worktree is clean, and its local and remote branches are both at bcbc7eb.

Prompts: the developer reported on 2026-12-22 that the run needed none. The transcript shows the session was in auto mode, so this does not show that the permission entries are enough in other modes.

### Message - 2026-12-22T15:32:46Z - John Hoff

Sample reproduced (Plan step 4). `packages/crypts-and-commits`, the root `pyproject.toml` and `uv.lock` are identical to the run's starting commit 9485380. All checks used `--full` and the default time limits, and none reported a `cleanup_error`:
- Baseline: `survived`, 2,076 passed, 57.0 s.
- q004, first mutant: `survived`, 2,076 passed, 73.0 s.
- q005, first mutant: `survived`, 2,076 passed, 129.8 s.
- q007: `survived`, 2,076 passed, 89.7 s.
- q009: `survived`, 2,076 passed, 80.2 s.
- Control (campaign guard in `promote`): `killed`, 1 failed and 2,075 passed, 80.1 s, by `test_rumor.py::test_promote_refuses_bosses_that_are_not_unassigned_proposed_or_available[assigned]`. The transcript shows the run replaced `or metadata.get("campaign") is not None` with `or False`, which gives the same mutated code.

Deviation: q009 and the control ran at the same time from one command, not one check per command. Each had its own copy and time limits, and both finished far inside the command limit, so the results are unaffected.

Gates: all 2,109 collected tests pass, with the two known phase-guide length warnings. A mistake in splitting the suite made eight parallel processes each run all of it; every one passed. `uv run ruff check .` and `uv run ruff format --check .` are clean. The search index is fresh. `git status` shows only this encounter and the new rumor.

Workflow gaps: captured in r026-mutation-wanderer-batched-checks-and-permissions. No unrelated gap was found.

Limits: four of the 14 reported survivors were re-run; the other ten rest on the travel, the transcript's results and a reading of the code. The sample used the run's own script, so it shows repeatability and, through the control, that mutations reach the tests, but it is not a second method. The transcript is a local file that later readers may not have. This first run does not show the leftover-run check stopping a run, a duplicate match, or a run choosing its own module. Codex is not covered.

Conclusion: PR #49 is ready for the developer to merge, with a merge commit.

### Completed - 2026-12-22T15:34:47Z - John Hoff

Developer confirmed completion and merged PR #49 into `main` with a merge commit (96f33f3, second parent bcbc7eb), which added exactly the travel and nine quests.
