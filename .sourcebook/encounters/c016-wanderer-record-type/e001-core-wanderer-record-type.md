---
archived: false
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T01:35:07Z'
depends_on: []
kind: scripted
name: e001-core-wanderer-record-type
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T03:21:58Z'
---

## Requirements

Add a **wanderer** sourcebook record type to `cac` (b016, c016 tactic 1), shaped per ruling c016-e001-wanderer-record-shape: a region-like definition of a tightly scoped, mostly autonomous workload that the later wanderer skill (e003) runs in its own git worktree. This encounter delivers the record, its CLI/MCP surface, search, the region-delete guard and documentation. Run logs (e002), the skill (e003) and branch/integration guidance (e004) are out of scope.

Record (`.sourcebook/wanderers/<name>.md`):

- **Name:** unnumbered, validated with the shared `NAME_PATTERN`/`RESERVED_NAMES` like regions and lore (b016 decision); no short references or renumbering.
- **summary** (required, max 500 characters, written together with the body) and **body**.
- **Body sections** (from the packaged template): **Purpose** (why the wanderer is allowed to wander the world on its own), **Process** (how it wanders), **Changes Allowed** (in detail, what changes if any it may make to the repository, e.g. only creating quests, or only testing code mutations), **Tools and Techniques Allowed** (primarily the technical tools it uses) and **Outcome** (the details that should appear in a quest it generates). As with encounter sections, core seeds them from the template but does not validate body structure.
- **regions:** one or more existing regions, required. They dictate where the wanderer is allowed to wander. Recorded only on the wanderer (like an encounter's `regions`), not back on the region.
- **enabled** flag, toggled by enable/disable. Default `false` for a new wanderer: it defines autonomous work, so the developer enables it deliberately after reviewing it.
- Standard `created_by`/`created_on`/`updated_by`/`updated_on` stamps.
- No archival, no `write_scope` and no lore links (ruling). What a wanderer may change lives in its Changes Allowed section.

Operations (core in `core/wanderer.py`; thin CLI `cli/wanderer.py` registered as `cac wanderer`; thin MCP `mcp/wanderer.py` wired into `_TOOL_MODULES`):

| Intent | MCP | CLI |
| --- | --- | --- |
| List | `wanderer_list(cursor)` | `cac wanderer list [--cursor]` |
| Read | `wanderer_get(name, cursor)` | `cac wanderer get NAME [--cursor]` |
| Create | `wanderer_create(name, body, summary, regions)` | `cac wanderer create NAME --summary --region REGION [--region ...] [--body \| --body-file]` |
| Update body+summary | `wanderer_update(name, body, summary)` | `cac wanderer update NAME --summary [--body \| --body-file]` |
| Delete | `wanderer_delete(name)` | `cac wanderer delete NAME [--yes/-y]` |
| Enable/disable | `wanderer_enable(name)` / `wanderer_disable(name)` | `cac wanderer enable NAME` / `disable NAME` |
| Regions | `wanderer_assign_region(name, region)` / `wanderer_unassign_region(name, region)` | `cac wanderer assign-region NAME REGION` / `unassign-region NAME REGION` |

- Create requires at least one region and refuses a missing region; `unassign-region` refuses removing the last region. Assigning a region already present and unassigning one not present are no-ops.
- Delete is unguarded: no record references a wanderer by link (quests name one only as free text, never validated). The CLI asks for confirmation unless `--yes`; MCP deletes without prompting (`cli-mcp-parity`).
- `region_delete` also refuses while any wanderer names the region, listing it as `wanderer <name> (regions)` via `core/referrers.py`.
- Search: new object type `wanderer` (`SEARCH_INDEX_OBJECT_TYPES`, incremental and full rebuild, `index_snapshot` directories); indexed text is summary and body.
- Prime is unchanged: wanderers are not part of the prime bundle and get no special prime tool (ruling). The lore governing a wanderer is its regions' lore plus world lore, read with the existing region and lore tools.

## Rationale

Ruling c016-e001-wanderer-record-shape fixes the shape: wanderers behave like regions (create/update/delete, no archival), must be tied to the regions they may wander, carry an enabled flag, and describe their purpose, process, allowed changes, tools and expected outcome in fixed body sections rather than structured permission fields. Recording regions only on the wanderer follows the encounter-regions precedent. Requiring at least one region keeps every wanderer bounded to a documented part of the repository, and guarding `region_delete` keeps that bound from dangling. Delete needs no guard because quests reference wanderers only as unvalidated free text; e002 decides whether to validate quest `wanderer` values. Defaulting `enabled` to `false` keeps a new definition inert until the developer reviews it.

Ruling c016-e001-phase-guides-stay-accurate-for-wanderers clarifies the documentation boundary: the phase guides get no wanderer procedure or semantics section, but their existing factual statements (record-type inventory, cross-type connections, region referrers) are kept accurate in both guides together.

## Plan

1. **Config** (`core/config.py`): `WANDERER_DIR_NAME = "wanderers"`; `SEARCH_INDEX_OBJECT_TYPE_WANDERER = "wanderer"` added to `SEARCH_INDEX_OBJECT_TYPES`.
2. **Template**: `templates/sourcebook/wanderer.md` with frontmatter defaults (`enabled: false`, `regions: []`) and the five body section headings, each with a one-line prompt describing what belongs there.
3. **Core** (`core/wanderer.py`), following `region.py`: name validation, directory helpers, `list_wanderers`, a shared `page_wanderers` (compact-JSON `budget.json_page`), `get_payload` through `fit_response`, `create_wanderer(root, name, body, summary, regions)` (at least one region, each existing; summary required), `update_wanderer`, `delete_wanderer`, `enable`/`disable`, `assign_region`/`unassign_region` (existence checked, idempotent via `toggle_list_attribute`, last-region removal refused), `template_body`, `read_metadata`, and errors (`InvalidWandererNameError`, `WandererNotFoundError`, `WandererAlreadyExistsError`, `WandererRegionRequiredError`). All writes go through `write_post`/`delete_post`, keeping the index in sync incrementally.
4. **Referrers** (`core/referrers.py`): `region_referrers` adds wanderers whose `regions` name the target; module and function docstrings updated; `region_delete` CLI/MCP help and description mention wanderers.
5. **Search** (`core/search_index.py`, `core/index_snapshot.py`): `_reindex_wanderers`, path classification for `wanderers/`, wanderer text (summary and body), snapshot directory. The `index_search` MCP description and `cac index search` help, wherever they enumerate object types, gain `wanderer` (the existing drift guard checks the names).
6. **CLI** (`cli/wanderer.py`, `cli/app.py`): thin Typer commands per the table; `--body`/`--body-file` exclusive with editor fallback seeded from the template; repeatable `--region`; stored content printed with `markup=False` (`console-best-practices`).
7. **MCP** (`mcp/wanderer.py`, `mcp/server.py`): thin tools per the table through the shared `mcp` instance, descriptions agreeing with CLI help; update `tests/mcp/test_server.py::test_all_domain_tools_are_registered`.
8. **Tests** mirroring `src/`: `tests/core/test_wanderer.py`, `tests/cli/test_wanderer.py`, `tests/mcp/test_wanderer.py`, plus referrers, search index/snapshot and server tests. Cover template defaults and sections, name validation, duplicates, region requirements (none given, missing region, last-region unassign refused, idempotent assign/unassign), enable/disable, delete (CLI prompt and `--yes`, MCP unconditional), `region_delete` refusal naming the wanderer, search and rebuild for `wanderer`, paging fitting the budget, stored-content markup safety, and drift guards deriving object types from config.
9. **Docs** (`workflow-doc-source-of-truth`; ruling c016-e001-phase-guides-stay-accurate-for-wanderers):
   - `tool-reference.md`: a Wanderer section (every tool/command, arguments, defaults, errors, result shapes); the `wanderer` search object type; `region_delete`'s referrers in Referenced deletes extended to wanderers' `regions`; `cac wanderer delete` added to the Deletion confirmation list of CLI deletes that prompt unless `--yes`.
   - `planning-workflow.md` and `development-workflow.md`, changed identically in the same change: "Domain model at a glance" says "Nine record types" and its table gains a Wanderer row; Connections gains the one-directional wanderer-to-region link (recorded only on the wanderer) beside the encounter `regions` bullet; the region-referrer sentence (a region is referenced by lore `assigned_regions` and unarchived encounters' `regions`) adds wanderers' `regions`. No wanderer procedure or semantics section is added (ruling c016-e001-wanderer-record-shape item 7); the guides' quest statements (`wanderer` is free text, not validated) stay accurate unchanged. Wanderer procedure arrives with the skill in e003.
   - `migration-guide.md`: if it lists record types or new commands per release, note the wanderer record type for upgrading projects.
   - CHANGELOG unreleased entry.
   - Repository `CLAUDE.md`: the domain-model and architecture lists gain the wanderer record and modules, and the quest bullet's "the wanderer record type is a later goal" wording is reworded now that the record exists (the wanderer skill still follows). `AGENTS.md` gains matching domain-model/architecture entries where it lists record types or modules.
10. **World summary**: propose to the developer an update to the world body's domain model adding Wanderer; apply via `world_set_body` only with the developer's approval, otherwise capture a rumor.
11. **Verify** and report.

## Verification

- `uv run pytest -q` passes with the new and updated tests, no skips or deletions (`clean-tests-and-lint`); `uv run ruff check .` reports zero errors and `uv run ruff format .` produces no diffs.
- Both phase guides carry the same updated record-type count/table, Connections link and region-referrer sentence (checked by diffing the two sections).
- CLI smoke in a scratch project the developer bootstraps (bootstrap stays developer-run), from exact commands the agent supplies: create a wanderer with a region, confirm the template sections and `enabled: false`, enable it, assign and unassign a second region, confirm removing the last region is refused, confirm `cac region delete` is refused naming the wanderer, find it with `cac index search ... --object-type wanderer`, then delete it.
- `tests/core/test_docs.py` warns only on the known phase-guide budget overrun (b021), never fails.
- Deployed skill copies untouched; no skill template changes in this encounter.

## Log

### Review - 2026-12-21T02:46:30Z - John Hoff

PASS-WITH-NOTES: The revised e001 Plan is consistent with all applicable lore. clean-tests-and-lint is satisfied by the pytest/ruff Verification. cli-mcp-parity is met: every `cac wanderer` command has a matching MCP tool, `--yes` and the editor fallback are adapted, list/get page through shared core helpers, the module is wired into `_TOOL_MODULES` with the registration test updated, and the `index_search` and `region_delete` descriptions are updated with drift guards. console-best-practices is met (stored content printed with `markup=False`), and skills-authored-only-in-templates is not engaged (no skill changes). workflow-doc-source-of-truth is now met per ruling c016-e001-phase-guides-stay-accurate-for-wanderers: tool-reference gets the full Wanderer contract plus the search, referrer and deletion-confirmation updates, and both phase guides get identical factual updates with no wanderer procedure. Notes for execution: (1) decide the conditional migration-guide step explicitly and report it; (2) check whether `workflow.md` and the world-manager skill templates list record types, tool families or region referrers, and if a skill template needs a change, capture it for e003 rather than editing it here; (3) also update CLAUDE.md's and AGENTS.md's guardrail tool-prefix/command lists and the Referenced-deletes referrer sentence; (4) propose adding `wanderer.py` to the `crypts-and-commits` region body's module list for developer approval, as step 10 does for the world summary; (5) print the stored `summary` with `markup=False` as well. Recommendation: PROCEED. None of the notes conflicts with lore; they are small accuracy items to settle during execution.

### Message - 2026-12-21T02:46:34Z - John Hoff

Main-thread responses to the re-review notes, all handled during execution (none changes the draft): (1) decide the migration-guide step explicitly after reading it, and report the decision at completion; (2) check workflow.md and both world-manager skill templates for record-type, tool-family or region-referrer lists - update workflow.md in this encounter if it is an affected mirror; a needed skill-template change is captured for e003 (or as a rumor), never edited here; (3) CLAUDE.md and AGENTS.md updates also cover the guardrail's MCP tool-prefix and cac command-group lists (wanderer_*, cac wanderer) and the Referenced-deletes referrer sentence for region_delete; (4) propose the `crypts-and-commits` region body update (adding wanderer.py to its module list) together with the step 10 world-summary proposal, applied only with developer approval, otherwise captured as a rumor; (5) the CLI prints the stored summary with markup=False, as it does the body, and the markup-safety test covers it. The reviewer's minor parity note (tool-reference at least as specific as descriptions) is covered by step 9's full Wanderer contract.

### Message - 2026-12-21T03:07:35Z - John Hoff

Execution findings for review notes 1-2: workflow.md lists no record types, tool families or referrers, so it needs no change. migration-guide.md has a per-release "Upgrading from 0.4.0 to 0.5.0" section with a paragraph per additive record type, so a wanderer paragraph was added after the quest one (decision for note 1). Both world-manager skill templates (templates/skills/{claude,codex}/world_manager/SKILL.md) describe region_delete as "refused while any lore or unarchived encounter still names it", which is now incomplete (wanderers also block it). Per the plan and note 2 this is not edited here: carry it into e003 (the wanderer skill encounter touches the skill templates), which must add wanderers to that description in both flavors. AGENTS.md has no record-type or module lists, so it needs no change; CLAUDE.md got the tool-prefix/command lists, module lists, a wanderer domain-model entry, the quest "later goal" rewording and the referenced-deletes referrer.

### Message - 2026-12-21T03:18:48Z - John Hoff

Verification results: full suite 1992 passed (only the known planning-workflow budget warning, 42,619 characters, b021); ruff check and format clean; both phase guides' Domain model/Connections sections diff identical. CLI smoke in developer-bootstrapped C:\temp\cac-smoke: created two regions and a wanderer (enabled: False, regions [backend]), enabled it, assigned and unassigned a second region, last-region unassign refused (exit 1), `region delete backend --yes` refused naming `wanderer smoke-wanderer (regions)` (exit 1), `index rebuild` then `index search mutants --type wanderer` found it with status enabled (the real flag is --type/-t, not the --object-type the Verification named), deleted it, and the region delete then succeeded. The template's five sections were confirmed from `wanderer.template_body()` (the CLI uses the template only as the editor fallback). Smoke feedback fixed: the last-region refusal message read "wanderer 'x''s only region"; reworded to "the only region of wanderer 'x'". Developer-approved context edits applied: world body Domain model gained a Wanderer bullet; the crypts-and-commits region body's core module list gained wanderer.py (summary unchanged).

### Completed - 2026-12-21T03:21:58Z - John Hoff

Completed with developer confirmation. The wanderer record type ships: core/cli/mcp modules (9 tools/commands), template with the five sections, required regions with region-delete guard, enabled flag defaulting off, `wanderer` search type; tool-reference, both phase guides (identical factual updates), migration guide, CHANGELOG and CLAUDE.md updated; world and crypts-and-commits region bodies updated with approval. Tests and ruff clean; CLI smoke passed. Carried into e003: add wanderers to both world-manager skill templates' region_delete description.
