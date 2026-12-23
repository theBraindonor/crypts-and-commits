---
name: world-manager
description: Manage this project's world summary, lore (standards, conventions, and best practices), regions (documented paths within the repository), and wanderers (tightly scoped autonomous workload definitions) through the crypts-and-commits MCP server, falling back to the cac CLI when the server is unavailable. Use when asked to view or set the project's world summary, create/update/enable/disable a lore entry, assign lore to the world or to a region, create/update a region or its path, create/update/enable/disable/delete a wanderer or its regions, or to gather/prime project context before other work begins.
allowed-tools: Bash(cac *), mcp__crypts-and-commits
---

# World Manager

Owns the project's static world-building context: the world summary, lore, regions, and wanderer definitions. Work exclusively through the `crypts-and-commits` MCP server's tools when they are available for this session — never create, read, edit, move, or delete anything under `.sourcebook/` directly, whether with file tools or shell commands. Fall back to the `cac` CLI only when the MCP server is not connected for this session; the CLI covers the exact same operations (see each tool's "CLI fallback" pointer below).

If a command reports that the project hasn't been bootstrapped (no world file), stop and ask the developer to run `cac bootstrap init` themselves. Never run `cac bootstrap init` on their behalf to fix a missing world — this applies regardless of whether you'd otherwise reach for the MCP server or the CLI, since `bootstrap` is intentionally not exposed over MCP at all. The only agent-run bootstrap is campaign-manager's "Create a worktree" step: a fresh linked worktree you created in the current session at the developer's request, never the primary checkout, scratch, test or temporary directories, a repair, or a redeploy of edited templates.

## World

The world is a single file summarizing the project's goals and purpose. It's the first thing to read when building context for other work.

- `mcp__crypts-and-commits__world_get()` — show the current summary and its frontmatter attributes. CLI fallback: `cac world get --help`.
- `mcp__crypts-and-commits__world_set(key, value)` — set a frontmatter attribute. CLI fallback: `cac world set --help`.
- `mcp__crypts-and-commits__world_set_body(body)` — replace the summary text. CLI fallback: `cac world set-body --help`.

## Lore

A lore entry captures a standard, convention, or best practice to apply when reviewing an encounter's plan. Lore assigned to the world is global and applies to every encounter. Lore assigned to a region only applies to encounters that take place in that region. A lore entry can be assigned to more than one region.

- `mcp__crypts-and-commits__lore_list(cursor)` — list all lore entries by name, paged under the response budget. CLI fallback: `cac lore list --help`.
- `mcp__crypts-and-commits__lore_get(name)` — show a lore entry's frontmatter (`enabled`, `assigned_to_world`, `assigned_regions`, `summary`) and body. CLI fallback: `cac lore get --help`.
- `mcp__crypts-and-commits__lore_create(name, body, summary)` — create a new entry. `summary` (max 500 characters) is required alongside `body`: draft it from the body you just wrote and have the developer approve or edit it before the call, so the summary never drifts from the text it stands in for. CLI fallback: `cac lore create --help`.
- `mcp__crypts-and-commits__lore_update(name, body, summary)` — replace an entry's body. `summary` is required for the same reason. CLI fallback: `cac lore update --help`.
- `mcp__crypts-and-commits__lore_set_summary(name, summary)` — set the routing summary shown by `prime` calls (max 500 characters) without touching the body. CLI fallback: `cac lore set-summary --help`.
- `mcp__crypts-and-commits__lore_delete(name)` — remove an entry; refused while the world or any region still assigns it (the error lists every referrer, so unassign first). CLI fallback: `cac lore delete --help` (the CLI additionally supports a `--yes`/`-y` confirmation skip; the MCP tool always deletes without prompting).
- `mcp__crypts-and-commits__lore_enable(name)` / `mcp__crypts-and-commits__lore_disable(name)` — toggle whether an entry is currently in force. Skip disabled lore when reviewing encounters. CLI fallback: `cac lore enable --help` / `cac lore disable --help`.
- `mcp__crypts-and-commits__lore_assign_world(name)` / `mcp__crypts-and-commits__lore_unassign_world(name)` — make an entry global. CLI fallback: `cac lore assign-world --help` / `cac lore unassign-world --help`.
- `mcp__crypts-and-commits__lore_assign_region(name, region)` / `mcp__crypts-and-commits__lore_unassign_region(name, region)` — scope an entry to a region. CLI fallback: `cac lore assign-region --help` / `cac lore unassign-region --help`.

## Regions

A region documents a path within the repository that needs its own conventions, tech stack, or tooling described — e.g. a "frontend" and a "backend" region in a web app.

- `mcp__crypts-and-commits__region_list(cursor)` — list all regions by name, paged under the response budget. CLI fallback: `cac region list --help`.
- `mcp__crypts-and-commits__region_get(name)` — show a region's frontmatter (`path`, `assigned_lore`, `summary`) and body. CLI fallback: `cac region get --help`.
- `mcp__crypts-and-commits__region_create(name, body, summary, path)` — create a new region. `summary` (max 500 characters) is required alongside `body`, same generate-and-approve rule as lore. `path` isn't validated against the filesystem — regions may be aspirational. CLI fallback: `cac region create --help`.
- `mcp__crypts-and-commits__region_update(name, body, summary)` — replace a region's body. `summary` is required for the same reason. CLI fallback: `cac region update --help`.
- `mcp__crypts-and-commits__region_set_summary(name, summary)` — set the routing summary shown by `prime` calls without touching the body. CLI fallback: `cac region set-summary --help`.
- `mcp__crypts-and-commits__region_set_path(name, path)` — set or change the path a region covers. CLI fallback: `cac region set-path --help`.
- `mcp__crypts-and-commits__region_delete(name)` — remove a region; refused while any lore, unarchived encounter or wanderer still names it (the error lists every referrer, so unassign first). CLI fallback: `cac region delete --help` (the CLI additionally supports a `--yes`/`-y` confirmation skip; the MCP tool always deletes without prompting).

## Wanderers

A wanderer is a region-like definition of a tightly scoped, mostly autonomous workload, bounded to one or more existing regions that dictate where it may wander. Its body follows the template's sections: Purpose, Process, Changes Allowed (stating explicitly which changes persist), Tools and Techniques Allowed and Outcome. Create, change, enable, disable or delete wanderer records only in a developer-confirmed planning session or a campaign encounter, never during a wanderer run, except that a run replaces the wanderer's memory; changes reach a wanderer only once they are integrated into the merge target and its next run synchronizes. Integrate a wanderer's open pull request before changing its record, because that pull request edits the record too; the Wanderer Guide's "Memory conflicts" covers a conflict. Setting up and running wanderers belongs to the `wanderer` skill and `mcp__crypts-and-commits__docs_get("wanderer-guide")` / `cac docs get wanderer-guide`.

- `mcp__crypts-and-commits__wanderer_list(cursor)` — list all wanderers by name, paged under the response budget. CLI fallback: `cac wanderer list --help`.
- `mcp__crypts-and-commits__wanderer_get(name)` — show a wanderer's frontmatter (`enabled`, `regions` and its `memory`, if any), summary and body. CLI fallback: `cac wanderer get --help`.
- `mcp__crypts-and-commits__wanderer_create(name, body, summary, regions)` — create a wanderer; it starts disabled. `summary` (max 500 characters) is required alongside `body`, same generate-and-approve rule as lore, and `regions` must name one or more existing regions. CLI fallback: `cac wanderer create --help`.
- `mcp__crypts-and-commits__wanderer_update(name, body, summary)` — replace a wanderer's body and summary together. CLI fallback: `cac wanderer update --help`.
- `mcp__crypts-and-commits__wanderer_enable(name)` / `mcp__crypts-and-commits__wanderer_disable(name)` — toggle whether runs may start. CLI fallback: `cac wanderer enable --help` / `cac wanderer disable --help`.
- `mcp__crypts-and-commits__wanderer_set_memory(name, memory)` — replace a wanderer's whole memory, the notes a run leaves for the next one (max 1000 characters); blank text clears it. Runs write it themselves; use it here only when the developer asks to correct or clear a memory. CLI fallback: `cac wanderer set-memory --help`.
- `mcp__crypts-and-commits__wanderer_assign_region(name, region)` / `mcp__crypts-and-commits__wanderer_unassign_region(name, region)` — add or remove a region; the link is recorded only on the wanderer, and removing the last region is refused. CLI fallback: `cac wanderer assign-region --help` / `cac wanderer unassign-region --help`.
- `mcp__crypts-and-commits__wanderer_delete(name)` — remove a wanderer. Unguarded, since quests and travels name a wanderer only as text; its travels stay as history. CLI fallback: `cac wanderer delete --help` (the CLI additionally supports a `--yes`/`-y` confirmation skip; the MCP tool always deletes without prompting).

## Prime

`prime` assembles cross-object context server-side, in one call, instead of chaining individual world/lore/region reads by hand:

- `mcp__crypts-and-commits__prime_get()` — the global prime bundle: world (full — frontmatter + body) + world-assigned enabled lore (`name` + `summary` only) + region map (per region: `summary` + `path` + assigned-lore *names*, not their summaries or bodies) + the active campaign's full body plus plural active_boss_names, active_bosses, and active_boss_diagnostics, plus every untriaged ruling as summary-only `recorded_rulings` entries (hydrate with `mcp__crypts-and-commits__ruling_get(name)`) with an exact `recorded_ruling_count` and `ruling_diagnostics` (not its encounter list — that stays a separate, on-demand `mcp__crypts-and-commits__encounter_list` call). CLI fallback: `cac prime get --help`.
- `mcp__crypts-and-commits__prime_applicable_lore(encounter, campaign)` — the exact enabled lore set that applies to a specific encounter (world-assigned lore ∪ lore assigned to that encounter's region(s)), as `name` + `summary` + `ref` entries. `ref` is the lore name — hydrate it with `mcp__crypts-and-commits__lore_get(ref)` when you need the exact rule text, not just its summary. Results are paged under the response budget: the MCP tool returns `items` and `next_cursor` (plus the encounter's `identity`), so call it again with `cursor=next_cursor` until `next_cursor` is null; the CLI fallback pages the same way with `--cursor` — see `cac prime applicable-lore --help`.

Both calls return **summaries**, never lore bodies — summaries are a routing signal (what exists, roughly), not a substitute for the governing text. When a lore entry has no summary yet, the field carries an explicit placeholder saying so; treat that as a prompt to read the body with `mcp__crypts-and-commits__lore_get` rather than assuming there's nothing to know.

**Long bodies.** Every get tool fits its result to the response budget. When a result carries `next_cursor` (with a `notice`), call the same get again with `cursor=next_cursor` (CLI `--cursor`) until it is absent, then join the `body` fields. Never read managed files to get the rest.

## Docs

Docs are read-only, framework-owned reference guides packaged with `cac` itself — not `.sourcebook` content, and not user-editable. They exist so deep procedural or structural detail can be pulled into context on demand instead of being carried in every project's `CLAUDE.md`/`AGENTS.md`.

- `mcp__crypts-and-commits__docs_list(cursor)` — list registered docs by `name` + `summary`, paged under the response budget. CLI fallback: `cac docs list --help`.
- `mcp__crypts-and-commits__docs_get(name)` — show a doc's full body, e.g. `docs_get("planning-workflow")` for static context, goals and triage, `docs_get("development-workflow")` for campaign/encounter procedure, or `docs_get("workflow")` for the short routing index, and `docs_get("tool-reference")` for the Tool Reference (MCP tool and CLI command names, arguments, result shapes, errors, budgets, and cursor continuation). CLI fallback: `cac docs get --help`.

## Sourcebook schema version

For library/workflow adoption, read mcp__crypts-and-commits__docs_get("migration-guide") /
cac docs get migration-guide even when schema_version is current. It separates
library upgrade, developer-run skill/hook redeployment, targeted user-owned
instruction edits, branch adoption and actual record migration. An older installed
guide may require obtaining the target guide from verified source/distribution
first. Do not stop a workflow-adoption request merely because no schema change is
needed. For worked branch examples use mcp__crypts-and-commits__docs_get("branching-guide") /
cac docs get branching-guide; the phase workflows stay authoritative.

`world.md` carries a `schema_version` frontmatter attribute — present on every sourcebook `cac bootstrap init` creates; a sourcebook bootstrapped before this attribute existed has none, which means version 1. `cac bootstrap init` reports when an existing sourcebook is behind or ahead of what the installed `cac` expects, but never migrates it itself — that's this skill's job, on request.

When asked to check for or perform a sourcebook migration/upgrade:

1. Read the world's `schema_version` (from `mcp__crypts-and-commits__world_get()` or `mcp__crypts-and-commits__prime_get()`; absent means 1) and compare it against the current version stated at the top of `mcp__crypts-and-commits__docs_get("migration-guide")`. CLI fallback: `cac world get --help` / `cac docs get migration-guide`.
2. If it's already current, say so and stop.
3. If it's behind, relay the guide's generic guardrail-suspend/restore procedure and its applicable version-specific section(s) to the developer, and get their explicit approval before disabling any guardrail mechanism — this is a bigger ask than a normal approval, since it means temporarily turning off the project's `.sourcebook`-is-MCP/CLI-only guardrail.
4. Apply the guide's steps exactly, restoring every guardrail mechanism you disabled before considering the work done, then set the new version with `mcp__crypts-and-commits__world_set(key="schema_version", value="<new version>")`. CLI fallback: `cac world set --help`.
5. Confirm with the developer that the guardrail was restored and the migration verified.

Never assume a sourcebook is out of date, and never start suspending a guardrail, without reading the guide's stated current version and getting the developer's approval first.

## Rulings

When the developer confirms a world, lore or region decision while a campaign is open, capture it as a ruling with `mcp__crypts-and-commits__ruling_create(name, body, summary, origin)`, following campaign-manager's capture rules and the development-workflow guide's "Capture rulings". During planning triage, world-planner canonizes a ruling only after the lore, region or world changes made here are approved. CLI fallback: `cac ruling create --help`.

## Priming context: the disclosure ladder

The **procedure** below for going deeper is authored once, here in the skill — it does not live in any tool payload. Tool calls return only the data traversed on (bundles, summaries, edge names); re-sending this traversal prose on every call would be the per-call token churn the ladder exists to avoid. Four steps, each going one tier deeper only when the task actually needs it:

1. **Orient** — `mcp__crypts-and-commits__prime_get()`, once at the start of a session or before other work (this is also `campaign-manager`'s first step, since the bundle already includes the active campaign body). Gives world full + world-lore summaries + region map + campaign body, plural active-boss context and recorded (untriaged) ruling summaries in one round trip. Empty membership differs from named missing/broken members; hydrate diagnostics and truncation refs, never select a singular first-boss alias. Summarize what you found rather than dumping raw tool output. After switching branches, or when `index_status` reports stale/missing, run `cac index rebuild` (CLI only; there is no MCP tool) before relying on `mcp__crypts-and-commits__index_search`; rebuilding never changes managed records.
2. **Focus a task** — once a specific region is in scope (e.g. the region(s) an encounter is assigned to), `mcp__crypts-and-commits__region_get(region)` for its full body and its `assigned_lore` names, then `mcp__crypts-and-commits__lore_get(name)` per assigned name to read that lore's `summary` (not yet its body) — enough to judge which of that region's lore looks relevant before going further.
3. **Review a plan** — the only step that needs exact, ground-truth text. Run `mcp__crypts-and-commits__prime_applicable_lore(encounter)` to resolve the finite applicable set (world-assigned ∪ the encounter's region-assigned enabled lore) as summaries, following `next_cursor` until it is null so you have every page, then hydrate each one with `mcp__crypts-and-commits__lore_get(ref)` and check the plan against the full body — never the summary. Summaries route which lore is in scope; only the body is authoritative for a compliance verdict. This is the step the reviewer subagent in `campaign-manager`'s draft → reviewed gate performs.
4. **Go deeper** — when a task needs full procedural or structural detail beyond what any summary above covers (e.g. the exact status-transition rules or cross-type connections behind this skill), `mcp__crypts-and-commits__docs_list()` to see what's registered, then `mcp__crypts-and-commits__docs_get(name)` to pull one in whole: `planning-workflow` for static context, goal or triage rules; `development-workflow` for campaign/encounter rules, gates and execution; `workflow` only for the routing index; `tool-reference` for an exact argument, result shape, error or budget; `branching-guide` for a worked Git example; `migration-guide` for upgrades, adoption and maintenance (bootstrap, launcher, Codex guard, schema versioning); `wanderer-guide` for setting up and running wanderers. `campaign-manager` and `world-planner` follow the same rule and do not read these during routine orientation. Most sessions never need this step — reach for it only when the ladder above genuinely isn't enough.
