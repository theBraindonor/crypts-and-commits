---
archived: false
created_by: John Hoff
created_on: '2026-12-22T21:50:38Z'
depends_on: []
name: b029-guide-routing-and-setup-fixes
status: available
summary: 'Fix four documentation gaps found by the documentation-consistency wanderer
  (q020-q022, q028): route to the Wanderer Guide in the "Go deeper" lists, make wanderer
  setup stop when the new worktree lacks the wanderer''s definition, replace two misleading
  "above" pointers in the Planning Workflow, and correct the stated cause of quest
  number collisions. Changes packaged guides and skill templates, so the developer
  redeploys the skills afterwards.'
updated_by: John Hoff
updated_on: '2026-12-22T23:44:38Z'
---

# b029 Guide routing and setup fixes

## Goal

Fix the four documentation gaps that the two documentation-consistency runs of 2026-12-22 reported, in every guide and skill template that carries the text.

## Rationale

The setup gap matters most. Wanderer definitions are created on a planning or campaign branch, but a wanderer's worktree is cut from the merge target. If setup starts before the definition is integrated, it finishes without a warning and the first run stops because the wanderer is missing. The other gaps are small: two send a reader to the wrong place or leave out the right one, and one gives the wrong cause for quest number collisions.

## Scope

All paths are under `packages/crypts-and-commits/src/cac/core/templates/`.

- **q020, routing:** add the Wanderer Guide to step 4 ("Go deeper") of the disclosure ladder in `docs/planning-workflow.md`, `docs/development-workflow.md` and both world-manager templates.
- **q021, setup:** in `docs/wanderer-guide.md` and both wanderer templates, setup confirms that the new worktree has the wanderer's definition, and stops with an explanation if it does not. The setup step that mentions enabling also says that enabling reaches the worktree only after integration and the next synchronization.
- **q022, pointers:** in `docs/planning-workflow.md`, replace "locks above" (Roadmap adoption) and "gates above" (Ownership) with the names of the sections or rules they mean. The "gates above" sentence is shared with `docs/development-workflow.md`, so both copies stay identical.
- **q028, collisions:** say that a wanderer's quest numbers can collide with another wanderer branch's quests or with numbers that planning assigned while renumbering, and are renumbered on planning either way. This changes "Collision checks" in `docs/planning-workflow.md` and its identical copy in `docs/development-workflow.md`, "Alongside an open campaign" in `docs/wanderer-guide.md`, the matching sentence in `docs/branching-guide.md`, and the incomplete sentence in both wanderer templates. `_COLLISION_RULE` in `tests/core/test_skills.py` changes with the text.

Out of scope: any change to `cac` commands or MCP tools, and other edits to the guides.

## Decisions (planning 2026-12-22)

- **Setup check:** run `cac wanderer get NAME` from the new worktree's root, after its environment is installed and before `cac bootstrap init`. The CLI is needed because the session's MCP server belongs to the main checkout. Reading the record through Git was rejected, because `.sourcebook` is reached only through MCP or the CLI. Accepted cost: the worktree already exists when the check fails.
- **Order:** this goal no longer depends on b025. It waited so that the second documentation-consistency run could rediscover these gaps; travel `documentation-consistency-20261222T224708Z` did so.

## Notes for encounter design

- Both phase guides have about 500 characters left in their 40,000-character budget, so the new wording must be short.
- Decide what setup tells the developer to do with the worktree when the check fails.

## Success conditions

- All four findings are fixed in every file listed, with the Claude and Codex templates still equivalent.
- Tests check the routing list, the setup check and the collision rule, so none can be dropped unnoticed.
- The phase guides stay within their size budget.
- `uv run pytest -q` passes and ruff is clean.
- The developer redeploys the skills into this repository, and the deployed copies match the templates.

## Open questions

None at goal level.
