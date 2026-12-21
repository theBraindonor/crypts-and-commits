---
archived: false
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T04:27:06Z'
depends_on:
- e003-wanderer-skill
kind: scripted
name: e004-wanderer-integration-guidance
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T04:57:17Z'
---

## Requirements

Ship the last b016 success condition: "integration guidance for a wanderer's sourcebook changes landing alongside an open campaign on another branch (collision checks, renumbering on planning)", plus the packaged doc updates it needs (branching-guide, phase guides) and the CHANGELOG framing. The wanderer-guide's placeholder "Branch and integration" section (from e003) is completed here, and the skill that changes wanderer records is named.

Developer decisions for this encounter (rulings `c016-e004-*`):

1. **One pull request per run** (`c016-e004-one-pull-request-per-run`).
   - Before starting a travel, a run checks for an open pull request from its own `wanderer-NAME` branch (`gh pr list --head wanderer-NAME --state open`).
   - Non-empty output means a pull request is open: the run stops and reports before starting a travel. Empty output means none is open. The exit code alone does not tell the two apart.
   - If the check cannot be made, the run continues and its report says the check was not possible. That covers `gh` missing, not signed in, no remote, or any other failure of the command.
   - When `gh` is missing, the run only pushes and the developer opens the pull request.
   - If publishing later fails for the same reason, the existing "pushing or opening the pull request fails" stop condition applies.
2. **Where wanderer definitions change** (`c016-e004-wanderer-definitions-change-in-planning-or-encounters`).
   - Wanderer records are created, edited, enabled, disabled, deleted and have regions assigned or unassigned either in a developer-confirmed planning session on the planning branch or in a campaign encounter.
   - Encounters will probably be the more common place, because many wanderers need tooling (scripts, hooks or configuration) built alongside their definition.
   - Changes reach a wanderer only once they are integrated into the merge target and the wanderer's next run synchronizes.
   - A run never changes wanderer records.
3. **world-manager owns wanderer record changes** (`c016-e004-world-manager-owns-wanderer-records`).
   - Both world-manager templates gain a Wanderers section next to regions and lore.
   - world-planner and campaign-manager route wanderer definition changes to world-manager in a planning session or an encounter.
   - The wanderer skill only reads its definition.
4. **Wanderer pull requests merge with a merge commit** (`c016-e004-wanderer-prs-merge-with-merge-commits`).
   - A wanderer pull request is never squashed or rebased, and the run's pull request description says so.
   - If one is squashed or rebased anyway, the developer resets `wanderer-NAME` to the merge target before the next run. A run never rebases or resets.

Out of scope:
- Any change to core, CLI or MCP behavior. No tool contract changes, so `tool-reference.md` stays as is unless a check below finds drift.
- Validating quests' `wanderer`/`run_log` fields.
- A concrete wanderer (b017, r016).
- Hooks for write-scope enforcement.
- Extending the bootstrap exception.
- Editing earlier rulings. `c016-e001-wanderer-record-shape` is refined by decision 2, whose ruling says so; planning reconciles the two during ruling triage.

## Rationale

e003 shipped the skill and guide but explicitly deferred the integration model. Without it, an agent running a wanderer, or a campaign session seeing a wanderer pull request land in the merge target, has no guidance on how the two interact. The b016 success condition stays unmet until then.

**One pull request per run.**
- A long-lived branch means a second run would otherwise pile onto an unmerged pull request, or fail at `gh pr create` only after doing all its work.
- Checking first means a run never wastes its work, and each pull request maps to exactly one travel.
- `gh pr list` exits 0 whether or not a pull request is open, so the run reads its output.
- Treating every failed check as "not possible", rather than as a stop, keeps runs working without authenticated `gh`. The report keeps the skipped check visible.

**Planning or an encounter for definitions.**
- A wanderer's definition must be in the merge target before setup, because the worktree is cut from it and a run reads its definition from its own checkout.
- Planning fits pure definition changes. An encounter fits when the wanderer needs supporting tooling, which is code and goes through the campaign gates.
- Since e001, the `wanderer_*` mutation tools have had no skill that routes them. world-manager already owns the other region-like records (regions, lore), so it owns these too, and the planning and campaign skills point to it.

**Merge commits.**
- After a squash merge, the wanderer branch and the merge target share no merge base for the quests the run added.
- If planning later promotes, dismisses or archives one of those quests, the next sync hits an add/add conflict.
- If planning renumbers one, the next sync silently brings back the old quest as a duplicate.
- A run may not reset its branch, so it cannot recover on its own.
- A merge commit keeps the shared history, so later planning changes sync back cleanly. This repository already integrates with merge commits.

