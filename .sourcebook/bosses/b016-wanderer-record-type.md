---
archived: false
created_by: John Hoff
created_on: '2026-12-19T22:36:30Z'
depends_on:
- b014-git-worktree-support
- b015-quest-record-type
name: b016-wanderer-record-type
status: proposed
summary: 'Add a wanderer sourcebook record type and skill: a defined, tightly scoped
  workload the assistant runs with much more autonomy in its own git worktree while
  the main checkout works a campaign, producing quests (not code changes by default)
  and ending in a pushed PR of sourcebook changes; some wanderers get limited, declared
  write scopes.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:39Z'
---

## Goal

A new **wanderer** record type, defined much like a region, with its own MCP/CLI-managed records. A wanderer describes a tightly scoped workload that the assistant runs with much more autonomy than campaign work, inside a git worktree, while the main checkout is busy with an active campaign. Source: r013.

## Intent

- **Tightly scoped:** by default a wanderer produces findings, not source-control changes to code.
- **Findings become quests** (b015), not rumors.
- **Mostly autonomous:** from the developer sending a wanderer out to a pushed PR carrying its sourcebook changes, with no developer steps in between.
- Some wanderers get **limited code-modification rights** bounded by their definition (e.g. test paths only).

## Prerequisites

- b014 (git worktree support).
- b015 (quest record type).

## Success conditions

- Core record type with MCP/CLI parity: name/summary/body instructions, declared write scope (none / sourcebook-only / specific paths), enabled flag, optionally related regions and lore so applicable lore governs a wanderer's work. Search type and archival as appropriate.
- A wanderer skill in Claude and Codex template flavors covering worktree setup, running, recording quests, commit, push and PR, with explicit guardrails for what autonomy is allowed versus what still needs developer approval.
- Integration guidance for a wanderer's sourcebook changes landing alongside an open campaign on another branch (collision checks, renumbering on planning).
- Packaged docs updated (planning/development workflow, tool-reference, branching-guide). Tests and ruff clean.

## Open questions

- Numbered or unnumbered names, and short references.
- How write-scope limits are enforced: lore/skill convention, declarative permissions or a hook. The developer generally prefers declarative permissions over hooks.
- How "invoking a skill does not authorize push/publish" is reconciled with autonomous push-to-PR: a standing authorization recorded on the wanderer, or per-run developer approval?
