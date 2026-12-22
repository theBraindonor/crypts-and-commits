---
archived: false
bosses:
- b026-unit-test-smell-wanderer
- b027-small-maintenance-fixes
created_by: John Hoff
created_on: '2026-12-22T19:16:41Z'
name: c021-maintenance-and-test-smell-wanderer
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T20:31:05Z'
---

# c021 Maintenance fixes and unit test smell wanderer

## Objective

Complete b027 and b026: clear three small maintenance issues, then define a wanderer that finds unit tests with bad smells and prove it with a real run from its own worktree. The two goals are independent. They share a campaign because the developer chose to do them together.

## Tactics

1. **Exit quietly when the output pipe closes (b027, r029).** Draft an encounter that makes `cac` exit 1 with no output when its output pipe closes early on Windows, for every command, without hiding genuine errors. Cover it with an automated test, and check it by hand in Git Bash and PowerShell.
2. **Check repeated resolutions and correct `CLAUDE.md` (b027, r028, r027).** Draft an encounter that runs a full mutant check for each repeated-resolution case, one check per command, and adds a test for each confirmed gap. It also corrects the `demo-ui` entry in `CLAUDE.md`.
3. **Define the wanderer (b026).** Draft an encounter to create and enable the wanderer through world-manager, following b026's decisions on findings, evidence, intentional integration tests and scope. It only reads tests, and only its travel and quests persist.
4. **Integrate before setup.** As in c017 and c019, integrate the definition into `main` separately, with its own publication and merge authorization, because the worktree is cut from `main`. The finished b027 fixes can go in the same pull request, so they do not wait for the wanderer's run. Keep the open campaign and encounter records on the execution branch.
5. **Set up and run.** At the developer's request, set up the long-lived worktree. The developer picks the test module for the first run, which starts from a session rooted in the worktree and follows the Wanderer Guide.
6. **Verify and close out (b026).** Draft an encounter to check that the run's pull request carries only its travel and any quests, check the evidence behind the reported quests independently, and record workflow gaps as rumors.

The first three encounters do not depend on each other. The last depends on the third and on the run's pull request being merged.

## Settled in encounter design

- Where the closed-pipe handling lives, how it tells a closed pipe from another `OSError`, and how the test reproduces it on each platform.
- Which repeated-resolution cases are real gaps.
- The wanderer's name, the exact wording of its criteria, and whether it needs any permission entry.
- Whether the b027 fixes are integrated with the definition or at campaign completion.

## Out of scope

- Fixing the smells the run reports; its quests are triaged in planning.
- The six observed wanderer runs (b025), changing the two existing wanderers, and the end-to-end test wanderer (r016).
- Manual checks of the pipe fix on macOS and Linux.
- The 0.5.0 version bump, changelog release entry, tag and publication. Unreleased changelog notes are in scope.

## Success conditions

- On Windows, in Git Bash and PowerShell, `cac` output piped to a command that stops reading early exits 1 with no traceback, covered by an automated test. Genuine errors still show and exit non-zero.
- Each repeated-resolution case in r028 is checked with `mutant_check.py --full`, and any confirmed gap gets a test that catches it.
- `CLAUDE.md` describes `demo-ui` as an existing npm package outside the uv workspace.
- The enabled wanderer definition is integrated into `main` before its worktree is set up.
- A real run publishes one pull request containing only its travel and any quests. Each quest names the test, the smell, its evidence and its consequence; finding nothing is a valid outcome.
- `uv run pytest -q` passes and ruff is clean.

## Log

### Completed - 2026-12-22T20:31:05Z - John Hoff

Postmortem. Both goals are met: the three maintenance fixes are done (b027), and the unit test smell wanderer is defined and proven by a real run (b026). The code and the definition reached `main` in PR #56, before the wanderer's worktree was set up.

**Maintenance fixes (e001, e002).** `cac` exits 1 quietly when its output pipe closes early, instead of printing tracebacks and exiting 120 on Windows. All five suspected gaps in the repeated-resolution tests were real, and each now has a test. `CLAUDE.md` describes `demo-ui` correctly.

**Wanderer (e003, e004).** `unit-test-smells` reads the tests of one `cac.core` module per run and looks for three smells: mocking, integration drift, and overcoverage, which the developer added during design. Its first run, on `coupling`, finished without prompting the developer and offered one quest, q013, in PR #57. The finding was confirmed: q013's change passes all 2,148 package tests, and its suggested test catches it. Three sampled rejections held up.

**What worked.** Independent reviews found real problems in three of the four first drafts: usage errors that would still have exited 120, a rule that could have led to removing two tests that cover each other, and a verification step that broke a region rule without saying so.

**Final state.** All 2,181 tests pass, ruff is clean, and there are no number collisions with `main`.

**What remains.** One run on one module shows that the wanderer works, not how reliable its judgment is; b025 is now unblocked and covers that. The pipe fix is untested on macOS and Linux. For planning: q013, rumors r030 and r031, open rumor r016, and four recorded rulings await triage, and promoted r025, r027, r028 and r029 can be archived.