**Doc ownership** (`workflow-doc-source-of-truth`):
- `wanderer-guide` owns wanderer procedure: the branch model, the merge-commit requirement, the one-pull-request rule and the run steps.
- `planning-workflow` is primary for collision checks and synchronization, with an identical mirror in `development-workflow`. The wanderer collision facts go into both guides' "Collision checks" sections as one identical sentence.
- The rule on where definitions change spans both phases, so it gets one identical sentence in both guides too.
- The phase guides say each skill implements their procedure. The affected skill mirrors are therefore updated in the same change:
  - world-manager, which performs the changes;
  - world-planner and campaign-manager, which route to it;
  - the wanderer skill, which never changes definitions.
- The lore line saying the phase guides carry "only a pointer" is amended (a context edit, with developer approval).
- Both phase guides are already over the 40,000-character release gate. Complete guidance is written anyway, and b021 restores the budget.

**Collision reasoning.**
- A wanderer pull request carries only its travel, its quests and any paths Changes Allowed declares persistent.
- Travels never collide: core names them from the wanderer and its UTC start time.
- Quests can collide only with quests from another wanderer branch, since campaigns and planning capture rumors, never quests. Planning renumbers those (open or dismissed only).
- A wanderer never writes campaign, encounter or boss records, so boss ownership and encounter numbering cannot break.
- Merging the merge target into an execution branch is optional for a campaign. When it happens, the existing after-integration collision check applies unchanged.
- Declared persistent code paths may conflict textually and are resolved through normal Git integration.

## Plan

1. **`wanderer-guide.md`: complete "Branch and integration".** Replace the placeholder with five subsections.
   - **Branch model.**
     - `wanderer-NAME` is cut from the merge target at setup and is long-lived.
     - The run never switches off it, never rebases or resets it, and synchronizes from the merge target at the start of each run.
     - A disabled wanderer's branch and worktree stay in place. Deleting them is developer-run.
   - **Merge commits only.** Decision 4: why squash and rebase break the next sync, the statement every pull request description carries, and the developer-run reset recovery.
   - **Where definitions change.** Decisions 2 and 3.
     - Changes happen in a planning session or a campaign encounter, through world-manager, never during a run.
     - The definition must be integrated into the merge target before setup.
     - Later edits, enable and disable included, reach the wanderer at its next sync after integration.
     - To stop a wanderer immediately, the developer simply does not run it.
   - **One pull request per run.** Decision 1, including the output reading and the failed-check fallback.
   - **Alongside an open campaign.**
     - The collision reasoning above.
     - A wanderer pull request integrates into the merge target independently of any open campaign and never changes campaign lifecycle.
     - The developer reviews and merges it under the project's normal policy, with a merge commit. A wanderer never merges.
     - Quests reach planning only after integration and planning's synchronization. Planning renumbers collisions first, then triages quests alongside rumors.
     - This section names planning-workflow's "Collision checks" as the primary home of the collision rule it mirrors.

   Also update the guide's procedure:
   - Add the open-pull-request check to run step 1, before synchronizing.
   - Add the stop condition "a pull request from a previous run of this wanderer is still open".
   - In publish step 9, have the pull request description include the merge-commit requirement.

2. **Wanderer skill templates (both flavors).** Mirror the guide:
   - Run step 1 gets the open-pull-request check, the output reading and the fallback.
   - Add the new stop condition.
   - Publish step 9 gets the merge-commit statement in the pull request description.
   - Add one Authorization sentence: definitions change only through world-manager in planning or a campaign encounter, never during a run, and a run never resets its branch after a squash.
   - Claude flavor: add `Bash(gh pr list *)` to `allowed-tools` (read-only).
   - Keep the flavors identical apart from tool-name prefixes, frontmatter and the client-specific setup notes.

3. **world-manager templates (both flavors).**
   - Add a `## Wanderers` section after `## Regions`, in the same style as that section. It lists each tool with its CLI fallback (`cac wanderer ... --help`), matching the existing contracts in `tool-reference.md`:
     - `wanderer_get`, `wanderer_list`;
     - `wanderer_create(name, body, summary, regions)`, which starts disabled and needs one or more existing regions;
     - `wanderer_update(name, body, summary)`;
     - `wanderer_enable` / `wanderer_disable`;
     - `wanderer_assign_region` / `wanderer_unassign_region` (removing the last region is refused);
     - `wanderer_delete` (unguarded; travels keep their history).
   - The section intro gives:
     - the body template's sections: Purpose, Process, Changes Allowed (stating what persists), Tools and Techniques Allowed, Outcome;
     - decision 2: changes happen in a developer-confirmed planning session or a campaign encounter, never during a wanderer run, and reach a wanderer only after integration and its next sync;
     - a pointer to `docs_get("wanderer-guide")` and the `wanderer` skill for setup and runs.
   - Extend the frontmatter description to mention wanderers.
   - Both flavors stay identical apart from tool-name prefixes and frontmatter.

