---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:46:17Z'
depends_on:
- e002-quest-interfaces
kind: scripted
name: e003-quest-skills-and-docs
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T17:02:04Z'
---

## Requirements

Teach the skills about quests and update every procedural document that quests make incomplete. This completes boss b015-quest-record-type. e001 shipped the quest record and its semantics; e002 shipped the `quest_*` MCP tools, the `cac quest` commands and their tool-reference contracts. This encounter covers skill procedure and its documentation.

Governing rulings:
- `c014-e000-quest-numbering-like-rumors`: quests renumber on planning, open or dismissed only.
- `c014-e000-quests-not-in-prime`.
- `c014-e000-quest-run-details`.
- `c014-e001-phase-guide-cap-release-gate`: write in full, tighten no existing wording.
- `c014-e003-quests-captured-by-wanderers-only` and `c014-e003-quest-triage-in-planning-step-3`: the two procedure decisions below, confirmed by the developer.

Procedure decisions:
- **Who captures quests** (`c014-e003-quests-captured-by-wanderers-only`). Quests are offered by wanderers. The wanderer record type and skill don't exist yet (b016, which depends on b015), so no existing skill captures quests as routine procedure. Campaign and planning discoveries stay rumors. The skills say this, and b016 will add wanderer capture procedure. The `quest_create` / `cac quest create` surface already exists for a future wanderer.
- **Who triages quests** (`c014-e003-quest-triage-in-planning-step-3`). world-planner, on the planning branch, in the same confirmed planning session and with the same approval rule as rumors. Planning-session step 3 becomes "Triage every open rumor and quest", with no new step and no change to step order or per-step approval. Quest triage uses the same moves as rumors:
  - renumber collisions first (open or dismissed only; promoted numbers are settled);
  - promote to a developer-selected new or existing unassigned boss, or dismiss with a reason;
  - reopen to undo either;
  - archive resolved quests, including promoted quests whose bosses are done.
  
  Quests are read with `quest_get`, which shows the run details, and searched with `index_search(object_type="quest")`. A quest's run log, referenced by `run_log`, may be consulted to answer questions but is not required to act on it.

Changes:
1. **world-planner skill templates** (`templates/skills/claude/world_planner/SKILL.md` and `templates/skills/codex/world_planner/SKILL.md`):
   - the description names quest triage alongside rumors;
   - planning-session step 3 covers rumors and quests;
   - the "Rumors, archival, and handoff" section gains quest triage paragraphs. Each tool is named as `mcp__crypts-and-commits__quest_*` in the Claude flavor and bare `quest_*` in the Codex flavor, with `cac quest ...` CLI fallbacks;
   - the campaign-archive sentence says released bosses, rumors and quests do not move;
   - if the section title names its record types, it is updated.
   
   Both flavors stay functionally equivalent.
2. **campaign-manager skill templates** (both flavors): one short statement next to rumor capture. Campaign discoveries are captured as rumors, never as quests. Quests come from wanderers and are triaged by world-planner. Also add quests to "goals and rumors stay untouched" in the archival sentence, and name integrated rumor and quest triage among world-planner's responsibilities in the ownership line.
3. **world-manager skill templates:** no change. They own only static context.
4. **Phase guides** (`workflow-doc-source-of-truth`). In `planning-workflow.md` (primary for triage and planning procedure):
   - the opening scope line (integrated rumor, quest and ruling triage);
   - the `planning_branch` settings-table row;
   - the world-planner ownership bullet (triaging integrated rumors and quests);
   - the "Any skill captures rumors" sentence, plus that quests come from wanderers;
   - planning-session step 3;
   - the Planning handoff section: add a paragraph on triaging integrated open quests with the moves above, and add quests to "released history and rumors stay where they are".
   
   In `development-workflow.md`, mirror the same statements wherever its copies exist: the ownership bullets and the planning-handoff pointer sentence ("integrated rumor/ruling triage"). In `workflow.md`, the routing line ("integrated rumor, quest and ruling triage").
5. **Supporting guides.**
   - `branching-guide.md`: add quests to the planning branch row and the integration-review sentence. Add a quest paragraph beside the rumor branch-collision paragraph: quests may be captured on any branch, so numbers can collide, and collisions are fixed on planning with `quest_renumber` / `cac quest renumber`, open or dismissed only. Add quest triage beside the rumor triage step in the worked example.
   - `migration-guide.md`: add quests to the numbering row and to the skill-routing row and quote that name rumor triage. Quests need no migration step, and the guide says so only if it already lists additive record types.
