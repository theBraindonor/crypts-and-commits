# Changelog

All notable changes to Crypts and Commits (CAC) are documented in this file.
The format is loosely based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.5.0] - 2026-12-22 - Wandering Around with Crypts and Commits

Wandering Around with Crypts and Commits adds wanderers: tightly scoped, mostly
autonomous workloads that run outside a campaign, each in its own Git worktree.
A wanderer looks for one kind of problem, logs its run as a travel, and offers
what it finds as quests in a pull request. You decide what happens next: merge
the pull request, then promote or dismiss each quest during planning.

Getting there took groundwork that is useful on its own. Assistants can set up a
linked worktree with its own environment, MCP server and search index, bootstrap
can launch the MCP server through `uv` or `pdm`, and assistants keep the search
index fresh themselves. Planning sessions and encounter reviews also ask for
your decision at clearer points.

Everything below is the result of the `c010` through `c027` campaigns tracked in
this repository's own `.sourcebook`. The sourcebook schema stays at version 1:
new storage is additive and created lazily, with no record migration. After
upgrading, run `cac bootstrap init` yourself to deploy the new `wanderer` skill
and the updated ones, and read the Migration Guide's "Upgrading from 0.4.0 to
0.5.0" section.

### Added

- `cac bootstrap init --launcher uv|pdm|binary` registers the MCP server as
  `uv run cac-mcp`, `pdm run cac-mcp` or the installed binary's absolute path,
  in both `.mcp.json` and `.codex/config.toml`. A package-manager launcher
  resolves the environment of the checkout the client starts in.
- A new world setting, `mcp_launcher`, stores the choice. When it is absent,
  bootstrap detects `uv run` / `pdm run` running in the project's own
  environment, falling back to the binary. Bootstrap prints what it detected
  and where the choice came from, and stops on an unsupported stored value.
- Git worktree support: the Branching Guide's new "Create a worktree" section and
  the campaign-manager skills set up a linked worktree with its own environment,
  MCP registration and search index, for Claude Code and Codex. In a fresh linked
  worktree that an assistant created in the current session at your request, the
  assistant may run `cac bootstrap init` itself. In every other case bootstrap
  stays developer-run (`c013`, b014).
- A new **quest** record type: a numbered backlog finding (`q001-...`, short
  reference `qNNN`) offered by a wanderer, with a summary, free-text origin,
  evidence body and optional run details (`wanderer`, `run_commit`, `run_log`).
  Quests are triaged like rumors: promoted to a boss or dismissed with a reason,
  then archived, and never deleted. `quest_*` MCP tools and `cac quest` commands
  create, read, list, update, promote, dismiss, reopen, renumber and archive
  them, search gains the `quest` object type, and world-planner triages them in
  the same planning step as rumors. Only wanderers capture quests, and quests are
  not part of prime (`c014`, b015).
- A new **wanderer** record type: a region-like definition of a tightly scoped,
  mostly autonomous workload, bounded to one or more regions that dictate where
  it may wander. `wanderer_*` MCP tools and `cac wanderer` commands create,
  read, list, update, delete, enable and disable wanderers and add or remove
  their regions. A new wanderer starts disabled, its template has Purpose,
  Process, Changes Allowed, Tools and Techniques Allowed and Outcome sections,
  and wanderers are never archived. Search gains the `wanderer` object type,
  and deleting a region is refused while a wanderer names it.
- A wanderer can have a **memory**: at most 1,000 characters of notes that one
  run leaves for the next, such as what to try next and known dead ends.
  `wanderer_set_memory` / `cac wanderer set-memory` replaces or clears it, and
  `wanderer_get` shows it. A run reads it with the definition and replaces it
  before closing its log. It is the only part of a wanderer's record that a run
  may change, and it never widens what the definition allows.
- A new **travel** record type: the append-only run log of one wanderer run,
  stored directly under `archive/travels/`. `travel_start` / `cac travel start`
  begins a travel for an enabled wanderer, named from the wanderer and its UTC
  start time, at a required run commit; `travel_log` / `cac travel log` appends
  progress entries; `travel_get` and `travel_list` read them. There is no
  update, delete or finish: a travel's outcome is the quests whose `run_log`
  names it. Search gains the `travel` object type, visible with
  `include_archived`.