4. **world-planner and campaign-manager templates (both flavors).** Add one short line in each, next to the existing quest text:
   - wanderer definitions (create, edit, enable, disable, delete, regions) change through world-manager during a planning session (world-planner) or within an encounter (campaign-manager), and reach a wanderer after integration and its next sync;
   - setting up and running wanderers belongs to the `wanderer` skill.

   This adds no new gate; ordinary approvals apply (context-edit approval in planning, encounter gates in a campaign).

5. **`branching-guide.md`.**
   - Add a `wanderer-NAME` row to the "Branch roles and reasons" table: "A wanderer's runs: its travels, quests and declared persistent changes" / "No campaign; long-lived; integrated with merge commits only".
   - After the existing quest-renumbering paragraph in "Allocate numbers and check conflicts", add a short paragraph:
     - travels never collide;
     - quest collisions come only from other wanderer branches and are renumbered on planning;
     - a wanderer pull request never touches campaign, encounter or boss records, and integrates with a merge commit;
     - `docs_get("wanderer-guide")` covers the branch model.
   - Keep the guide's existing statement that only planning renumbers.

6. **Phase guides.** Two shared additions, each identical in `planning-workflow.md` (primary) and `development-workflow.md` (mirror):
   - **Next to the existing wanderer skill bullet.** Wanderer records are created, changed, enabled, disabled or deleted through world-manager in a planning session or a campaign encounter, never during a wanderer run. The Wanderer Guide owns how those changes and a wanderer's pull requests (merged with a merge commit) integrate.
   - **Appended to the "Collision checks" paragraph.**
     - A pull request integrated from a wanderer's branch carries only its travel, its quests and paths its Changes Allowed section declares persistent.
     - Travel names never collide.
     - Its quest numbers can collide only with another wanderer branch's and are renumbered on planning.
     - It never writes campaign, encounter or boss records, so the ownership and encounter-number checks are unaffected.

   Write both in full per `workflow-doc-source-of-truth`.

7. **Drift check.** Confirm that `tool-reference.md`, `workflow.md`, `CLAUDE.md` (including its world-manager skill bullet), `AGENTS.md`, `README.md` and `docs/QUICKSTART.md` contain no statement this contradicts. Examples:
   - a world-manager description that omits wanderers;
   - "a run opens a pull request" with no open-pull-request check;
   - "planning workflow covers only quests".

   Update any that do, and report what changed.

8. **CHANGELOG.** Under Unreleased, add:
   - the integration guidance: the long-lived branch model, merge commits only, one pull request per run, where definitions change, and how wanderer pull requests land alongside an open campaign;
   - world-manager's new Wanderers section.

9. **Tests.** In `tests/core/test_skills.py`, and in `tests/core/test_docs.py` where appropriate:
   - **Wanderer skill.** Extend the guardrail-phrase test (both flavors) and the guide-ownership test with:
     - the open-pull-request stop;
     - the non-empty-output reading;
     - the failed-check fallback;
     - the merge-commit requirement;
     - the definitions-change rule.
   - **Claude `allowed-tools`.** Extend the test to expect `Bash(gh pr list *)`, while still rejecting `Bash(cac *)` and a blanket `Bash(git merge *)`.
   - **world-manager.** Pin both flavors for:
     - a `## Wanderers` section naming `wanderer_create`, `wanderer_update`, `wanderer_enable`, `wanderer_disable`, `wanderer_delete`, `wanderer_assign_region` and `wanderer_unassign_region`;
     - the planning-or-encounter rule.
   - **Routing lines.** Pin the world-manager routing line in world-planner and campaign-manager, both flavors.
   - **Existing metadata test.** It already checks that every named MCP tool and `cac` command exists, so it covers the new references.
   - **Phase guides.** Pin both shared sentences (definitions and collision checks) as identical in both guides.
   - **Branching guide.** Pin that the role table names `wanderer-NAME` and points at `wanderer-guide`.

10. **Context edits.** Each needs separate developer approval during execution.
    - **`workflow-doc-source-of-truth` lore (required).** Its `wanderer-guide.md` bullet says the guide "carries only a pointer in each phase guide". It becomes: a pointer plus the shared rules on where wanderer definitions change and how wanderer pull requests affect collision checks, both with their primary home in planning. The summary changes only if the developer wants it to.
    - **World body.** Only if its Wanderer or Skills text contradicts decisions 2–4 (for example, which skill owns wanderer records): propose the wording.
    - Any other contradiction found is proposed, not applied.