6. **Docs registry summaries** (`core/docs.py`): the `planning-workflow` summary names integrated rumor, quest and ruling triage, and any other summary naming rumor triage is updated the same way.
7. **Tests:**
   - `tests/core/test_skills.py::test_packaged_skill_metadata_and_callable_examples_match_interfaces` adds `quest` to its domain regex, so `quest_*(` calls in templates are checked against the registered MCP tools.
   - A test asserts both world-planner flavors reference quest triage (`quest_list`, `quest_promote`, `quest_dismiss`, `quest_renumber`, `quest_archive`), and that both campaign-manager flavors never instruct `quest_create`.
8. **Repository instructions** (`CLAUDE.md`; `AGENTS.md` defers to it): add quests to the domain-model list, with a `quests/<name>.md` bullet mirroring the rumor bullet and run details, and to the numbered-names and short-reference sentence (`qNNN`). Add quests to the world-planner skill bullet and the `core/` module list (`quest.py`, and `quest.py` in `mcp/`). This file is not a packaged doc or skill. It is updated because it describes the domain model to every coding session.
9. **Not changed:**
   - deployed skill copies under `.claude/skills/` and `.agents/skills/`. They are artifacts; the developer redeploys with `cac bootstrap init`;
   - the world summary record. It is sourcebook context, changed only with developer approval through `world_set_body`, so it is left for the next planning session (e001 review note 2);
   - prime, and the core, CLI and MCP code.

## Rationale

`skills-authored-only-in-templates` makes the packaged templates the only place skill text changes, and `workflow-doc-source-of-truth` requires a skill procedure change to land with its owning phase-guide text and mirrors in the same change. The quest record and tools exist, but no skill triages quests yet, so planning would silently skip them. Folding quest triage into step 3 keeps the reviewed planning-session procedure intact (per-step approval, fixed order) and reuses moves world-planner already performs for rumors.

Keeping campaign capture as rumors preserves the narrative distinction the developer chose: the GM logs rumors during campaigns, wanderers offer quests. It also avoids inventing capture procedure that belongs to b016. The developer confirmed both decisions as rulings.

The e001 review asked e003 to carry the branching-guide and migration-guide numbering text. CLAUDE.md would otherwise describe a domain model without quests to every session.

## Plan

1. **Skill templates.** Edit both world-planner flavors (requirement 1) and both campaign-manager flavors (requirement 2). Copy each rumor sentence's structure for quests rather than rewording rumor text. Keep each Claude/Codex pair equivalent apart from tool-name prefixes.
2. **Phase guides and supporting guides.** Edit `planning-workflow.md` (primary), then mirror into `development-workflow.md`, then `workflow.md`, `branching-guide.md` and `migration-guide.md` (requirements 4 and 5). Add to existing statements; do not reword unrelated text. Record the resulting phase-guide character counts in an encounter message.
3. **Registry.** Update the `core/docs.py` summaries (requirement 6).
4. **Tests.** Extend `tests/core/test_skills.py` (requirement 7).
5. **CLAUDE.md.** Make the requirement 8 edits.
6. **Checks.** From the repository root, run `uv run pytest -q`, `uv run ruff check .` and `uv run ruff format .`, and fix failures at their cause. Phase-guide size warnings are expected per the ruling. Then grep the packaged templates and docs for remaining "rumor" lists in procedure text that should now include quests, and record the result.

## Verification

- `uv run pytest -q` passes with no new skips, including the extended skill-interface test and the new quest-triage test. The only warnings are phase-guide size warnings under `c014-e001-phase-guide-cap-release-gate`.
- `uv run ruff check .` reports zero errors, and `uv run ruff format .` produces no diff.
- Both world-planner templates describe quest triage in planning-session step 3 and in their triage section, with valid tool names and CLI fallbacks. Both campaign-manager templates say campaign discoveries are rumors and quests come from wanderers.
- `planning-workflow.md`, `development-workflow.md`, `workflow.md`, `branching-guide.md`, `migration-guide.md`, the docs registry summaries and `CLAUDE.md` mention quests consistently wherever they list rumor triage, numbering or renumbering. `git diff` shows only additions or the minimal edits needed to add quests.
- No deployed skill copy, world record, prime, core, CLI or MCP code changes. The developer redeploys skills with `cac bootstrap init` after integration.

