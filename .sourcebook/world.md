---
assigned_lore:
- clean-tests-and-lint
mcp_launcher: uv
name: Crypts and Commits
schema_version: '1'
updated_by: John Hoff
updated_on: '2026-12-21T04:52:29Z'
---

# Crypts and Commits

Crypts and Commits ("CAC") is a Coding Assistant Continuity Framework: a way of structuring collaboration between a developer and an AI coding assistant using a tabletop-gaming metaphor. The developer plays Game Master, establishing context, making judgment calls, and retaining final authority over the session; the assistant plays through that context to get work done. The `crypts-and-commits` MCP server (with the `cac` CLI as its fallback) is the tool an assistant uses to record project context and track its own work across sessions, so continuity survives context resets and session boundaries instead of being rebuilt from scratch each time.

This repository is both the framework's implementation and its first user: as `cac` is built out, this project's own `.sourcebook` is driven through the same MCP/CLI surface, ahead of the longer-term goal of using CAC to drive AI-assisted work on other projects.

## Domain model

- **World** (this record) - project-level summary, read first to prime context. Also holds the `merge_target_branch` and `planning_branch` settings used by the branch workflow, and the `mcp_launcher` setting (`uv`, `pdm` or `binary`) that `cac bootstrap init` resolves and stores.
- **Lore** - standards, conventions, and best practices used to review an encounter before work starts. World-assigned lore is global; region-assigned lore only applies within that region.
- **Region** - a documented path within the repository (e.g. frontend vs. backend) that carries its own conventions and lore.
- **Boss** - a project goal captured and refined before any campaign commits to it: `proposed` -> `available` -> `vanquished` (only by completing its campaign), or `withdrawn`; with graph-validated `depends_on` prerequisites, optional roadmap provenance, and archival.
- **Campaign** - a long-running initiative, analogous to a Jira Epic, expected to span many encounters. Selects zero, one or many bosses while `draft`; `draft` -> `open` <-> `paused` -> `completed` / `abandoned`, at most one open per checkout, and reactivation of a completed campaign for pre-merge review fixes.
- **Rumor** - a standalone backlog note ("we think X should be done") from anywhere, captured on any branch with a summary and free-text origin: `open` -> `promoted` (linked, on the rumor only, to an unassigned boss) or `dismissed`, with reopen and archival but no delete. Triaged on the planning branch, where number collisions are renumbered.
- **Quest** - a backlog finding offered by a wanderer (an autonomous, tightly scoped workload run outside a campaign) and captured only by wanderers, with a summary, free-text origin, evidence body and optional run details (`wanderer`, `run_commit`, `run_log`): `open` -> `promoted` (linked, on the quest only, to an unassigned boss) or `dismissed`, with reopen and archival but no delete. Triaged on the planning branch alongside rumors; not part of prime.
- **Ruling** - an ADR-style record of a decision the developer (Game Master) confirmed during an open campaign, named `cNNN-eNNN-slug` for its campaign and encounter (`e000` for campaign-level), with a summary, free-text origin and body: `recorded` -> `canonized` (narrative of the lore, region or world changes made) or `noted` (narrative of why none are needed), with reopen and archival independent of campaigns but no delete. Prime lists recorded rulings until they are triaged on the planning branch.
- **Wanderer** - a region-like definition of a tightly scoped, mostly autonomous workload, bounded to one or more regions that dictate where it may wander, with an `enabled` flag (new wanderers start disabled). Its body describes Purpose, Process, Changes Allowed, Tools and Techniques Allowed and Outcome. Created, updated and deleted like a region, never archived; a region a wanderer names cannot be deleted. Wanderers offer quests and are set up and run by the `wanderer` skill. Its definition changes through `world-manager` in a planning session or a campaign encounter, never during a run; each run publishes one pull request, merged with a merge commit.
- **Travel** - the append-only run log of one wanderer run, stored directly in the archive. Started for an enabled wanderer at a recorded run commit, named from the wanderer and its UTC start time, and appended to as the run progresses; never updated, deleted or finished. A travel's outcome is the quests whose `run_log` names it.
- **Encounter** - a concrete unit of work within a campaign, `scripted` (Requirements, Rationale, Plan, Verification) or `unscripted` (a record of already-done work), carried through `draft` -> `reviewed` (independent lore review) -> `open` -> `completed`, or `abandoned` from any non-completed status.

Bosses, campaigns, encounters, rumors and quests use numbered names (`b001-...`, `c001-...`, `e001-...`, `r001-...`, `q001-...`), referenceable by short refs (`bNNN`, `cNNN`, `rNNN`, `qNNN`, `cNNN/eNNN`); the skills allocate numbers, core never does.

## Skills and workflow

`world-manager` primes static context and manages wanderer definitions, `world-planner` owns goal planning and rumor, quest and ruling triage, `campaign-manager` owns tactical selection and encounter execution, and `wanderer` sets up and runs wanderers in their own worktrees, without relaxing campaign gates. The recommended branch workflow - planning on the planning branch, goal registration on an assignment branch, execution on the campaign's own branch, integration into the merge target - is skill guidance; endpoints stay branch-agnostic. The registered `planning-workflow` and `development-workflow` docs (`docs_get`) provide phase-specific procedure with synchronized shared rules; `workflow` is a short routing index. `tool-reference` owns exact contracts, `branching-guide` supplies worked Git examples, `migration-guide` covers upgrades and adoption, and `wanderer-guide` owns wanderer procedure.

## Guardrail

`.sourcebook/` content is managed exclusively through the `crypts-and-commits` MCP tools, falling back to the `cac` CLI only when MCP is unavailable - never by reading or editing files under it directly. `cac bootstrap init` is run by the developer only, apart from one narrow exception: the assistant may run it from the root of a fresh linked Git worktree it created in the current session at the developer's request, after environment setup. It never repairs a `.sourcebook` or redeploys edited templates. The assistant runs `cac index rebuild` (CLI only, never exposed over MCP) after switching branches or whenever the index reports stale or missing.