11. **Deployment.** Templates only. Never edit `.claude/skills/` or `.agents/skills/`. The developer redeploys with `cac bootstrap init` (`skills-authored-only-in-templates`).

## Verification

- `uv run pytest -q` passes. The only allowed warnings are the known phase-guide size warnings (b021 scope).
- `uv run ruff format .` is applied, then `uv run ruff check .` and `uv run ruff format --check .` are clean.
- A manual diff confirms that the Claude and Codex templates of the wanderer, world-manager, world-planner and campaign-manager skills differ only in tool-name prefixes, frontmatter and the existing client-specific passages.
- Both shared phase-guide sentences are identical in both guides (test-pinned).
- `cac docs get wanderer-guide` and `cac docs get branching-guide` return the updated guides.
- A read-through confirms these all agree:
  - the guide's "Branch and integration" section;
  - the skills' Run step 1, publish step and stop conditions;
  - world-manager's Wanderers section;
  - the branching-guide paragraph;
  - the phase guides' sentences.
- **Limits.**
  - No end-to-end wanderer run, real wanderer pull request or squash scenario is exercised. The squash analysis comes from Git merge-base semantics. b017 is the first real run, and gaps found there go back to planning as rumors.
  - `gh pr list` behavior is taken from its documented `--head`/`--state` flags, not exercised.

## Log

### Review - 2026-12-21T04:40:57Z - John Hoff

PASS-WITH-NOTES. This is the third independent review. The first was PASS-WITH-NOTES/REVISE, which added the collision-check sentence to the phase guides, the lore amendment and the gh failure fallback. The second was REJECT/REVISE, which added the world-manager Wanderers section with routing from the planning and campaign skills, plus the merge-commits-only requirement. The plan is consistent with all five applicable lore items.
- Skill changes are made in templates only, and the developer redeploys.
- There are no CLI or MCP contract changes, and the wanderer tool names match `tool-reference.md`.
- The test and ruff gates are stated.
- Ownership is placed correctly. wanderer-guide owns the procedure. planning-workflow is primary for the collision and definition sentences, with an identical development copy pinned by tests. All four affected skill pairs are updated together. The `workflow-doc-source-of-truth` lore amendment goes through as an approved context edit. The phase-guide budget is handled correctly.

Notes:
1. Step 1 must also add `gh pr list` to the guide's "Pre-approved commands (Claude Code)" list. Step 2 widens the Claude skill's `allowed-tools`, and leaving the guide's list unchanged makes the owning doc inaccurate (a mirror gap under workflow-doc-source-of-truth).
2. Revise the existing "ordinary record work ... (world-manager style)" text in the guide and both wanderer skills rather than adding a parallel sentence.
3. The squash recovery should also cover the remote wanderer-NAME branch (a developer-run force-push or delete), or the next run's push is rejected.
4. The open-pull-request check should read stdout only, or use `--json number` with `[]` meaning none open, so gh's interactive "no open pull requests" message is not misread.

Reviewer recommendation: REVISE. These small wording and plan fixes belong in the draft before review locks the sections. None of them changes the design.

Main-thread recommendation and developer decision: proceed to reviewed, and record notes 1-4 as execution-time handling in an encounter message so they survive the lock. The developer directed proceeding with the unchanged draft.

### Message - 2026-12-21T04:41:04Z - John Hoff

Main-thread responses to the third review's notes. The developer approved handling all of them during execution; each is binding on execution.
1. The guide's "Pre-approved commands (Claude Code)" list gains `gh pr list`, so the owning doc matches the skill's `allowed-tools`.
2. Rather than adding a parallel Authorization sentence, revise the existing "ordinary record work" text in wanderer-guide ("Wanderers and travels") and in both wanderer skills. It will say that definitions change through world-manager, in a planning session or a campaign encounter, never during a run. Plan step 2's "one Authorization sentence" is satisfied by that revision, plus the run-never-resets statement wherever it fits best.
3. Squash recovery also covers the remote branch. After resetting the local `wanderer-NAME` to the merge target, the developer force-pushes it or deletes `origin/wanderer-NAME`; this is developer-run, and a run still never force-pushes. The guide also notes that repositories which auto-delete merged head branches are harmless here, because the next run's `git push -u` recreates the branch. Ruling c016-e004-wanderer-prs-merge-with-merge-commits is updated to match.
4. The open-pull-request check uses `gh pr list --head wanderer-NAME --state open --json number`. `[]` means none is open, and a non-empty array means one is open. Any command failure means the check was not possible. This replaces the plan's looser "non-empty output" wording, and the tests pin it. `allowed-tools` stays `Bash(gh pr list *)`.
Also: `uv run ruff format .` is applied before the ruff checks (clean-tests-and-lint).