## Log

### Review - 2026-12-20T16:50:24Z - John Hoff

Independent review: PASS-WITH-NOTES. e003 is consistent with all applicable lore.
- skills-authored-only-in-templates: skill changes are made only in the packaged Claude/Codex templates, deployed copies are untouched, and the developer redeploys with cac bootstrap init.
- workflow-doc-source-of-truth: the quest-triage procedure lands in its primary home, planning-workflow.md, in the same change as its mirrors in development-workflow.md, workflow.md, branching-guide.md, migration-guide.md and the docs.py summaries. tool-reference.md is left alone with justification, since e002 owns the contracts. The phase-guide cap behavior follows the recorded ruling c014-e001-phase-guide-cap-release-gate, which supersedes the lore's hard-cap wording until planning canonizes it.
- clean-tests-and-lint: the test and ruff gates are fully stated.
- cli-mcp-parity and console-best-practices: not engaged, since there are no code changes. The extended skill-interface regex adds a useful drift guard.

Notes:
(1) The crypts-and-commits region body's core-module list will lack quest.py. Defer it to planning with the world summary.
(2) Word the campaign-manager quest sentence so it never names quest_create, so the new negative test stays meaningful.
(3) Record the step-6 rumor-list grep result in an encounter message.

Recommendation: PROCEED. Every applicable lore item is honored and the apparent cap-wording conflict is covered by a cited, recorded ruling; the notes are follow-ups or wording cautions, not draft defects.

### Message - 2026-12-20T17:00:29Z - John Hoff

Execution notes:
1. Skill templates (both flavors):
   - world-planner: the description names wanderer-quest triage; step 3 is "Triage every open rumor and quest"; the section is renamed "Rumors, quests, archival, and handoff" (and the step reference updated); quest capture and triage paragraphs name every quest tool with its CLI fallback; the campaign-archive sentence includes quests.
   - campaign-manager: the ownership line, the archival sentence, and "Campaign discoveries are always captured as rumors, never as quests". Per review note 2, the sentence does not name quest_create.
2. Guides:
   - planning-workflow (primary): scope line, planning_branch row, world-planner ownership bullet, capture bullet (quests only from wanderers), step 3, and a Planning handoff quest-triage paragraph.
   - development-workflow mirrors the ownership and capture bullets and the handoff pointer.
   - workflow.md routing line.
   - branching-guide: planning row, synchronization sentence, ownership sentence, a quest collision and renumber paragraph, the renumbering-operations sentence, a quest triage step in the worked example, and quests in the campaign-archive sentence.
   - migration-guide: routing row, numbering row, quoted guidance, and an additive-quests paragraph matching the existing rulings paragraph.
   - core/docs.py planning-workflow summary.
3. Sizes: planning-workflow.md is 42,351 characters (the size warning continues under the ruling) and development-workflow.md is 38,454. No existing wording was tightened; every removed line is a statement extended to include quests.
4. Tests: the skill-interface regex now includes quest, and a new test (both flavors) checks world-planner quest triage and that campaign-manager never names quest_create.
5. CLAUDE.md: tool and command lists, core/ and mcp/ module lists, references.py short refs, a quests/<name>.md domain-model bullet, numbered names and qNNN, world-planner usage and skill bullets.
6. Step-6 search (review note 3): searching the templates and docs for rumor lists without quests found two needing quests (the branching-guide campaign-archive sentence, and the missing migration-guide additive paragraph), both fixed. The rest are correct as written: the execution-branch row (campaigns capture rumors, not quests), the rulings-migration list of existing records, and rumor-specific contract text.
7. Rumor r021-main-thread-review-recommendation was captured at the developer's request (campaign-manager should give the main thread's own recommendation after every review). It is out of this encounter's scope.
8. Checks: `uv run pytest -q` reports 1940 passed with 1 warning (the planning-workflow size gate); ruff check is clean; ruff format reports 441 files already formatted. No deployed skill copy, world or region record, or code changed.

### Completed - 2026-12-20T17:02:04Z - John Hoff

Verified and confirmed by the developer: quest triage in both world-planner flavors, the campaign-manager rumor-not-quest rule, guide and registry updates, CLAUDE.md, and the skill tests. pytest reports 1940 passed with 1 expected gate warning; ruff is clean.
