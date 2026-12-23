---
archived: false
bosses:
- b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-23T02:22:14Z'
name: c024-guide-routing-and-setup-fixes
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T02:39:15Z'
---

# c024 Guide routing and setup fixes

## Objective

Complete b029: fix the four documentation gaps from q020-q022 and q028, and have a wanderer run show the developer its side observations (r034). Finishing this clears the way for the 0.5.0 release, r033 and b032.

## Tactics

One scripted encounter covers all five changes, because they edit the same guides and templates and need one redeployment.

1. **Setup check (q021), first because it matters most.** In the Wanderer Guide and both wanderer templates, setup runs `cac wanderer get NAME` from the new worktree's root, after its environment is installed and before `cac bootstrap init`, and stops with an explanation if the definition is missing. Say when enabling reaches the worktree.
2. **Side observations (r034).** In the same three files, the publish and report steps list useful observations that fall outside the definition. What may become a quest does not change.
3. **Collision rule (q028).** Correct the cause of quest number collisions in both phase guides, the Wanderer Guide, the Branching Guide and both wanderer templates, together with `_COLLISION_RULE` in the tests.
4. **Routing and pointers (q020, q022).** Add the Wanderer Guide to the "Go deeper" step in both phase guides and both world-manager templates, and name the sections or rules that "locks above" and "gates above" refer to.
5. **Tests.** Check the routing list, the setup check, the collision rule and the side-observation instruction, so none can be dropped unnoticed.

Changes to skills are made only in the packaged templates. The developer redeploys the copies with `cac bootstrap init` before the encounter closes.

## Settle in encounter design

- What setup tells the developer to do with the new worktree when the check fails.
- The exact phase-guide wording. Each guide has about 500 characters left in its 40,000-character budget (planning 39,520, development 39,454), and text shared by both must stay identical.

## Out of scope

- Changes to `cac` commands or MCP tools.
- What a wanderer may offer as a quest, and the wanderer definitions themselves.
- Wanderer memory (b032), the test gaps (b030, b031) and cutting the 0.5.0 release.
- Other edits to the guides.

## Success conditions

- All four findings are fixed in every file that b029 lists, and the Claude and Codex templates stay equivalent.
- The Wanderer Guide and both wanderer templates tell a run to list side observations in its pull request and final report.
- Tests fail if the routing entry, setup check, collision rule or side-observation instruction is removed.
- Both phase guides pass the budget test with `CAC_RELEASE_GATE=1`.
- `uv run pytest -q` passes and ruff is clean.
- The deployed skill copies match the templates after the developer redeploys them.

## Log

### Completed - 2026-12-23T02:39:15Z - John Hoff

b029 is achieved in one completed encounter, e001, covering q020-q022, q028 and r034.

- **Setup check:** wanderer setup confirms that the new worktree has the wanderer's definition before bootstrapping it. If it is missing, setup stops and explains what to do, including when only the local merge target is out of date.
- **Side observations:** a run logs them, lists them in its pull request and includes them in its final report. What it may offer as a quest did not change.
- **Collision rule:** the guides and skills now say that quest numbers can also collide with numbers planning assigned while renumbering. The unreleased changelog had the same error, which b029 did not list, and was corrected too.
- **Routing and pointers:** the "Go deeper" lists include the Wanderer Guide, and the two misleading pointers name the rules they mean.

Verification: 2186 tests passed and ruff is clean. Removing each new piece of guidance made a test fail in all 20 cases tried. Both phase guides pass the release-gate budget (planning 39,668 characters, development 39,598, limit 40,000), which leaves little room for further additions. The developer redeployed the skills, and the deployed copies match the templates.

Limits: no live wanderer setup or run has used the new guidance yet.

This unblocks b032. r033 still waits for the 0.5.0 release.
