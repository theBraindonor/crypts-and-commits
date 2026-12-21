---
archived: false
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T03:58:29Z'
depends_on:
- e002-travel-log-record
kind: scripted
name: e003-wanderer-skill
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T04:21:38Z'
---

## Requirements

Ship the **wanderer** skill (b016 success condition: "a wanderer skill in Claude and Codex template flavors covering worktree setup, running, recording quests (with run details), commit, push and PR, with explicit guardrails for what autonomy is allowed versus what still needs developer approval"), plus the packaged doc that owns its procedure.

Developer decisions for this encounter (rulings `c016-e003-*`, recorded at draft time):

1. **Skill shape:** a new fourth skill named `wanderer`, in both template flavors, with two parts. **Set up** runs once from the main checkout at the developer's request and creates the wanderer's long-lived worktree on branch `wanderer-<name>`, using the existing "Create a worktree" procedure and its fresh-worktree bootstrap exception. **Run** happens in a client session rooted in that worktree, because a session's MCP server writes only to the checkout it started in.
2. **Owning doc:** a new registered doc, `wanderer-guide` (`docs_get("wanderer-guide")` / `cac docs get wanderer-guide`), owns setup, the run procedure and the guardrails. e004 adds the long-running branch and integration model to it. The phase guides get only a short pointer. Wanderers otherwise stay out of planning-workflow (developer decision in e001).
3. **Code changes:** a run commits code only where the wanderer's Changes Allowed section explicitly says a change persists, and only within the paths it names. Every other working change, such as a temporary mutation, is reverted before commit. The run verifies that the tree holds nothing else, so a PR normally carries only sourcebook changes: the travel and any quests.
4. **Duplicate findings:** before offering a quest, the run searches existing quests, archive included. If an open or promoted quest already covers the finding, the run records that in its travel log instead of offering a new quest. It re-offers a dismissed finding only with new evidence, naming the earlier quest.

Also in scope (carried from e001): both world-manager templates' `region_delete` description says deletion is "refused while any lore or unarchived encounter still names it". It must also name wanderers.

Settled defaults, confirmed with the developer before drafting:
- The branch is `wanderer-<name>`.
- No example wanderer ships in the templates. b017 (mutation testing) is the first real run, which answers the c016 open question.

Out of scope:
- The integration model for a wanderer PR landing alongside an open campaign (collision checks, quest renumbering on planning), the branching-guide changes, and the full CHANGELOG framing. All of these are e004.
- Any concrete workload.
- Hooks.
- Extending the bootstrap exception.
- Validating quests' `wanderer`/`run_log` fields.

## Rationale

e001 and e002 shipped the wanderer and travel records. Nothing yet tells an agent how to run a wanderer, so b016's autonomy goal is not met.

**Why a separate skill.** campaign-manager is already about 36 KB. Its gates (independent review, three encounter approvals) are deliberately not part of a wanderer run. b016 says reduced-approval operation "never relaxes the main campaign workflow", and a separate skill keeps that boundary visible.

**Why two parts.** Setup has to run where the developer is, in the main checkout. A run has to run in the worktree's own session so that its MCP writes land in the wanderer's branch.

**Why a new doc.** `workflow-doc-source-of-truth` requires skill procedure to have an owning doc. development-workflow is already over its 40,000-character budget (40,063), and the developer decided the planning workflow needn't cover wanderers. A dedicated guide avoids growing either phase guide and gives e004 a home for the branch model.

**Why reverts and the duplicate check.** Reverting non-persistent changes keeps "findings, not code" (b016) the default even for wanderers that must mutate code to work. The duplicate check keeps repeated runs from flooding triage with the same finding.

**Authorization model** (b016 planning decision):
- The developer's explicit request to run a named wanderer authorizes that run to sync its own branch from the merge target, write its travel and quests, make changes within Changes Allowed, commit, push `wanderer-<name>`, and open a PR into the merge target.
- That request never authorizes merging, force-pushing, switching branches, deleting the worktree or branch, re-bootstrapping, or anything outside the wanderer's regions and Changes Allowed.
- Invoking the skill alone authorizes nothing.

**Pre-approved commands** (revised after the first review):
- The Claude flavor pre-approves only the commands a run needs. `cac bootstrap init` and arbitrary merges therefore still prompt.
- `git push` stays pre-approved because a prompt would break b016's "no developer steps". "Never force" is therefore enforced by the skill text, not the permission pattern. This is the developer's accepted declarative-permission tradeoff, and the guide states it openly.

