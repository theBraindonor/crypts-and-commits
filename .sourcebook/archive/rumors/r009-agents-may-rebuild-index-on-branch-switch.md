---
archived: true
boss: b010-agents-rebuild-index
created_by: John Hoff
created_on: '2026-12-18T23:34:05Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: developer confirmed reversing the developer-only
    index rebuild rule; guidance goes in each skill''s branch-orientation step and
    the branching docs. Captured as b010.'
  'on': '2026-12-19T22:36:42Z'
name: r009-agents-may-rebuild-index-on-branch-switch
origin: Developer bug report (john.hoff), raised on the bug-report branch while reviewing
  skill instructions.
resolution: 'Planning 2026-12-19: developer confirmed reversing the developer-only
  index rebuild rule; guidance goes in each skill''s branch-orientation step and the
  branching docs. Captured as b010.'
status: promoted
summary: 'Reverse the "developer-only" index rebuild rule: agents may run `cac index
  rebuild` and should be encouraged to after switching branches, since the branch
  may carry sourcebook changes the local index lacks.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:51Z'
---

## Problem

The packaged skills (world-manager, world-planner, campaign-manager) and related guidance say that `cac index rebuild` is developer-only and that the agent must never run it; on a stale or missing index the agent is told to ask the developer to rebuild. This is the wrong default. The index is a derived, content-based artifact (full-text index plus freshness snapshot), and rebuilding it is a drop-and-reindex from `.sourcebook` content. It does not mutate managed records.

Switching branches is the main way the index goes stale. The new branch may contain sourcebook changes (rumors, bosses, encounters, rulings) that the local index does not reflect. The current rules leave the agent either searching stale results or blocked until the developer intervenes.

## Desired behavior

- State explicitly that the agent **is allowed** to run `cac index rebuild`.
- **Encourage** the agent to rebuild the index after it switches branches, and whenever `index_status` reports a stale or missing index, before relying on `index_search`.
- The `index rebuild` command stays CLI-only, with no MCP tool. This rumor does not change that. Agents run it through the `cac` CLI. Whether to expose it over MCP is a separate question and should be a deliberate decision.
- `cac bootstrap init` remains developer-only, unchanged.

## Places likely to need changes (verify during planning)

- Skill templates under `templates/skills/{claude,codex}/{world_manager,world_planner,campaign_manager}/SKILL.md`. Deployed copies are never edited directly, per `skills-authored-only-in-templates`.
- Packaged docs (`templates/docs/`: development-workflow, planning-workflow, tool-reference, migration-guide), kept in sync per `workflow-doc-source-of-truth`.
- `StaleIndexError` in `core/search_index.py`. Its `recovery` text and message currently say "Ask the developer to run cac index rebuild." and need rewording.
- The project `CLAUDE.md` guardrail paragraph, plus the `cli-mcp-parity` region lore and any lore or world text that calls `index rebuild` "permanently developer-only".
- Tests asserting the old stale-index message or the "developer-only" wording.

## Open questions for planning

- Should the branch-switch guidance live in the Git branch-orientation step of each skill, or only in world-manager's disclosure ladder?
- Should `index_status` or `prime_get` surface a hint to rebuild when the index is stale?