- A new **wanderer** skill, deployed by `cac bootstrap init` in both Claude
  and Codex flavors, and a new registered doc, `wanderer-guide`, that owns its
  procedure. Setting up a wanderer creates its long-lived `wanderer-<name>`
  worktree, and stops before bootstrapping it if the worktree lacks the
  wanderer's definition; running it, from a session rooted there, synchronizes from the
  merge target, logs a travel, offers quests (checking existing quests first),
  reverts every change its Changes Allowed section does not declare
  persistent, then commits, pushes and opens a pull request. The pull request
  and the final report also list side observations: useful things the run
  noticed that its definition does not let it offer as quests. The developer's
  request to run a wanderer authorizes that run only, never merging or
  force-pushing. A run only lists, reads and creates quests, and the Claude
  skill pre-approves exactly the commands the guide lists.
- Integration guidance for wanderers, in the wanderer guide's new "Branch and
  integration" section, mirrored in the branching guide and both phase guides. A
  wanderer's branch is long-lived and publishes one pull request per run: a run
  stops if the previous run's pull request is still open, or if its branch has
  any commit the merge target lacks, such as one from a pull request that was
  closed unmerged, never opened, squashed or rebased. Synchronization is
  fast-forward only. Wanderer pull requests are merged with a merge commit,
  never squashed or rebased, with a developer-run recovery if one is. A wanderer
  pull request carries only its travel, its quests, the wanderer's memory and
  declared persistent paths, so it can land while a campaign is open elsewhere.
  Its quest numbers can collide with another wanderer branch's or with numbers
  planning assigned while renumbering, and are renumbered on planning.
- world-manager gains a Wanderers section covering the `wanderer_*` record
  tools. Wanderer definitions change through world-manager in a planning session
  or a campaign encounter, never during a run (apart from the memory), and
  world-planner and campaign-manager route such changes to it.

### Changed

- Independent encounter reviews include a recommended action and rationale
  alongside the lore verdict. Only a passing review that recommends proceeding
  advances automatically. Other outcomes leave the draft editable while the
  developer decides how to respond.
- After every independent encounter review, including a passing review that
  recommends proceeding, the campaign-manager skills and the development
  workflow have the main thread propose a reasoned response to every finding
  and note (change the draft, handle it during execution, record a rumor or
  ruling, or defer it to planning) and give its own overall recommendation. A
  proposed draft change keeps the encounter in draft until the developer
  decides; responses handled during execution are recorded after the review
  lock (`c015`, b020).
- Planning sessions start only on the developer's direct confirmation, never
  automatically after a merge into the merge target, a campaign completion or a
  skill invocation; agents report the integration and offer planning instead.
  world-planner and the planning workflow now define a fixed, ordered planning
  session (review changes and synchronize, triage rulings, triage rumors and
  quests, archive completed work, review remaining bosses, open a PR listing
  campaign-ready bosses while keeping the planning branch). Each step's plan is
  confirmed directly before it is applied, and any other reply revises the plan
  and asks again. Skills, the phase guides, the branching guide and the
  migration guide are updated (`c011`, b011).
- The workspace is now a uv workspace (`[tool.uv.workspace]`, PEP 735
  `[dependency-groups]`, `uv.lock`), replacing PDM and `pdm.lock`. Every
  documented development command uses `uv sync` / `uv run ...`.
- `crypts-and-commits` and `demo-api` build with the `uv_build` backend
  instead of `pdm-backend`. A file-list comparison confirmed the
  `crypts-and-commits` wheel's contents, including packaged templates and
  docs, are unchanged.
- Development runs on Python 3.14, pinned by `.python-version`. The supported
  range is still `>=3.11`, and `uv run nox` still tests 3.11 through 3.14.
- Dependencies were re-resolved to current releases by the fresh lock.
- The Quickstart recommends a project-local uv install (`uv add --dev
  crypts-and-commits`, then `uv run cac bootstrap init`), with PDM and global
  installs as alternatives. The migration guide's new "Upgrading from 0.4.0 to
  0.5.0" section explains how already-bootstrapped projects switch launchers.
