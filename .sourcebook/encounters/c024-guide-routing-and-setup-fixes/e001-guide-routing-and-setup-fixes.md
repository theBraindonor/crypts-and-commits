---
archived: false
campaign: c024-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-23T02:25:01Z'
depends_on: []
kind: scripted
name: e001-guide-routing-and-setup-fixes
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T02:39:09Z'
---

# e001 Guide routing and setup fixes

## Requirements

Fix the five gaps in b029 (`boss_get("b029")`) in every packaged text that carries them:

1. **Setup check (q021).** Wanderer setup confirms, from the new worktree's root, that the worktree has the wanderer's definition, before it runs `cac bootstrap init`. If not, it stops and explains what to do. Setup also says when enabling a wanderer reaches its worktree.
2. **Side observations (r034).** A run lists useful observations that fall outside its definition in its pull request and its final report. What it may offer as a quest does not change.
3. **Collision rule (q028).** The texts say that a wanderer's quest numbers can collide with another wanderer branch's quests or with numbers planning assigned while renumbering.
4. **Routing (q020).** The "Go deeper" step of the disclosure ladder names the Wanderer Guide.
5. **Pointers (q022).** "locks above" and "gates above" name what they mean.

Text shared by several files stays consistent, and the Claude and Codex templates stay equivalent. No `cac` command, MCP tool or wanderer definition changes.

## Rationale

Definitions are created on a planning or campaign branch, but a wanderer's worktree is cut from the merge target. Setup reads the definition only in the main checkout, so it can finish without noticing that the new worktree lacks it. The first run then stops because the wanderer is missing. A project new to wanderers is likely to hit this, and r033 plans to try wanderers in other projects after the next release.

A run's side observations reach only its travel, which planning does not triage. r032 was a real test gap found only because someone read the travel.

The collision rule gives another wanderer's branch as the only cause. In the last planning session, planning itself renumbered quests, and a wanderer branch that has not synchronized since can allocate the same new number.

**Design choices**

- **What to do after a failed setup check.** Setup stops before bootstrap and leaves the worktree and branch in place. It tells the developer to integrate the definition into the merge target, remove the new worktree and its branch, and ask for setup again. This gives one recovery path. Resuming the same worktree was rejected: the assistant may bootstrap only a worktree it created in the current session, so a later session could not finish it. The assistant deletes neither the worktree nor the branch, as elsewhere in the guide.
- **The check uses the CLI**, as b029 decided, because the session's MCP server reads the main checkout. `cac wanderer get` for a missing wanderer prints "does not exist" and exits 1 (checked 2026-12-22).
- **No new stop condition.** The "Stop conditions" lists cover runs, not setup, and a test keeps them identical in all three texts.
- **Observations come from the travel.** The run already logs them there, so the pull request and report repeat them and cannot introduce a finding with no record.

## Plan

Paths are under `packages/crypts-and-commits/src/cac/core/templates/` unless stated otherwise. Line wrapping may differ from the text given here.

1. **`docs/wanderer-guide.md`** (owner of setup and runs)
   - "Set up a wanderer worktree", step 1: a disabled wanderer can be enabled before or after setup, but enabling reaches the worktree only after it is integrated into the merge target and the next run synchronizes.
   - Step 2: put the check between installing the checkout's own environment and `cac bootstrap init`. From the new worktree's root, `cac wanderer get NAME` must succeed. Use the CLI, because the session's MCP server reads the main checkout. If it fails, stop before bootstrapping and tell the developer that the definition has not reached the merge target. The developer integrates it, removes the new worktree and its branch, and asks for setup again. Never delete them yourself.
   - Run step 5 (Work): also log useful observations that fall outside the definition.
   - Run step 9 (Publish): the pull request lists the travel, the quests and any side observations: useful things the run noticed that its definition does not let it offer as quests.
   - Run step 10 (Report): include the side observations. The developer decides whether one becomes a rumor; never offer one as a quest to get it noticed.
   - "Alongside an open campaign": quest numbers can collide with quests from another wanderer's branch, or with numbers planning assigned while renumbering. Keep the statement that campaigns and planning capture rumors, never quests, and that planning renumbers such collisions (open or dismissed quests only).
2. **`skills/claude/wanderer/SKILL.md` and `skills/codex/wanderer/SKILL.md`**
   - Mirror every change in item 1 in the same setup steps, run steps and "Branch and integration" bullet, with identical wording in both flavors.
3. **`docs/planning-workflow.md`** (primary home of the collision rule) **and `docs/development-workflow.md`**
   - "Collision checks", identical in both: "its quest numbers can collide with another wanderer branch's or with numbers planning assigned while renumbering, and are renumbered on planning".
   - "Go deeper", identical in both: "... the migration guide for upgrades, adoption and maintenance, and the Wanderer Guide for setting up and running wanderers."
   - "Ownership", identical in both: replace "it never relaxes the gates above" with "it never relaxes the campaign workflow's review and approval gates", the Wanderer Guide's own wording.
   - Planning only, "Roadmap adoption": replace "the draft-only replacement and post-draft locks above still apply" with "the membership rules in "Promotion and campaign coupling" still apply". That section comes later in the guide and states both rules.
