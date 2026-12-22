---
archived: false
campaign: c018-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-22T02:33:14Z'
depends_on: []
kind: scripted
name: e001-leftover-run-check
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T02:58:59Z'
---

# Requirements

A wanderer run must stop before starting a travel when its branch holds commits the merge target lacks, and the Wanderer Guide and both wanderer skill templates must state the same stop conditions, each recognizable by the run. Covers q003 and r024 findings 1 and 4 (b023 items 1, 2 and 4).

1. After fetching the merge target and before synchronizing, the run counts the commits its branch has and the merge target lacks. A count other than `0` stops the run before a travel starts. Recovery is developer-run.
2. The check covers a previous pull request that was closed unmerged, one that was never opened, a failed push, and one that was squashed or rebased. It needs only Git, not `gh`.
3. Synchronization is fast-forward only, so it never creates a merge commit.
4. The stop condition about being asked to merge does not cover the run's own synchronization.
5. The guide and both skills list the same stop conditions in the same order, and each says how the run recognizes it.
6. The Claude skill pre-approves the Git commands the new steps use, and no broader merge.

# Rationale

A run checks only for an open pull request from its branch. If the previous one was closed unmerged or never opened, its commits stay on the long-lived branch and enter the next pull request, breaking the rule that each pull request carries exactly one run. The skills also tell a run to stop after a squashed or rebased predecessor, but the guide lists no such condition and gives no way to detect it.

**Why a plain count is enough.** The campaign asked how the check treats a synchronization merge commit left by a run that stopped early. A count of 0 means HEAD is already contained in the merge target, so the synchronization that follows can always fast-forward. A merge commit could arise only where Git is configured with `merge.ff=false`. `--ff-only` overrides that setting, so the case disappears and no `--no-merges` exception is needed.

Throwaway repositories on 2026-12-21 gave these results for `git rev-list --count origin/main..HEAD`, then `git merge --ff-only origin/main`:

| History | Count | Fast-forward |
| --- | --- | --- |
| Up to date, or only behind | 0 | succeeds |
| Previous pull request merged with a merge commit | 0 | succeeds |
| Leftover commit, merge target unmoved | 1 | succeeds (already up to date) |
| Leftover commit, merge target moved | 1 | refused |
| Previous pull request squashed | 1 | refused |
| Previous pull request rebased | 1 | refused |
| Behind, with `merge.ff=false` | 0 | succeeds, count stays 0 |

The third row is why `--ff-only` cannot replace the count.

**Why a failed fetch stops the run.** The check compares against `origin/BRANCH`, which is current only if the fetch succeeded. Today a failed fetch has no defined outcome.

# Plan

1. **`packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md` (owner).**
   - Run step 2: read the merge target; `git fetch origin BRANCH`, stopping if it fails; `git rev-list --count origin/BRANCH..HEAD`, stopping unless it prints `0`; `git merge --ff-only origin/BRANCH`, stopping if Git refuses. Explain that a refusal changes nothing, so there is nothing to abort. Keep the index rebuild after a synchronization that changed anything.
   - Stop conditions: add the failed fetch and the leftover commits (naming closed, unopened, unpushed, squashed and rebased predecessors); replace the conflict condition with a refused fast-forward; reword the last condition to exempt the run's own fast-forward synchronization; add the recognizing command or signal to any condition that lacks one.
   - Authorization and pre-approved commands: name the fast-forward synchronization in place of merges of `origin/` branches, and drop the `git merge --abort` mention. Leave the rest of that paragraph for the next encounter.
   - "Merge commits only": say the check detects a squashed or rebased predecessor before anything is synchronized, and keep the explanation of why such history is harmful. Keep the developer-run recovery, and state recovery for other leftover work: integrate it through its own pull request with a merge commit, or discard it by the same reset, after saving anything wanted.
   - "One pull request per run": describe both checks, and that the leftover check still applies when the pull-request check cannot be made.
2. **Both `templates/skills/{claude,codex}/wanderer/SKILL.md`.** Mirror the run step, the stop list and the integration bullets. In the Claude template's `allowed-tools`, replace `Bash(git merge origin/*)` with `Bash(git merge --ff-only origin/*)`, add `Bash(git rev-list *)`, and update its pre-approval paragraph.
3. **`packages/crypts-and-commits/tests/core/test_skills.py`.** Update the pinned `allowed-tools` entry. Pin the check, the fast-forward command and the merge exemption in the guide and both skills. Add a test that the stop lists of the two skills are identical and match the guide's in number and order, using a key phrase per condition. Add a test that runs the documented check against temporary Git repositories for the clean, merged, leftover, squashed and rebased histories, isolated from the user's Git configuration.
4. **Other mirrors.** Update the unreleased wanderer entry in `docs/CHANGELOG.md` and the wanderer line in the root `CLAUDE.md`. The phase guides, Branching Guide and tool reference do not describe the synchronization step, so they need no change here; confirm by search. No MCP or CLI contract changes.
5. **Deployment.** Do not edit `.claude/skills/` or `.agents/skills/`. Ask the developer to run `cac bootstrap init` to deploy the templates.