- Agents may now run `cac index rebuild` themselves, after switching branches or
  whenever the index reports stale or missing. It stays CLI-only and is never
  exposed over MCP. `cac bootstrap init` stays developer-run, apart from the fresh
  worktree exception above. Stale recovery text points at the rebuild instead of the developer, and a missing index now
  carries a `missing_index` diagnostic in `index_status` and the never-built
  `index_search` result. Skills, packaged docs and instructions follow the new
  rule.
- The Claude Code campaign-manager skill now gives the same substantive draft
  and review reports as the Codex skill: a self-contained report after drafting
  an encounter, and after every independent review a report covering coverage,
  findings, impact and the main thread's own proposed response to each
  actionable finding, kept distinct from the reviewer's recommendation. The
  development workflow's "Codex encounter handoffs" section is now "Encounter
  handoffs" and covers both flavors (`c015`).
- The migration guide now owns maintenance detail that was in the planning
  workflow: bootstrap behavior, the MCP launcher setting, the Codex patch guard
  and schema versioning. The development workflow keeps only a short summary of
  quests. Both phase guides now state what the fresh-worktree bootstrap
  exception never covers, and both are back under 40,000 characters (`c020`,
  b021).
- `uv run nox` now sets `CAC_RELEASE_GATE=1`, under which a phase guide over its
  40,000-character budget fails the test suite. Routine runs still only warn
  (`c020`, b021).

### Fixed

- Close SQLite connections in index setup and recovery, including failure paths,
  so they release database handles promptly and tests run without unclosed
  SQLite connection warnings on Python 3.14.
- The migration guide listed quests, wanderers, travels and the `wanderer`
  skill under 0.4.0, which has none of them; they are now under 0.5.0. Its
  upgrade section no longer says the package is at 0.2.0, and it, the Quickstart
  and the branching guide no longer describe general rules as Boss Edition ones
  (`c020`, b021).
- `cac` exits 1 quietly when the pipe it writes to is closed early, for example
  by `head`. On Windows it printed long tracebacks and exited 120 (`c021`, b027).
- Record bodies and log messages supplied with Windows line endings, for example
  through `--body-file`, no longer read back with a blank line after every line
  on Windows. Windows line endings and lone carriage returns are now stored as
  plain line breaks for every record type, through MCP and the CLI. Records
  already saved with the extra blank lines are not repaired (`c027`, b034).

## [0.4.0] - 2026-11-23

Rulings give the decisions a developer (Game Master) confirms during active
development an identity and a lifecycle, so planning can review them in
hindsight and decide which ones become standing lore, region or world
context. The workflow guide is split by phase, list paging is measured
consistently across the CLI and MCP, open campaigns can adopt more goals, and
deletes no longer leave dangling references. Everything below is the result
of the `c002` through `c008` campaigns tracked in this repository's own
`.sourcebook`. The sourcebook schema stays at version 1: all new storage is
additive and created lazily, with no record migration or bootstrap rerun
required. Upgraders should read the Migration Guide's 0.3.0 to 0.4.0 notes,
since some result shapes and delete behavior changed.

### Added

- Rulings (`ruling_*` / `cac ruling`): ADR-style records named
  `cNNN-eNNN-slug` for the campaign and encounter where the decision was
  made (`e000` for a campaign-level decision), with a required summary,
  free-text origin and body. Create requires the campaign to be `open`
  (reactivated qualifies) and a nonzero encounter to exist in it; names are
  unique across live and archived rulings, with no numbering, short refs or
  renumber. Lifecycle `recorded` -> `canonized` or `noted` (narrative
  required, stored as `resolution`), plus `reopen` and `archive`
  (independent of campaign archival); no delete.
- Search integration: rulings are a search object type (`ruling`), and an
  index built before rulings were indexed reports stale once any ruling
  exists.
- Prime exposure: `recorded_rulings` lists every recorded ruling from any
  campaign until it is triaged, with an exact `recorded_ruling_count` and
  `ruling_diagnostics` for damaged records.