## Plan

1. **Register the skill.**
   - Add `"wanderer"` to `config.SKILL_NAMES` (`core/config.py`).
   - Create the template packages `templates/skills/claude/wanderer/` and `templates/skills/codex/wanderer/`, each with an empty `__init__.py` and a `SKILL.md`.
   - `core/skills.py::deploy_skills` needs no change: it already iterates `SKILL_NAMES`.

2. **Write the Claude flavor** (`templates/skills/claude/wanderer/SKILL.md`).
   - **Frontmatter:**
     - `name: wanderer`.
     - A description covering setting up and running wanderers.
     - `allowed-tools` limited to:
       - CLI fallbacks a run uses: `Bash(cac index *)`, `Bash(cac world get *)`, `Bash(cac wanderer get *)`, `Bash(cac region get *)`, `Bash(cac lore get *)`, `Bash(cac travel *)`, `Bash(cac quest *)`. No blanket `cac *`, so `cac bootstrap init` always prompts.
       - Read-only git: `Bash(git status *)`, `Bash(git diff *)`, `Bash(git log *)`, `Bash(git rev-parse *)`.
       - Sync: `Bash(git fetch origin *)`, `Bash(git merge origin/*)`. Only remote-tracking merges are pre-approved.
       - Publishing: `Bash(git add *)`, `Bash(git commit *)`, `Bash(git push *)`, `Bash(gh pr create *)`.
       - Cleanup: `Bash(git restore *)`.
       - `mcp__crypts-and-commits`.
     - The workload's own tools (for example a mutation runner) are deliberately not pre-approved. They come from the project's own permission settings, and the skill never widens them.
     - The guide and skill state openly that `git push *` cannot technically exclude `--force`. "Never force" is a skill rule.
   - **Body sections:**
     - **Scope and authorization.** What the skill owns. Use MCP first and the CLI only as a fallback, and never touch managed files directly. State the authorization model from Rationale exactly. List what always stops the run and goes back to the developer:
       - the wanderer is missing or disabled;
       - the session is not rooted in the wanderer worktree, or is on the wrong branch, detached or dirty;
       - the sourcebook is missing or broken, or a re-bootstrap is needed;
       - a merge conflict during sync (abort the merge, then report);
       - a needed change or tool outside Changes Allowed, Tools and Techniques Allowed, or the wanderer's regions;
       - leftover untracked or modified files after cleanup (see Run step 7);
       - push or PR creation fails;
       - any request to merge, force-push, or delete the worktree or branch.
     - **Set up a wanderer worktree** (main checkout, at the developer's request):
       1. Confirm the wanderer exists (`wanderer_get`) and is enabled, or tell the developer it is disabled.
       2. Follow "Create a worktree" in `docs_get("branching-guide")`, with branch `wanderer-<name>` cut from the merge target, including the fresh-worktree bootstrap exception, `cac index rebuild` and `codegraph init` where the project uses it. State the exception's exclusions inline: never the primary checkout, scratch, test or temporary directories, repair of a missing or broken sourcebook, or redeploying edited templates. Report any tracked skill-copy changes bootstrap makes rather than adopting them.
       3. Tell the developer to start a new session rooted in the worktree and ask it to run the wanderer.
       4. An existing wanderer worktree is reused, never recreated. Re-bootstrapping it is developer-run.
     - **Run a wanderer** (worktree session; numbered steps):
       1. **Preconditions:** the branch is `wanderer-<name>`, the tree is clean and HEAD is not detached; `world_get` succeeds; run `cac index rebuild`.
       2. **Sync:** `git fetch origin <merge_target_branch>`, then `git merge origin/<merge_target_branch>`, with the merge target taken from the world's `merge_target_branch`. On a conflict, `git merge --abort` and stop. Run `cac index rebuild` again after a merge.
       3. **Read the definition:** `wanderer_get`, which must be enabled. Read each region with `region_get` for its `path` and assigned lore. Hydrate world and region lore with `lore_get` so applicable lore governs the work.
       4. **Start the travel:** `run_commit` = `git rev-parse HEAD` after sync, then `travel_start(wanderer, run_commit, message)`. Keep the returned name as the run log.
       5. **Work:** follow Process inside the regions' paths, using only Tools and Techniques Allowed and making only changes Changes Allowed permits. Record milestones and notable dead ends with `travel_log(name, message)`.
       6. **Offer quests:**
          - **Duplicate check:** `index_search(phrase, object_type="quest", include_archived=True)` and `quest_get` on any hits. An open or promoted match goes to the travel log instead of a new quest. A dismissed match is re-offered only with new evidence, naming the earlier quest.
          - **Numbering:** allocate `qNNN-slug` with the same rule and wording as planning-workflow's quest numbering (numeric max+1 over every page of `quest_list(include_archived=True)` on this branch). Collisions are renumbered later on planning.
          - **Capture:** `quest_create(name, body, summary, origin, wanderer, run_commit, run_log)` with the body shaped by the wanderer's Outcome section, `origin` naming the wanderer run, and `run_log` set to the travel name.
       7. **Clean up:**
          - Revert every tracked change that Changes Allowed does not explicitly say persists (`git restore`).
          - Check `git status` / `git diff --stat`. Only sourcebook changes and permitted persistent paths may remain.
          - If any other untracked or modified file remains, for example a non-ignored output the workload created, **stop and report** it with a `travel_log` entry. Never delete it automatically (no `git clean`). Ignored files are unaffected.
       8. **Close the log:** a final `travel_log` entry summarizing the run and listing the quests offered (or none) and the duplicates logged.
       9. **Publish:** commit on `wanderer-<name>` (a message naming the wanderer and travel, plus the project's commit attribution conventions), `git push -u origin wanderer-<name>` (never force), then open a PR into the merge target with `gh pr create` where available, listing the travel and quests. If no PR tooling is available, report the pushed branch for the developer to open the PR. Never merge.
       10. **Report** to the developer: travel name, quests, duplicates, PR link or pushed branch, and anything that stopped the run.
     - **Procedure pointers:** read `docs_get("wanderer-guide")` for procedural questions, `docs_get("tool-reference")` for exact contracts, and `docs_get("branching-guide")` for worktree creation. Wanderers never capture rumors or rulings, never create or alter campaigns, encounters or bosses, and never edit wanderer records during a run.

3. **Write the Codex flavor** (`templates/skills/codex/wanderer/SKILL.md`).
   - Same content, with bare tool names (`wanderer_get`, `travel_start`, ...) and no `allowed-tools` frontmatter, matching the existing Codex mirrors.
   - The setup step reflects the Codex notes in "Create a worktree" (start a fresh Codex session rooted in the worktree; hook and trust review through `/hooks`). The Branching Guide's bootstrap exception already covers both Claude Code and Codex.

4. **Fix `region_delete` in world-manager.** In both world-manager templates, the `region_delete` line becomes: refused while any lore, unarchived encounter or wanderer still names it.

5. **Add the new doc `templates/docs/wanderer-guide.md`.** It is the owning procedural doc:
   - what a wanderer and a travel are (brief, pointing at tool-reference for contracts);
   - the authorization model, the pre-approved command tradeoff and the stop conditions;
   - setup, with the bootstrap exception's exclusions inline;
   - the run procedure from step 2 above (the skills mirror it);
   - duplicate handling, the keep/revert rule and the untracked-file stop;
   - quest capture with run details, with numbering wording consistent with planning-workflow;
   - a placeholder "Branch and integration" section stating only what this encounter needs: the branch name, sync from the merge target, PR into the merge target, and that quests are triaged on planning after synchronization. e004 completes it.

   The dismissed-quest re-offer convention is a wanderer capture rule, not triage. planning-workflow's triage text ("never merge similar quests") is unchanged.

   Register the doc in `core/docs.py::_DOCS` with a summary.

6. **Update the docs registry references.** Add the new doc to:
   - `workflow.md`, as a routing entry;
   - `tool-reference.md`'s registered-docs list (around line 858);
   - the docstrings in `cli/docs.py` (`get_doc`) and `mcp/docs.py` (`docs_get`).

7. **Add phase-guide pointers.** Add one identical short sentence to both `planning-workflow.md` and `development-workflow.md`, next to the existing wanderer/quest connection text: the wanderer skill and `docs_get("wanderer-guide")` own wanderer setup and runs. Write complete guidance per `workflow-doc-source-of-truth`; the size budget is a release gate and b021 restores it.

8. **Update `tests/core/test_skills.py`:**
   - Expect `wanderer` paths in `test_deploy_skills_creates_all_flavor_files`.
   - Extend the callable-name regex with `wanderer|travel`.
   - Map `wanderer` to `wanderer-guide` in the phase-doc check, and assert that its doc targets also include `branching-guide`.
   - Add a test pinning, in both flavors: the authorization and stop rules ("never merge", "never force"), the keep/revert rule and the untracked-file stop, the duplicate check, `run_log` set to the travel name, and Set up and Run as separate sections.
   - Add a test that the Claude flavor's `allowed-tools` contains neither `Bash(cac *)` nor a blanket `Bash(git merge *)`.
   - Add `wanderer` to the never-captures-quests check's inverse: the wanderer skill does use `quest_create`, while campaign-manager still never does.
   - Add the wanderer templates to the bootstrap-exception phrase table.

9. **Update the other tests.**
   - `tests/core/test_docs.py`: assert `wanderer-guide` is registered. The existing per-doc tests (resource and budget, canonize wording) cover it automatically.
   - `tests/cli/test_bootstrap.py` (around line 260): include `wanderer` in its skill-name loop.
   - `tests/mcp/test_docs.py`: its `docs_get` description drift guard covers the new doc.

10. **Update the other docs.**
    - `CLAUDE.md`: Agent skills section (four skills, with a `wanderer` bullet), the `templates/skills/...` path list, and the docs list in the templates bullet. Check `AGENTS.md` and `docs/QUICKSTART.md` for three-skill enumerations and update any found.
    - `migration-guide.md`: in "Upgrading from 0.4.0 to 0.5.0", a short note that bootstrap now deploys a fourth skill, `wanderer`, and registers `wanderer-guide`.
    - `docs/CHANGELOG.md`: an entry for the skill and doc. e004 adds the integration framing.

11. **Context edits** (each needs separate developer approval during execution):
    - `skills-authored-only-in-templates` lore: its template path list `{world_manager,world_planner,campaign_manager}` gains `wanderer`. The summary is unchanged.
    - `workflow-doc-source-of-truth` lore: a bullet giving `wanderer-guide`'s role (owns wanderer setup, run procedure and guardrails, with the wanderer skill mirroring it). The summary may need one clause, which goes to the developer for approval.
    - World body: if it enumerates the three skills, add the wanderer skill.

12. **Deployment.** Templates only. Never edit `.claude/skills/` or `.agents/skills/`. Ask the developer to run `cac bootstrap init` to deploy, per `skills-authored-only-in-templates`. If the developer wants to iterate on skill behavior after deploying, use that lore's skill-behavior tuning exception (each edit captured as a ruling).

## Verification

- `uv run pytest -q` passes. The only allowed warnings are the known phase-guide size warnings, logged as b021 scope.
- `uv run ruff check .` and `uv run ruff format --check .` are clean.
- Both wanderer templates deploy into a scratch directory via `skills.deploy_skills`, which the tests cover. Every MCP tool and `cac` command they name exists, which the metadata test checks. The narrowed `allowed-tools` list is pinned by a test.
- A manual diff confirms the Claude and Codex wanderer templates match apart from tool-name prefixes, frontmatter and the client-specific setup notes. The phase-guide pointer sentence is identical in both guides. The guide's quest numbering wording is checked against planning-workflow's.
- `cac docs get wanderer-guide` and `docs_get("wanderer-guide")` return the guide.
- **Limits.** An end-to-end autonomous run is not verified in this encounter: there is no real wanderer yet. The first real run (b017) validates behavior, and gaps found there go back to planning as rumors or use the tuning exception. Deployment into this repo is developer-run after the commit.

## Log

### Review - 2026-12-21T04:10:44Z - John Hoff

PASS-WITH-NOTES (independent re-review after revision; the first review was also PASS-WITH-NOTES, after which the developer directed revisions narrowing allowed-tools and adding the untracked-file stop). Reviewed against clean-tests-and-lint, cli-mcp-parity, console-best-practices, skills-authored-only-in-templates and workflow-doc-source-of-truth. Skill text is authored only in templates, and deployment stays developer-run. The new wanderer-guide owns the procedure, and both phase guides, workflow.md, tool-reference and the docs_get/get_doc docstrings are updated together under the existing drift guards. Guidance is written in full despite the phase-guide budget. Verification gates on pytest and ruff. Notes: (a) the workflow-doc-source-of-truth amendment in step 11 is required, since the lore names only the phase guides as procedural owners; it must land in this encounter with developer approval. (b) wanderer-guide should name planning-workflow as the primary home of the quest-numbering rule it mirrors. (c) Unverified: confirm the region_delete MCP docstring, CLI help and tool-reference already name wanderers, and update them here if not. (d) Scope git restore so it never discards the travel or quests, and note that git merge --abort will prompt. Recommendation: PROCEED, addressing (a)-(d) during execution; none calls for redrafting.

### Message - 2026-12-21T04:10:47Z - John Hoff

Main-thread responses to re-review notes (handled during execution):
(a) The workflow-doc-source-of-truth lore amendment (step 11) is treated as required and lands in this encounter. It is a context edit, so it waits for separate developer approval.
(b) wanderer-guide's quest-capture section names planning-workflow as the primary home of the quest-numbering rule. The guide mirrors that rule.
(c) Verified before review, no change needed: mcp/region.py:49 and cli/region.py:138 already say "Refused while any lore, unarchived encounter or wanderer still names it". tool-reference's Wanderer section and its Referenced deletes section already cover wanderers (added in e001). Only the world-manager templates lag, and plan step 4 fixes them.
(d) The cleanup step scopes `git restore` to paths outside the sourcebook. The travel and quests are never restored. The skill and guide say that `git merge --abort` is deliberately not pre-approved and will prompt; that is acceptable because a conflict stops the run and goes to the developer anyway.

### Message - 2026-12-21T04:19:50Z - John Hoff

Execution complete; verification passed.

Implemented:
- `SKILL_NAMES` includes `wanderer`.
- New skill templates `templates/skills/{claude,codex}/wanderer/` (`SKILL.md` plus `__init__.py`).
- New doc `templates/docs/wanderer-guide.md`, registered in `core/docs.py`.
- Doc registry: `workflow.md` gains a routing entry; the tool-reference registered-docs list and the `cli/docs.py` and `mcp/docs.py` docstrings name the new doc.
- Phase guides: an identical `wanderer` skill bullet with a pointer to the guide, placed after the campaign-manager bullet in both guides.
- `region_delete` wording fixed in both world-manager templates.
- Other docs: CLAUDE.md, AGENTS.md, README.md, docs/QUICKSTART.md, the migration-guide's 0.4.0-to-0.5.0 note, and CHANGELOG.

How the review notes landed:
- (b) The guide names planning-workflow as the primary home of quest numbering.
- (d) `git restore` is limited to paths outside the sourcebook, and the skill and guide say `git merge --abort` still prompts.

Tests:
- `test_skills`: the deploy paths, the callable-name regex (now `wanderer`/`travel`) and the `wanderer` to `wanderer-guide` doc mapping are updated.
- New tests cover the guardrail phrases (both flavors), the narrowed `allowed-tools`, the guide's ownership and the phase-guide pointers, and the bootstrap-exception phrase table.
- `test_bootstrap` and `test_docs` also include the new skill and doc.

Context edits (developer-approved): the `skills-authored-only-in-templates` lore template path list; the `workflow-doc-source-of-truth` lore (new `wanderer-guide` role bullet, a skill-procedure clause and the summary); the world body (Wanderer bullet, Skills paragraph). Region body unchanged, since it lists no skills.

Verification:
- `uv run pytest -q`: 2033 passed. Only the two known phase-guide size warnings remain (development-workflow 40,332, planning-workflow 43,232; b021 scope).
- `ruff check` and `ruff format --check` are clean.
- `cac docs get wanderer-guide` returns the full guide (exit 0).
- A diff of the two flavors, ignoring the tool-name prefix, differs only in the `allowed-tools` line, the pre-approval paragraph and the Codex session setup step.

Not verified here: an end-to-end run, which b017 covers. Deployment into this repo is developer-run.

### Completed - 2026-12-21T04:21:38Z - John Hoff

Verification passed: pytest 2033 passed (only the known phase-guide size warnings, b021 scope), ruff clean, `cac docs get wanderer-guide` OK, and the two skill flavors differ only where intended. Shipped the wanderer skill (both flavors) and the wanderer-guide doc, with registry, guide pointers and docs updated, plus developer-approved lore and world edits. Developer confirmed completion. Deployment via `cac bootstrap init` is developer-run.
