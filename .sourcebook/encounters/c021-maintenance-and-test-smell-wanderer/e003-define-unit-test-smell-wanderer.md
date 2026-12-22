---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:40:01Z'
depends_on: []
kind: scripted
name: e003-define-unit-test-smell-wanderer
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T19:52:12Z'
---

# e003 Define the unit test smell wanderer

## Requirements

- Create and enable a `unit-test-smells` wanderer, bounded to the `crypts-and-commits` region, that follows b026's decisions: a concrete consequence with evidence for each finding, one test module per run, and reading only.
- It looks for three kinds of smell: the two in b026 (mocking and integration drift), and overcoverage, which the developer added in the ruling `c021-e003-overcoverage-is-a-third-smell`.
- Each run focuses on one module, chosen the way the `mutation-testing` wanderer chooses: one `cac.core` module and its matching test file. This scope, what is logged rather than offered, and the shared pull request below are confirmed in the ruling `c021-e003-one-core-module-and-strict-findings`.
- Integrate the definition into `main` before the wanderer's worktree is set up, because the worktree is cut from there.
- Integrate the finished b027 fixes (c021/e001 and c021/e002) in the same pull request, so they do not wait for the wanderer's run.
- That pull request carries no campaign, encounter, boss, rumor or ruling records.

## Rationale

The definition is what bounds an unattended run. This wanderer's findings are judgments, unlike a surviving mutant, so the definition has to say what counts, what does not, and what evidence is needed.

**One module per run.** The developer doubts that one pass can find everything in a repository, and earlier wanderer runs support that: four trial runs of `documentation-consistency` from the same commit gave overlapping but different findings (r023). A narrow run can read every test closely, and later runs cover other modules or return to one. Using the same modules as `mutation-testing` also lets the two wanderers' results for a module be compared. The cost is that tests in `tests/cli/`, `tests/mcp/` and `tests/tools/`, and core tests with no matching module, are never the subject of a run. Most of those are integration tests by design, so little is lost, and the definition can be widened later.

**Guarding against weak findings.** An archived review of this repository's tests (`review-unit-test-smells` in `v0.1.8-release-readiness`) reported a fixture problem that did not hold up when someone tried to fix it. The wanderer cannot run tests, so it cannot prove a finding by experiment. It must instead trace the tests and the source, and try to disprove the finding before offering it.

**Patching is often correct here.** Many tests in this package use `monkeypatch` to force an error or to fix the clock or the Git user, and then check real results. Those are not smells. Without saying so, the wanderer would probably report many of them.

**Breaks another test catches.** If another test clearly catches the break, nothing would go unnoticed, so the mocking smell has no concrete consequence. It is logged, not offered. This is the one place where the wanderer looks at tests outside its module, and only to check a candidate it already has.

**Overcoverage needs a strict test.** Tests that overlap cost time to run and maintain, and one intended change breaks several of them. But acting on a wrong finding means deleting a test that protected something, which is worse than leaving a redundant one. So a test counts only when the remaining tests in the same file catch everything it catches, and a test that covers another is never itself named as redundant, since removing both would lose the coverage. Partial overlap is common and often useful, so it is only logged. Because the finding comes from reading, its quest asks for a mutation check before anything is removed.

**No new permission.** The run needs only file reading, CAC tools and the Git and pull request commands the wanderer skill already pre-approves. `uv run cac index` is already allowed in the shared settings.

**Why the b027 fixes go along.** They are finished and tested, and can then ship in 0.5.0 whenever the developer releases it. The cost is a pull request that covers two unrelated things.

## Plan