- Skills: campaign-manager captures developer-confirmed decisions as
  rulings, including the reason for a GM override of a reviewer REJECT;
  world-planner triages recorded rulings on planning (canonize into approved
  lore, region or world changes, or note, then archive); world-manager's
  prime and disclosure ladder cover recorded rulings.
- Phase workflow guides: `planning-workflow` (goals, static context, triage
  and archival) and `development-workflow` (campaign selection, encounters,
  review gates and execution), each self-contained and retrievable with
  `docs_get` / `cac docs get`.
- Open-campaign goal adoption: `campaign_adopt_bosses` /
  `cac campaign adopt-bosses` adds eligible available, unassigned bosses to
  an open or paused campaign with a logged reason, keeping every existing
  member. Reactivation now records a persistent `reactivated` flag, and a
  reactivated campaign's membership stays locked.
- Docs: rulings, adoption and referenced deletes are covered in the planning
  and development workflow guides, Tool Reference, Branching Guide and
  Migration Guide.

### Changed

- The `workflow` guide is now a short task router; the full procedure,
  lifecycles and guards moved into the two phase guides above. Consumers
  that relied on `docs_get("workflow")` as the complete reference should
  read the phase guides instead.
- **Breaking for MCP consumers:** `prime_applicable_lore` is paged. It takes
  an optional `cursor` and returns `{items, next_cursor}` (plus the
  encounter's identity) instead of a bare list of `{name, summary, ref}`
  entries. `cac prime applicable-lore` pages at the same boundaries.
- `lore_list`, `region_list` and `docs_list` (and their CLI forms) measure
  each page as the compact JSON MCP returns, so the CLI and MCP break pages
  at the same items. Page boundaries may move; follow `next_cursor`.
- `lore_delete`, `region_delete` and `campaign_delete` (and their CLI forms)
  refuse while another record still references the target. Lore is
  referenced by world or region `assigned_lore`; a region by lore
  `assigned_regions` or an unarchived encounter's `regions`; a campaign by
  its own encounters (live or archived) or any ruling naming it, in addition
  to the existing boss-link guard. The error lists every referrer.
- MCP tool and CLI help descriptions were corrected for accuracy, including
  every searchable index type, and MCP tool descriptions are registered with
  docstring indentation cleaned.
- demo-api passes its persona and sourcebook priming as literal system
  messages, so braces in priming text are no longer treated as prompt
  template variables.

## [0.3.0] - 2026-10-28 - Boss Edition

Boss Edition adds project goals ("bosses") that can be captured and refined
before any campaign commits to them, plus the numbered-name and branch
workflow that ties bosses, campaigns, and encounters together. Everything
below is the result of the `c001-boss-edition` campaign tracked in this
repository's own `.sourcebook`. The sourcebook schema stays at version 1:
all new storage is additive and created lazily, with no record migration or
bootstrap rerun required.

### Added

- Bosses (`boss_*` / `cac boss`): a managed goal collection with `proposed`,
  `available`, `withdrawn`, and `vanquished` statuses, an `archived` flag,
  graph-validated `depends_on` prerequisites, and design freezing once a goal
  is linked or vanquished.
- Boss candidates (`boss_candidates`), explaining each unassigned goal's
  eligibility and blockers in deterministic boss-number order.
- Roadmap adoption (`boss_record`): incremental recording of existing
  planned, in-progress, or completed goals with immutable provenance,
  including historical completions that satisfy prerequisites without
  synthetic campaigns.
- Campaign boss membership: a campaign selects zero, one, or many bosses,
  via `campaign_create(bosses=...)`, `campaign_set_bosses`, or the
  single-goal `boss_assign_campaign` promotion. Membership locks once the
  campaign opens, and complete/abandon/archive update the linked bosses'
  frontmatter, never their bodies.
- `campaign_reactivate`, reopening an unarchived completed campaign for
  pre-merge review fixes while keeping its closing history.
- Rumors (`rumor_*` / `cac rumor`): numbered `rNNN` backlog records
  ("we think X should be done") captured from anywhere, on any branch,
  with a summary and free-text origin. Lifecycle `open` -> `promoted`
  (linked, on the rumor only, to an unassigned boss; many rumors per boss)
  or `dismissed` (reason required), plus `reopen` and `archive`; no delete.
  `rumor_renumber` fixes cross-branch number collisions on planning for
  open or dismissed rumors. Rumors are a search object type (`rumor`).
- Numbered names and short references: existing-record inputs across the
  CLI and MCP accept `bNNN`, `cNNN`, `rNNN`, and `cNNN/eNNN` (exact canonical names
  win); skills allocate numbers, core never does.
- World branch settings `merge_target_branch` and `planning_branch`
  (defaults `main` and `planning`), used by skill branch guidance while
  endpoints stay branch-agnostic.
- Prime and search integration: prime includes the active campaign's
  bosses with integrity diagnostics, bosses and rumors are search object
  types, and the index reports content-based staleness (e.g. after a
  branch switch) instead of returning stale hits.
- Supported continuation reads: every `get` returns `next_cursor` for a
  truncated body and accepts `cursor` / `--cursor` to continue.
- The `world-planner` agent skill (Claude Code and Codex flavors) for goal
  planning, roadmap adoption, readiness assessment, and rumor triage.
- Packaged docs: the Tool Reference (`tool-reference`), the Branching Guide
  (`branching-guide`), and a Boss Edition upgrade and workflow-adoption
  section in the Migration Guide (`migration-guide`).

### Changed

- Every CLI command that takes `--body` also accepts `--body-file PATH`.
- The packaged Codex `PreToolUse` hook now denies only `apply_patch` edits
  to managed sourcebook paths and no longer filters shell calls.
  `cac bootstrap init` upgrades recognized legacy hook registrations.
- `campaign-manager` and `world-manager` skills were reworked for goal
  selection, numbering, collision checks, and the planning, assignment, and
  execution branch workflow. The Codex `campaign-manager` also gives
  substantive draft and review reports.
- The Workflow Reference Guide (`workflow`) was split into procedure and
  lifecycle rules, with exact tool contracts moved into `tool-reference`.

## [0.2.0] - 2026-08-25

The first public release: `crypts-and-commits` is now installable from PyPI,
and this repository is open to the public. Everything below is the
cumulative result of the `v0.1.0` through `v0.1.7` campaigns tracked in this
repository's own `.sourcebook`, brought to publish-readiness under
`v0.1.8-release-readiness`.

### Added

- The `cac` CLI and `cac-mcp` MCP server, covering the full `.sourcebook`
  domain model: world, lore, region, campaign, and encounter, each with a
  code-enforced status lifecycle where applicable.
- `world-manager` and `campaign-manager` agent skills (Claude Code and Codex
  flavors), deployed into a target project by `cac bootstrap init` and kept
  in sync with the framework's own templates.
- A formal Workflow Reference Guide (`workflow`) documenting the domain
  model's structure and status lifecycles, and a Sourcebook Migration Guide
  (`migration-guide`) for carrying an existing `.sourcebook` forward across
  schema versions — both retrievable on demand via the `docs` MCP/CLI
  surface instead of being pasted into a project's `CLAUDE.md`/`AGENTS.md`.
- Full-text search over `.sourcebook` content (`index_search`/`index_status`),
  incrementally maintained as content changes rather than requiring a manual
  rebuild.
- Archiving for completed/abandoned campaigns and their encounters
  (`campaign_archive`), moving them out of the active working directories
  while keeping them individually readable.
- A demonstration application (`demo-api` + `demo-ui`) showing `cac` used
  by non-`cac` application code in the same repository: a FastAPI backend
  serving a streaming, RAG-grounded chat endpoint over this repository's own
  indexed sourcebook and packaged docs, and a React frontend for it.
- `docs/QUICKSTART.md`, a cold-start setup guide for adopting CAC in another
  project.

### Changed

- `crypts-and-commits` now installs with `pip install crypts-and-commits`;
  the previous git-URL install instructions (needed before this package was
  published) have been retired from `docs/QUICKSTART.md`.
- Package and workspace versions bumped from the placeholder `0.1.0` to
  `0.2.0`, aligning the published version with the `v0.1.x`-campaign-naming
  the project had already moved past.
