---
archived: false
boss: b022-documentation-consistency-wanderer
created_by: John Hoff
created_on: '2026-12-21T05:18:37Z'
history:
- action: promote
  by: John Hoff
  message: Planning approved this as the proposed read-only first wanderer workload,
    scoped to the packaged phase guides, Wanderer Guide, and skill templates.
  'on': '2026-12-21T05:38:38Z'
name: r022-documentation-consistency-wanderer
origin: Developer (GM), c016 close-out, 2026-12-21, after a Codex dry-run attempt
  of the new wanderer flow was pushed back on; proposed as a smaller first wanderer
  than mutation testing
resolution: Planning approved this as the proposed read-only first wanderer workload,
  scoped to the packaged phase guides, Wanderer Guide, and skill templates.
status: promoted
summary: 'A small, read-only first wanderer: it checks documentation consistency within
  the crypts-and-commits region (packaged guides, skill templates and their mirrors,
  tool reference vs. actual tools, CLAUDE.md/README/CHANGELOG) and offers each inconsistency
  as a quest. No code changes persist. A quicker, lower-risk first real wanderer run
  than mutation testing (r015/b017).'
updated_by: John Hoff
updated_on: '2026-12-21T05:38:38Z'
---

## Idea

A **documentation consistency wanderer** as the first real wanderer. It checks that the documentation within the `crypts-and-commits` region agrees with itself and with the code, and offers each inconsistency as a quest. It never fixes anything.

## Why first

- Quick and easy to define and run, so it exercises the whole c016 flow end to end (definition, worktree setup, travel log, duplicate check, quest capture, cleanup, one pull request, merge commit) with very little workload risk.
- It is read-only: Changes Allowed can say that nothing persists, so a run's pull request carries only its travel and quests.
- It needs no tooling beyond reading files and the CAC tools, so its definition can be created in a planning session rather than in a campaign encounter (ruling c016-e004-wanderer-definitions-change-in-planning-or-encounters).
- Mutation testing (r015, the planned b017) needs a mutation runner and temporary code changes, which makes it a heavier first run. It can come second.

## Possible shape

- **Region:** `crypts-and-commits`.
- **Purpose:** keep the packaged docs, skill templates and repository docs consistent, so agents relying on them are not misled.
- **Process (candidates):**
  - shared rules that must be identical in both phase guides;
  - the wanderer guide against both wanderer skill flavors;
  - Claude and Codex skill flavors against each other;
  - `tool-reference.md` against the registered MCP tools and `cac` commands;
  - CLAUDE.md, AGENTS.md, README, QUICKSTART and CHANGELOG against the guides;
  - lore that names files or sections that no longer exist.
- **Changes Allowed:** none persist.
- **Tools and Techniques Allowed:** reading files, the CAC read and search tools, and `uv run pytest` on the doc and skill tests if useful.
- **Outcome:** one quest per distinct inconsistency, naming both sides, quoting the conflicting text and suggesting which side is the primary home (per `workflow-doc-source-of-truth`).

## Things planning should consider

- Overlap with the existing drift tests (`tests/core/test_skills.py`, `tests/core/test_docs.py`). The wanderer should look for what those tests don't pin, and could suggest new pins as quests.
- How narrow the first run should be, so its quests stay reviewable.
- Whether this replaces b017 as the next goal or just goes ahead of it.

## Depends on

The wanderer record type, travels and the wanderer skill (c016 / b016), integrated into main.
