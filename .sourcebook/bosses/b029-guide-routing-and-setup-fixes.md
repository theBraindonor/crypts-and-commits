---
archived: false
campaign: c024-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-22T21:50:38Z'
depends_on: []
name: b029-guide-routing-and-setup-fixes
status: vanquished
summary: 'Fix four documentation gaps found by the documentation-consistency wanderer
  (q020-q022, q028): route to the Wanderer Guide, stop wanderer setup when the new
  worktree lacks the definition, replace two misleading "above" pointers, and correct
  the cause of quest number collisions. Also have a run list its side observations
  in its report and pull request (r034). Changes packaged guides and skill templates,
  so the developer redeploys the skills afterwards.'
updated_by: John Hoff
updated_on: '2026-12-23T02:39:15Z'
---

# b029 Guide routing and setup fixes

## Goal

Fix the four documentation gaps that the two documentation-consistency runs of 2026-12-22 reported, in every guide and skill template that carries the text. In the same wanderer guidance, have a run show the developer the useful observations it may not offer as quests (r034).

## Rationale

The setup gap matters most. Wanderer definitions are created on a planning or campaign branch, but a wanderer's worktree is cut from the merge target. If setup starts before the definition is integrated, it finishes without a warning and the first run stops because the wanderer is missing. The other gaps are small: two send a reader to the wrong place or leave out the right one, and one gives the wrong cause for quest number collisions.

Side observations have a different problem: a run logs them only in its travel, which planning does not triage. r032 was a real test gap that planning found only by reading the travel.

## Scope

All paths are under `packages/crypts-and-commits/src/cac/core/templates/`.

- **q020, routing:** add the Wanderer Guide to step 4 ("Go deeper") of the disclosure ladder in `docs/planning-workflow.md`, `docs/development-workflow.md` and both world-manager templates.
- **q021, setup:** in `docs/wanderer-guide.md` and both wanderer templates, setup confirms that the new worktree has the wanderer's definition, and stops with an explanation if it does not. The setup step that mentions enabling also says that enabling reaches the worktree only after integration and the next synchronization.
- **q022, pointers:** in `docs/planning-workflow.md`, replace "locks above" (Roadmap adoption) and "gates above" (Ownership) with the names of the sections or rules they mean. The "gates above" sentence is shared with `docs/development-workflow.md`, so both copies stay identical.
- **q028, collisions:** say that a wanderer's quest numbers can collide with another wanderer branch's quests or with numbers that planning assigned while renumbering, and are renumbered on planning either way. This changes "Collision checks" in `docs/planning-workflow.md` and its identical copy in `docs/development-workflow.md`, "Alongside an open campaign" in `docs/wanderer-guide.md`, the matching sentence in `docs/branching-guide.md`, and the incomplete sentence in both wanderer templates. `_COLLISION_RULE` in `tests/core/test_skills.py` changes with the text.
- **r034, side observations:** in the publish and report steps of `docs/wanderer-guide.md` and both wanderer templates, a run lists any useful observation that falls outside its definition, in the pull request text and in its final report. The travel still logs it. The developer decides whether it becomes a rumor.

Out of scope: any change to `cac` commands or MCP tools, any change to what a wanderer may offer as a quest, and other edits to the guides.

## Decisions (planning 2026-12-22)

- **Setup check:** run `cac wanderer get NAME` from the new worktree's root, after its environment is installed and before `cac bootstrap init`. The CLI is needed because the session's MCP server belongs to the main checkout. Reading the record through Git was rejected, because `.sourcebook` is reached only through MCP or the CLI. Accepted cost: the worktree already exists when the check fails.
- **Order:** this goal no longer depends on b025. It waited so that the second documentation-consistency run could rediscover these gaps; travel `documentation-consistency-20261222T224708Z` did so.
- **Side observations join this goal:** r034 edits the same guide and templates, so one redeployment covers both. Two examples from one wanderer are thin evidence, so it stays a wording change, not a new mechanism. Quests stay strict: a side observation must not become a weak quest.

## Notes for encounter design

- Both phase guides have about 500 characters left in their 40,000-character budget, so the new wording must be short.
- Decide what setup tells the developer to do with the worktree when the check fails.

## Success conditions

- All four findings are fixed in every file listed, with the Claude and Codex templates still equivalent.
- The Wanderer Guide and both wanderer templates tell a run to list side observations in its pull request and final report.
- Tests check the routing list, the setup check, the collision rule and the side-observation instruction, so none can be dropped unnoticed.
- The phase guides stay within their size budget.
- `uv run pytest -q` passes and ruff is clean.
- The developer redeploys the skills into this repository, and the deployed copies match the templates.

## Open questions

None at goal level.