1. **Create the wanderer** through world-manager with `wanderer_create`, then enable it with `wanderer_enable`. Name: `unit-test-smells`. Region: `crypts-and-commits` only. Its text is as follows.

   **Summary:** "Read-only wanderer that finds bad smells in the unit tests of one cac.core module per run, in the crypts-and-commits region: mocking that replaces the behavior under test, unit tests that drift into integration tests, and overcoverage by redundant tests. Offers a quest only for a smell with a concrete, evidenced consequence; style complaints are only logged. It never runs or edits tests. Only the travel and any quests persist."

   **Purpose:** Find unit tests that prioritize coverage over test quality. Report each with evidence, so it can be improved later.

   **Process:**
   - Work on one module per run: the one the developer names in the run request. A module is eligible when it is in `packages/crypts-and-commits/src/cac/core/` and has a matching `tests/core/test_<module>.py`. The run examines the tests in that matching file only. It is not expected to find everything, and never moves on to a second module.
   - If no module is named, look at this wanderer's earlier travels. If there are none, stop before starting a travel and ask the developer to name one. Otherwise choose an eligible module that no earlier travel covered, preferring those whose tests use the most mocks or patches; once all are covered, choose the one covered longest ago. A travel covers a module only if it read every test in the matching file. Do not choose a module whose file an earlier travel could not read in full; only the developer can name it again.
   - Start the travel and log the module and why it was chosen.
   - Read the module, every test in the matching file, and the fixtures and helpers those tests use. If the file cannot be read in full, log which tests were not read.
   - Look for three kinds of smell:
     - **Mocking:** the test replaces the behavior it claims to check, or only checks calls to mocks. It is a finding only if you can name a specific source change that would break that behavior while this test still passes.
     - **Integration drift:** the test depends on modules unrelated to what it checks. It is a finding only if you can name a specific, otherwise harmless change in an unrelated module that would make this test fail.
     - **Overcoverage:** several tests in the file check the same behavior. It is a finding only if you can name at least one test that adds nothing: every break it would catch, the remaining tests in the file would also catch. A test named as covering another must never itself be named as redundant. Log partial overlap instead of offering it.
   - These are not findings by themselves: tests marked `integration`; ordinary use of temporary files; setup that creates the records the behavior needs; and patching that forces an error, fixes the time or the Git user, or replaces an outside program, when the test then checks a real result.
   - These are not overcoverage: tests or parameter cases that differ in a boundary, an error path or a starting state that the source handles differently; and tests of the same behavior in other files, such as the CLI and MCP tests or the parallel tests for `rumor`, `quest` and `ruling`.
   - Try to disprove each candidate before offering it.
     - For mocking and integration drift, trace the named change through the source and the test, line by line. For mocking, also search the package's other tests for one that would catch the change; if one clearly would, log the candidate instead of offering it. Do not look for new candidates there.
     - For overcoverage, go through each assertion and expected error of the test that seems redundant, and name the remaining test that covers it. Look for an input, a starting state or a source branch that only this test reaches.
     - If doubt remains, log the candidate instead of offering it.
   - Log every candidate on the travel, with the reason it was or was not a finding. Log style complaints, such as length, naming or repeated setup code, only briefly.

   **Changes Allowed:** Only the run's travel and any quests persist, managed through CAC tools. Never edit source, tests, documentation, settings or wanderer definitions, not even temporarily.

   **Tools and Techniques Allowed:** Read-only file inspection and search, and CAC read and search tools. Never run tests, the mutation script or any other code to check a finding. In Claude Code, run `uv run cac index` commands through the Bash tool, because the project's permission covers only that tool. Follow the Wanderer Guide for travel logging, archive-inclusive duplicate checks, quest capture, cleanup and publication.

   **Outcome:** Offer one quest per distinct smell, grouping tests that share the same cause. Each quest gives the module, the test names, the kind of smell, and the relevant lines of the tests and the source. Say that the finding comes from reading and was not run.
   - For mocking and integration drift, give the specific change, why the test would miss it or fail because of it, and what a better test would check. For mocking, also give the result of the search for other tests that catch it.
   - For overcoverage, name the test that adds nothing and, for each thing it checks, the remaining test that covers it. Give the concrete cost of keeping it, such as an intended change that would break both tests. Say that the finding must be confirmed with a mutation check before the test is removed or merged.

   Finding nothing is a valid outcome: the final travel entry records the module covered, the number of tests read, and the candidates and why each was rejected.

