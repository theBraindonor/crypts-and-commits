---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:35:51Z'
depends_on: []
name: b010-agents-rebuild-index
status: vanquished
summary: Let agents run `cac index rebuild`, and have them do so after switching branches
  or whenever index_status reports stale/missing, closing the information-loss gap
  that branch switches cause in search. Reverses the developer-only rule in skills,
  docs, CLAUDE.md, world text, lore and the StaleIndexError recovery text. index rebuild
  stays CLI-only (no MCP tool); bootstrap stays developer-only.
updated_by: John Hoff
updated_on: '2026-12-20T02:03:14Z'
---

## Goal

Agents are allowed, and encouraged, to run `cac index rebuild`. In particular they rebuild after switching branches, and whenever `index_status` reports a stale or missing index, before relying on `index_search`.

## Rationale

The search index is a derived, content-based artifact: rebuilding drops and reindexes it from `.sourcebook` and never mutates managed records. Switching branches is the main way it goes stale, since the new branch can carry sourcebook changes the local index lacks. The original assumption that agents would not need to rebuild periodically turned out to be wrong in practice (developer, planning 2026-12-19). Under the current rule an agent either searches stale results or is blocked until the developer intervenes. Source: r009.

## Decisions (planning 2026-12-19, developer)

- Confirmed: reverse the developer-only rule for `index rebuild`.
- Branch-switch rebuild guidance goes into each skill's branch-orientation step (world-manager, world-planner, campaign-manager, Claude and Codex flavors), and is also mentioned in branching-strategy documentation (`branching-guide`, and the phase guides where they describe branch reconciliation).
- `index rebuild` stays CLI-only; exposing it over MCP is out of scope and would be a separate deliberate decision.
- `cac bootstrap init` stays developer-only.

## Success conditions

- Skill templates (`templates/skills/{claude,codex}/{world_manager,world_planner,campaign_manager}/SKILL.md`) say agents may run `cac index rebuild` and should after a branch switch or a stale/missing report. Deployed copies are not edited.
- `branching-guide.md`, `planning-workflow.md`, `development-workflow.md`, `tool-reference.md` and `migration-guide.md` are consistent with the new rule (`workflow-doc-source-of-truth`).
- `StaleIndexError` message and `recovery` text in `core/search_index.py`, and the `index_status` MCP/CLI descriptions, no longer say to ask the developer; they point at `cac index rebuild`.
- Repo `CLAUDE.md`, the world summary and the `cli-mcp-parity` region lore no longer call `index rebuild` developer-only, while still keeping it off MCP. Lore/world changes use world-manager tools with developer approval of the text.
- Tests asserting the old wording are updated; tests and ruff are clean.

## Open questions

- Should `index_status` or `prime_get` add an explicit hint (e.g. a `recovery` command) when the index is stale, beyond the reworded recovery text?
