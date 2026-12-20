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
updated_on: '2026-12-20T18:28:21Z'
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

## Carried from c013 (worktree support)

c013 documented only worktree *creation* (Branching Guide, "Create a worktree"). This goal owns what happens after creation:
- **Branch model:** a long-running wanderer branch cut from the merge target. The wanderer never switches branches, pulls from the merge target as needed, and opens PRs into it. Quests arriving through those PRs are triaged on the planning branch after the usual synchronization.
- **Commit responsibility and reduced-approval operation** belong to the wanderer feature only and never relax the main campaign workflow.
- **Creation** reuses the documented procedure, including the narrow fresh-worktree bootstrap exception.

## Carried from c014 (quest record type)

- **Run log** (ruling c014-e000-quest-run-details): b016 owns the run log, one per run, shared by every quest the run offers; quests never embed or duplicate it. This goal defines the log's storage and how a quest's free-text `run_log` reference resolves to it, and may later validate a quest's `wanderer` and `run_log` fields. The log should not be needed to fulfil a quest, but may be needed to answer questions about it.
- **Capture procedure** (ruling c014-e003-quests-captured-by-wanderers-only): only wanderers capture quests; no current skill does. This goal defines the wanderer capture procedure, including quest number allocation on the wanderer's branch (numeric max+1 over the archive-inclusive inventory; collisions are renumbered on planning, open or dismissed only) and setting `wanderer` and `run_commit` (the commit the run started from).

## Success conditions

- Core record type with MCP/CLI parity: name/summary/body instructions, declared write scope (none / sourcebook-only / specific paths), enabled flag, optionally related regions and lore so applicable lore governs a wanderer's work. Search type and archival as appropriate.
- Run log storage defined, with quests' `run_log` resolving to it.
- A wanderer skill in Claude and Codex template flavors covering worktree setup, running, recording quests (with run details), commit, push and PR, with explicit guardrails for what autonomy is allowed versus what still needs developer approval.
- Integration guidance for a wanderer's sourcebook changes landing alongside an open campaign on another branch (collision checks, renumbering on planning).
- Packaged docs updated (planning/development workflow, tool-reference, branching-guide). Tests and ruff clean.

## Open questions

- Numbered or unnumbered names, and short references.
- How write-scope limits are enforced: lore/skill convention, declarative permissions or a hook. The developer generally prefers declarative permissions over hooks.
- How "invoking a skill does not authorize push/publish" is reconciled with autonomous push-to-PR: a standing authorization recorded on the wanderer, or per-run developer approval?
- Re-bootstrap of a long-lived wanderer worktree is outside the current exception (fresh worktree, current session). Does it stay developer-run, or does this goal deliberately extend the exception (a lore change)?
- Rumor r016 (E2E test-maintenance wanderer) is a candidate second wanderer and a test case for the declared write-scope model.