Out of scope, for the next encounter: `cac docs get`, narrowing `cac quest *`, the `gh pr create` wording, the test comparing the guide with `allowed-tools`, and the phase-guide wording.

# Verification

- The new and updated tests pass, including the check against real Git histories.
- The guide and both skills are read side by side: same stop conditions, order and recognizing signals, and no remaining instruction to run `git merge origin/BRANCH` or `git merge --abort` during a run.
- A search of the packaged docs, README and `docs/` finds no other statement of the old synchronization step.
- `uv run pytest -q` passes with nothing skipped or deleted to avoid a failure; the two known phase-guide length warnings may remain. `uv run ruff check .` and `uv run ruff format --check .` are clean.
- The developer has been asked to redeploy the skill copies.

Limit: this verifies the guidance and the Git behavior it relies on, not a live wanderer run.

## Log

### Review - 2026-12-22T02:36:50Z - John Hoff

PASS-WITH-NOTES. Independent review against clean-tests-and-lint, cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth found no lore conflict: the owning Wanderer Guide and both skill templates change together, deployed skill copies are untouched, redeployment is left to the developer, no CLI/MCP contract changes, and the full test and ruff gate is in Verification. The reviewer reproduced the key Git claims (leftover commit with an unmoved target, squashed predecessor, and `merge.ff=false`), confirming that the count is needed and that `--ff-only` cannot replace it. Notes for implementation: (1) reconcile step 1's "no remote ... continue" wording, and its test pin, with the new stop on a failed fetch; (2) describe a refused fast-forward as a rare backstop recognized by a nonzero exit, and confirm the tree with `git status`; (3) word the leftover stop as any commits the merge target lacks, with the listed predecessors as examples; (4) drive the Git-history test from the documented command text and include the `merge.ff=false` and unmoved-target cases; (5) update affected recovery-text pins deliberately. Coverage of q003, r024 and b023 and the deferral to the next encounter were not verified. Recommendation: proceed, because the design is sound and every note can be resolved within the files and scope already planned.

### Message - 2026-12-22T02:36:56Z - John Hoff

Main-thread responses to the review, all to be handled during execution; none changes the Plan. (1) Remove "no remote" from the step 1 reasons to continue in the guide and both skills, update its test pin, and make "One pull request per run" agree: with no remote, the fetch in step 2 stops the run. (2) Describe a refused fast-forward as a rare backstop recognized by a nonzero exit from `git merge --ff-only`, and have the run report `git status` instead of promising that a failure never changes anything. (3) Word the leftover stop as any commits the merge target lacks, with the listed predecessors as examples, since a branch cut from an unpushed local merge target also triggers it. (4) Drive the Git-history test from the same command constants pinned in the guide and skills, and include the `merge.ff=false` and unmoved-target cases. (5) Update recovery-text pins deliberately without weakening them. Flagged item, narrow fetch refspec: treat an error from the count like a nonzero count and stop. A stale `origin/BRANCH` can only cause an unnecessary stop, never hide leftover commits. Flagged items on coverage: the main thread read b023, q002, q003 and r024 when drafting; the remaining b023 items go to the next encounter, so b023 is not complete with this one.

### Message - 2026-12-22T02:56:08Z - John Hoff

Plan executed; all five review responses applied. One deviation from the Plan wording: the guide does not say a refused fast-forward changes nothing; it tells the run to stop and report `git status` (review note 2). The Git-history test runs the same command constants that are pinned in the guide and both skills and covers eight histories, including `merge.ff=false` and an unmoved merge target. Verification: the full suite was run as five parallel parts covering every collected test, 2,055 passed with only the two known phase-guide length warnings; ruff check and format are clean; a search of the packaged source, README and docs finds no remaining `git merge origin/` or `git merge --abort`. A whitespace-only rewrap of the guide and changelog followed, and the doc, skill and template tests were rerun after it. Deployed skill copies were not edited; the developer still needs to run `cac bootstrap init`.

### Completed - 2026-12-22T02:58:59Z - John Hoff

Developer confirmed completion. Verification passed: 2,055 tests, with only the two known phase-guide length warnings, and clean ruff checks. Skill redeployment is still to be run by the developer; a live wanderer run was not part of this verification.