### Opened - 2026-12-21T04:44:32Z - John Hoff

Developer approved opening.

### Message - 2026-12-21T04:52:42Z - John Hoff

Execution complete, and verification passed.

Implemented:
- **wanderer-guide.md**
  - New "Branch and integration" section with five subsections: Branch model, Merge commits only (with local and remote developer-run recovery, and a note that auto-deleted head branches are recreated by `push -u`), Where definitions change, One pull request per run, and Alongside an open campaign. The last one mirrors planning's "Collision checks" as its primary home.
  - Run step 1 gains the open-pull-request check (`gh pr list --head wanderer-NAME --state open --json number`; `[]` means none is open; any failure means the check was not possible).
  - New stop condition for an open pull request from a previous run.
  - The publish step's pull request description states that it must be merged with a merge commit.
  - Authorization now forbids rebase and reset.
  - The pre-approved command list names the read-only `gh pr list` (note 1).
  - The "ordinary record work" text is rewritten to name world-manager and planning sessions or encounters (note 2).
- **Wanderer skill templates (both flavors):** the same Run step 1, stop condition and publish changes, the rewritten definitions text, no rebase or reset, and a short "Branch and integration" section. Claude `allowed-tools` adds `Bash(gh pr list *)`.
- **world-manager (both flavors):** a new `## Wanderers` section covering all nine `wanderer_*` tools with CLI fallbacks, plus the planning-or-encounter rule and a pointer to the wanderer guide. The intro and frontmatter description now mention wanderers.
- **world-planner and campaign-manager (both flavors):** a routing line saying wanderer definitions change through world-manager.
- **branching-guide.md:** a `wanderer-NAME` role row and a collision and integration paragraph.
- **Phase guides:** two identical shared additions (the definitions rule and the "Collision checks" sentence), and the world-manager bullet now includes wanderer definitions.
- **Drift fixes:** CLAUDE.md's world-manager and wanderer bullets, and README's skills sentence. No contradictions were found in AGENTS.md, QUICKSTART.md, workflow.md or tool-reference.md.
- **CHANGELOG:** two Unreleased entries.
- **Tests:** seven new tests, covering both wanderer flavors' integration rules, `gh pr list` pre-approval in the skill and guide, the guide's integration model, the identical shared phase-guide sentences, the branching-guide row, world-manager's Wanderers section in both flavors, and the routing lines in the planner and campaign skills in both flavors.

Context edits (developer-approved):
- **workflow-doc-source-of-truth lore:** the wanderer-guide bullet is rewritten as proposed. Its summary now says "owns wanderer setup, runs and integration". To fit the 500-character summary limit, "workflow.md is a routing index." was shortened to "workflow.md routes." with the same meaning.
- **World body:** the Wanderer bullet gains the definitions and merge-commit sentence, and Skills says world-manager "manages wanderer definitions".

Verification:
- `uv run ruff format .` applied, then `ruff check` and `ruff format --check` are clean.
- `uv run pytest -q`: 2045 passed, with only the two known phase-guide size warnings (development-workflow 41,024 and planning-workflow 43,924 characters; b021 scope).
- `cac docs get wanderer-guide` and `cac docs get branching-guide` succeed.
- The Claude and Codex diff counts for the wanderer, world-manager, world-planner and campaign-manager skills are unchanged from HEAD (18, 9, 9 and 60 differing lines). These are only the pre-existing client-specific passages.
- A read-through confirms that the guide, skills, branching guide and phase guides agree.

Limits: no real wanderer run, wanderer pull request or squash scenario was exercised, and `gh` behavior was not exercised; b017 is the first real run. Deployment into this repo is developer-run (`cac bootstrap init`).

### Completed - 2026-12-21T04:57:17Z - John Hoff

Verification passed: ruff clean, pytest 2045 passed (only the known phase-guide size warnings, b021 scope), cac docs get works for wanderer-guide and branching-guide, and the skill flavors differ only in their pre-existing client-specific passages. Shipped the wanderer integration model (wanderer-guide "Branch and integration", one pull request per run, merge commits only with developer-run recovery), world-manager ownership of wanderer records with routing from world-planner and campaign-manager, the branching-guide row and paragraph, the shared phase-guide rules, and the drift and CHANGELOG updates, plus the developer-approved lore and world edits. The developer confirmed completion and redeployed the skills with cac bootstrap init.