4. **`docs/branching-guide.md`**: correct the matching collision sentence.
5. **`skills/claude/world_manager/SKILL.md` and `skills/codex/world_manager/SKILL.md`**: add `wanderer-guide` for setting up and running wanderers to the "Go deeper" list.
6. **`docs/CHANGELOG.md` at the repository root**: in the unreleased wanderer entries, correct the collision sentence and mention the setup check and side observations.
7. **Tests in `packages/crypts-and-commits/tests/core/test_skills.py`**
   - Update `_COLLISION_RULE`, and check the corrected cause in the Wanderer Guide, the Branching Guide and both wanderer templates.
   - In the guide and both wanderer templates, check that the setup section has `cac wanderer get NAME` after the worktree is created and before `cac bootstrap init`, says to stop if it fails, and gives the enabling note.
   - In the same three texts, check that both the publish step and the report step name side observations.
   - Check that the "Go deeper" step in both phase guides and both world-manager templates names the Wanderer Guide.
   - Check that neither phase guide contains "locks above" or "gates above".
8. **Redeployment.** Ask the developer to run `cac bootstrap init` in this checkout. The assistant does not run it or edit `.claude/skills/` or `.agents/skills/`.

`docs/tool-reference.md` needs no change, because no command, argument, result or error changes. `docs/migration-guide.md` and `docs/workflow.md` need none either: the migration guide says only that quest numbers may collide across branches, which stays true, and the workflow index is not a copy of the "Go deeper" list.

## Verification

- `uv run pytest -q` passes with no skips added, `uv run ruff check .` reports no errors, and `uv run ruff format --check .` reports no changes.
- Both phase guides pass the budget tests with `CAC_RELEASE_GATE=1`, and their final sizes are reported. They start at 39,520 characters (planning) and 39,454 (development), against a limit of 40,000. If the complete wording does not fit, stop and ask the developer; do not condense existing text to make room.
- The new tests fail when the text they protect is removed. Temporarily remove, one at a time, the routing entry, setup check, corrected collision cause and side-observation instruction, confirm a failure for each, and restore the text.
- A search of the packaged templates and the root `docs/` finds no remaining claim that quest numbers collide only with another wanderer's branch, and no "locks above" or "gates above".
- A diff of the two wanderer templates, and of the two world-manager templates, shows only the provider differences that existed before.
- The setup check is tried in both directions: `cac wanderer get` succeeds for an existing wanderer and exits with an error for a missing one.
- After the developer redeploys, the deployed copies match the templates.

**Limits:** the tests check that the guidance is present, not that an agent follows it. No live wanderer setup or run is part of this encounter; the next real setup and run will be the first.

## Log

### Review - 2026-12-23T02:27:09Z - John Hoff

PASS-WITH-NOTES, recommend PROCEED. Independent review checked the plan against all five applicable lore items and found no conflicts. Skill changes are made only in the packaged templates and redeployed by the developer; the owning guides and all mirrors found change together, with sound reasons for leaving out the tool reference, migration guide and workflow index; no CLI or MCP contract changes; the test, lint and phase-guide budget gates are explicit. The reviewer confirmed the starting guide sizes, the pointer targets and the missing-wanderer exit code. Three wording notes for execution: (1) the failed-check message should say that the worktree's base commit lacks the definition, and cover a stale local merge target and unrelated command errors, not only a definition that was never integrated; (2) the enabling note should distinguish enabling integrated before setup from enabling after it; (3) the remove-and-repeat recovery should be reconciled with the nearby "reused, never recreated" rule. Proceeding is recommended because the scope matches b029, the notes only refine wording within the planned edits, and verification proves that each protected text is tested.

### Message - 2026-12-23T02:27:11Z - John Hoff

Main-thread response to the review: all three notes are accepted and handled during execution, within the planned edits. (1) If `cac wanderer get` says the wanderer does not exist, setup explains that the commit the worktree was cut from lacks the definition: integrate it, or update the local merge target if it is already integrated. Any other error is reported as it is. Both cases stop before bootstrap. (2) The enabling note says that a worktree has the enabled state only if enabling was integrated into the merge target before the worktree was cut, or arrives with the synchronization of a later run. (3) The recovery is limited to a setup that stopped before bootstrap; a wanderer worktree whose setup finished is still reused, never recreated.

### Opened - 2026-12-23T02:28:31Z - John Hoff

Opened with the developer's approval.

### Message - 2026-12-23T02:37:39Z - John Hoff

Plan items 1-7 are done and verified; redeployment (item 8) waits for the developer.

Deviation: setup now has five steps instead of three, because the definition check became its own step between creating the worktree and bootstrapping it. The skills' reference to bootstrap "in step 2" now says step 4. All three review notes are in the text.

Verification so far: 2186 tests passed; ruff check and format are clean; the budget tests pass with CAC_RELEASE_GATE=1 (planning 39,668 characters, development 39,598). Removing the routing entry, setup check, corrected collision cause or side-observation text was detected in all 20 cases tried, across every file that carries it, and the files were restored. No "collide only", "locks above" or "gates above" text remains in the templates or root docs. Claude and Codex templates differ only where they did before, apart from a step number that changed in both. `cac wanderer get` exits 0 for an existing wanderer and 1 for a missing one.

### Completed - 2026-12-23T02:39:09Z - John Hoff

All plan items are done and verified. The developer redeployed the skills with `cac bootstrap init`, and all eight deployed skill files match their templates; only the wanderer and world-manager copies changed. Completed with the developer's approval.

Not tested: no live wanderer setup or run has used the new guidance yet.