2. **Commit the wanderer record by itself** on the execution branch.
3. **Integrate it with the b027 fixes.** After separate developer authorization to publish, cut `c021-unit-test-smell-definition` from a freshly fetched `main` and bring over exactly these ten paths:
   - the new wanderer record, by cherry-picking its commit;
   - `CLAUDE.md` and `docs/CHANGELOG.md`;
   - `cli/app.py`, `cli/common.py` and `core/templates/docs/tool-reference.md` under `packages/crypts-and-commits/src/cac/`;
   - `cli/test_closed_pipe.py`, `core/test_quest.py`, `core/test_ruling.py` and `core/test_rumor.py` under `packages/crypts-and-commits/tests/`.

   Push it and open a pull request into `main` for the developer to merge. Afterwards, merge `main` into the execution branch and repeat the collision check. The branch shares c021's reserved number, as the definition branches of c017 and c019 shared theirs, so it does not reserve a second one.

   Run `uv run cac index rebuild` after every branch switch and after merging `main`. The definition branch does not contain c021's open campaign state or encounters, so record encounter messages only from the execution branch.
4. **No other document or setting changes.** The Wanderer Guide already says that definitions change in a campaign encounter and must be integrated before setup. No skill template, packaged guide, `cac` command or MCP tool changes for the wanderer; the tool reference change in the pull request is c021/e001's.

## Verification

- `wanderer_get("unit-test-smells")` shows it enabled, bounded to `crypts-and-commits` only, with the summary and all five sections as written above.
- Before the pull request, its full content diff against `origin/main` contains exactly the ten paths in step 3 and only this campaign's changes.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean, on the definition branch before the pull request.
- After the merge, `origin/main` contains the enabled definition and the b027 fixes. After merging `main` into the execution branch, no duplicate numbers are found, b026 and b027 still link to c021, and the search index is fresh.

**Limits.** Whether the criteria give useful findings, and whether a run finishes without prompts, can only be shown by the live run. Setting up the worktree and running the wanderer are separate developer requests after this encounter, and the run is checked in the next one.

## Log

### Review - 2026-12-22T19:47:16Z - John Hoff

Independent review: PASS-WITH-NOTES, recommend PROCEED. The plan is consistent with all five applicable lore items: tests and lint are gated before the pull request; no CLI/MCP surface or skill is changed by the wanderer; the b027 CLI change ships with its tool-reference update; and the absence of guide changes is justified and matches the Wanderer Guide. The definition follows b026 and both c021-e003 rulings, and the ten-path list matches the actual diff against origin/main plus the new wanderer record. Notes for execution: (1) commit the e003 encounter and its two rulings on the execution branch, separately from the wanderer record, before switching branches, and stage explicit paths only; (2) bring the nine b027 files over by path, not by cherry-picking the e001/e002 commits, which also carry campaign records; (3) re-run pytest and ruff on the execution branch after merging main back, before asking for completion. Rationale: these are ordering and handling details that fit within the plan as written, and its diff check would expose a mistake in the first two before publication. Usefulness of the criteria and prompt-free running remain unproven until the live run, as the encounter states.

### Message - 2026-12-22T19:47:19Z - John Hoff

Responses to the review notes, all to be handled during execution. (1) Commit the e003 encounter and its two rulings on the execution branch, separately from the wanderer record, before switching branches, and stage explicit paths only. (2) Bring the nine b027 files to the definition branch by path from the execution branch, not by cherry-picking the e001 and e002 commits. (3) After merging `main` back, run pytest and ruff again on the execution branch before asking for completion.

### Opened - 2026-12-22T19:47:35Z - John Hoff

Developer approved opening after the passing re-review, 2026-12-22.

### Message - 2026-12-22T19:48:03Z - John Hoff

The `unit-test-smells` wanderer is created and enabled, bounded to `crypts-and-commits`. A text comparison, ignoring line breaks and indentation, confirms that its summary and all five sections equal the reviewed text. The definition branch is being built and tested locally before asking for authorization to publish; the plan had authorization first. Nothing is pushed until the developer agrees.

### Completed - 2026-12-22T19:52:12Z - John Hoff

Developer confirmed completion, 2026-12-22. The `unit-test-smells` wanderer and the b027 fixes are in `main` through PR #56 (merge commit f277ae7), which changed exactly the ten planned paths. The definition on `main` is enabled and identical to the reviewed version.

After merging `main` back, which changed no files, the execution branch differs from `main` only in c021's own records. No duplicate boss, campaign, rumor, quest or c021 encounter numbers were found, and b026 and b027 still link to c021. All 2,181 tests pass, run in nine parallel parts, ruff is clean and the search index is fresh.

Still to be shown by the live run: whether the criteria give useful findings, and whether a run finishes without prompts.
