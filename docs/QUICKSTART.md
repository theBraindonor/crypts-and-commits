# Quickstart

Get Crypts and Commits (CAC) working in your own project in three steps.
This guide only covers getting an agent session up and running - once it is,
your coding assistant already knows the rest (its `world-manager`, `world-planner`,
`campaign-manager` and `wanderer` skills, and the `docs` MCP/CLI tool for deeper reference,
are all deployed for you by the last step below).

## 1. Install the package

We recommend [uv](https://docs.astral.sh/uv/). If your project has a
`pyproject.toml`, add CAC to the project's own environment as a dev dependency:

```bash
uv add --dev crypts-and-commits
```

With PDM, the equivalent is `pdm add -dG dev crypts-and-commits`. A
project-local install lets each checkout, including every git worktree, run
its own `cac` through `uv run` (or `pdm run`), which is why uv is recommended.

For a project without a Python project file (CAC can drive projects in any
language), install it globally instead:

```bash
uv tool install crypts-and-commits   # or: pipx install crypts-and-commits
                                     # or: pip install crypts-and-commits
```

Either way, this installs the `cac` CLI and the `cac-mcp` MCP server console
script. A global install registers the installed `cac-mcp` binary, which all
checkouts share.

## 2. Bootstrap your project

From your project's root directory, run bootstrap the same way you installed
CAC:

```bash
uv run cac bootstrap init   # project-local uv install
pdm run cac bootstrap init  # project-local PDM install
cac bootstrap init          # global install
```

This is a developer-run setup command that sets up everything an agent needs.
Run it yourself, not from inside an agent session. The one exception is a fresh
linked Git worktree that your agent creates at your request, where the agent may
run it for you:

- Creates `.sourcebook/` and seeds an empty `world.md`.
- Registers the `crypts-and-commits` MCP server for both Claude Code
  (`.mcp.json`) and Codex (`.codex/config.toml`), and deploys the Codex
  sourcebook-guard hook, which denies `apply_patch` edits targeting managed
  sourcebook files. It does not filter shell commands or ordinary-file patches
  whose content merely mentions sourcebook paths.
- Chooses how MCP clients launch the server. On the first run it detects
  `uv run` or `pdm run` working in the project's own environment and registers
  `uv run cac-mcp` / `pdm run cac-mcp`; otherwise it registers the installed
  binary. It stores the choice in `world.md` as `mcp_launcher` and prints what
  it detected. Later runs keep the stored value, and `--launcher uv|pdm|binary`
  changes it (see "Optional MCP launcher setting" below).
- Adds the `.sourcebook/` guardrail permissions to `.claude/settings.json`.
- Deploys the `world-manager`, `world-planner`, `campaign-manager` and `wanderer` skills into both
  `.claude/skills/` and `.agents/skills/`.

It's safe to run again later - re-running only fills in anything missing or
updates framework-owned files (like the skills) to a newer `cac` release.
Your own `.sourcebook/` content is never rewritten; the only exception is that
bootstrap records `mcp_launcher` in `world.md` when it is missing or when
`--launcher` changes it.

For an existing installation, first read the target release's [Migration
Guide](../packages/crypts-and-commits/src/cac/core/templates/docs/migration-guide.md).
An older installed guide may lack the new upgrade steps; obtain the target guide
from a verified source revision or distribution as it describes. Library
upgrade, developer-run redeployment, user-owned instruction edits and schema
migration are separate. No release so far needs a record conversion; the
migration guide states the current schema version. Projects bootstrapped before
0.5.0 keep their existing MCP registration until bootstrap is re-run; see the
migration guide's "Upgrading from 0.4.0 to 0.5.0" for switching to a `uv` or
`pdm` launcher.

After upgrading the library, restart or reconnect any long-running MCP servers
and agent sessions so they load the new package. A server started on the old
version keeps serving the old tools and docs list.

After upgrading CAC, run `cac bootstrap init` yourself to replace the packaged
hook script and upgrade its old Bash/apply_patch registration to apply_patch
only. Unrelated hooks and configuration are preserved. In Codex, review and
trust the updated project hook through `/hooks`, and re-enable it if it was
temporarily disabled. Agents must not run bootstrap for this or edit deployed
hooks. Managed sourcebook content must still be accessed through CAC's MCP/CLI
interfaces; narrower hook enforcement does not relax that workflow.

## 3. Hand off to your agent

Start a session with your coding assistant and ask it to flesh out the world
file - for example:

> Use the world-manager skill to help me write our world summary.

From here, your agent drives `.sourcebook/` for you: building out lore,
regions, future goals with world-planner, and chosen campaigns with campaign-manager.
If you (or your agent) ever need the
procedural detail, use `cac docs get planning-workflow` for goals, context and
triage, or `cac docs get development-workflow` for campaigns, encounters and gates.
`cac docs get workflow` returns a short task router. Exact tool and command contracts are in
`cac docs get tool-reference`.

Read the [Branching Guide](../packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md)
via `cac docs get branching-guide` / `docs_get("branching-guide")` before choosing
campaign work. It shows goal publication, assignment registration and execution,
with configured names and collision checks. These conventions are skill guidance;
endpoints neither switch branches nor grant Git integration authorization.

### Optional branch settings

The world defaults to `main` for `merge_target_branch` and `planning` for
`planning_branch`. Inspect the effective values or store overrides through the
existing world commands:

```bash
cac world get
cac world set merge_target_branch trunk
cac world set planning_branch plans/team
cac prime get
```

MCP exposes the same values through `world_get`, `world_set`, and the world
portion of `prime_get`. Legacy worlds missing these attributes use the defaults
without being rewritten, so no migration or bootstrap rerun is needed. Existing
explicit values are preserved. New worlds record both defaults at initialization.

These settings only name the branches the recommended workflow uses. CAC never
creates or switches branches and does not enforce a branching workflow. Before
you use the recommended planning workflow, create the configured planning branch
yourself under your own Git policy, and do the same for the merge target if it
isn't your existing default branch.

### Optional MCP launcher setting

`mcp_launcher` records how MCP clients start the server: `uv` (`uv run
cac-mcp`), `pdm` (`pdm run cac-mcp`) or `binary` (the installed `cac-mcp`'s
absolute path). Bootstrap picks it on the first run and keeps it afterwards.
To change it, re-run bootstrap with the option, or store the value and re-run:

```bash
uv run cac world get                    # shows mcp_launcher once stored
uv run cac bootstrap init --launcher uv
# or: uv run cac world set mcp_launcher uv, then re-run bootstrap
```

A `uv` or `pdm` launcher needs CAC installed in the project's own environment
inside the project root. Detection ignores a venv kept elsewhere and falls back
to `binary`, which remains the choice for global installs. Restart your MCP clients after
changing it.

### Capture future goals as bosses

A boss is a goal you capture and refine before any campaign commits to it. A
typical lifecycle:

1. **Create** it as `proposed`. A routing summary (at most 500 characters) is
   required; the body comes from `--body`, `--body-file`, or your editor if
   neither is given.

   ```bash
   cac boss create b001-improve-planning --body-file "notes/goal.md" --summary "Simplify planning."
   cac boss get b001-improve-planning
   ```

2. **Refine** it. Update replaces the body and summary together:

   ```bash
   cac boss update b001-improve-planning --body "Simplify planning." --summary "Simplify planning."
   ```

3. **Mark it ready.** `make-available` records readiness even if prerequisites
   are not yet satisfied:

   ```bash
   cac boss make-available b001-improve-planning
   ```

4. **Link prerequisites.** Dependencies are validated as a graph:

   ```bash
   cac boss create b002-document-planning --body "Document the workflow." --summary "Document planning."
   cac boss assign-dependency b002-document-planning b001-improve-planning
   cac boss list
   cac boss unassign-dependency b002-document-planning b001-improve-planning
   ```

5. **Retire it** if plans change. Withdraw an unassigned goal, reactivate it
   back to `proposed`, or withdraw and archive it for good:

   ```bash
   cac boss withdraw b002-document-planning
   cac boss reactivate b002-document-planning
   cac boss withdraw b002-document-planning
   cac boss archive b002-document-planning
   cac boss list --include-archived
   ```

Good to know:

- Unassigned `proposed` and `available` goals can be edited, and an available
  goal stays available. A goal's design freezes once it is linked to a campaign,
  vanquished, withdrawn or archived.
- Archive accepts unassigned withdrawn bosses and valid externally completed
  roadmap goals. Archived names stay reserved and `get` still reads them. There
  is no delete or restore operation.
- Create with literal full names; existing targets also accept short refs (see
  below). The recommended skill workflows allocate numbered names from complete
  retained inventories and known branch reservations. Endpoints never allocate
  numbers, and legacy unnumbered names stay valid.
- A project with no bosses has empty storage; the first create provisions it
  without migrating existing records.
- To adopt an existing roadmap, use world-planner's incremental roadmap capture.
  The migration guide covers evidence, provenance and legacy limits.
- Every command has a matching `boss_*` MCP tool. Bosses are searchable, and
  `prime get` includes every boss selected by the active campaign. Rumors are
  covered in the next section, and quests under "Send out a wanderer".

Boss state guards and dependency validation are in `cac docs get planning-workflow`;
campaign/encounter guards are in `cac docs get development-workflow`. Paging
and response contracts are in `cac docs get tool-reference`.

### Capture ideas as rumors

A rumor is a backlog note, "we think X should be done", that isn't a goal yet.
Capture one whenever an idea comes up: during an encounter, in a review, from a
customer, or from the running project. You can capture on any branch.

1. **Capture** it with a numbered name, a summary (at most 500 characters) and
   a free-text origin naming who or what raised it. The body is optional.
   Allocate the number as the numeric maximum plus one over
   `cac rumor list --include-archived`.

   ```bash
   cac rumor create r001-cache-wheels --summary "Cache wheel builds in CI" --origin "Retro, sprint 12" --body-file "notes/rumor.md"
   cac rumor list --status open
   cac rumor get r001
   ```

2. **Refine** an open rumor. Update replaces the body, summary and origin
   together:

   ```bash
   cac rumor update r001 --summary "Cache wheel builds in CI" --origin "Retro, sprint 12" --body-file "notes/rumor.md"
   ```

3. **Triage on planning.** Rumors captured on different branches can arrive
   with the same number. Renumber collisions first; this works only for open or
   dismissed rumors, because a promoted rumor's number is already settled. Then
   either promote each rumor to a boss, or dismiss it with a reason.
   Promotion takes two steps: create or refine the boss, then link the rumor to
   it. The boss must be unassigned and `proposed` or `available`, and many
   rumors may share one boss. The link is stored only on the rumor; the boss
   record isn't changed.

   ```bash
   cac rumor renumber r001-cache-wheels r004-cache-wheels
   cac boss create b007-faster-ci --summary "Faster CI." --body-file "notes/goal.md"
   cac rumor promote r004 b007 --message "Part of the CI goal"
   cac rumor dismiss r002 --message "Superseded by the new build system"
   ```

4. **Undo or retire.** `cac rumor reopen r004 --message "..."` returns a
   promoted or dismissed rumor to open and clears its boss link.
   `cac rumor archive r002` retires a promoted or dismissed rumor read-only.
   There is no delete.

Similar rumors are never merged automatically, because repetition is a signal.
Every transition message is kept in the rumor's `history`. Rumors are
searchable with `cac index search PHRASE --type rumor`, and every command has a
matching `rumor_*` MCP tool. world-planner does the planning-side triage, and
any skill except wanderer can capture.

### Record decisions as rulings

A ruling records a decision you, the Game Master, confirmed while work was
happening: an answer to an open question, a choice between plans, or your
reason for overriding a reviewer's rejection. A rumor captures what you might
do; a ruling captures what you decided. Whether a decision matters beyond its
moment is often clear only in hindsight, so capture freely and judge later.

1. **Capture** it during an open campaign. Name it for the campaign and the
   encounter where the decision was made, plus a slug: `c012-e003-cache-keys`.
   A nonzero encounter number must be an existing encounter in that campaign;
   use `e000` for a campaign-level decision. The campaign must be `open`
   (a reactivated campaign counts). With no open campaign, capture a rumor
   instead. Rulings have no number of their own, so there is nothing to
   allocate, but the name must not be used by any live or archived ruling.

   ```bash
   cac ruling create c012-e003-cache-keys --summary "Key caches by lockfile hash" --origin "Developer, encounter review" --body-file "notes/ruling.md"
   cac ruling list --status recorded
   cac ruling get c012-e003-cache-keys
   ```

   A recorded ruling can be edited; update replaces the body, summary and
   origin together with `cac ruling update`.

2. **Triage on planning.** Every recorded ruling shows up in prime until it is
   triaged. With hindsight, either canonize it, after making the lore, region or
   world changes you approve, or note it with the reason no change is needed. Both
   take a narrative, and a superseded ruling is noted with a narrative naming
   its successor.

   ```bash
   cac ruling canonize c012-e003-cache-keys --message "Added lore cache-keys"
   cac ruling canonize c012-e005-ci-region --message "Documented the ci region's runner path"
   cac ruling note c012-e000-release-order --message "One-off sequencing choice"
   ```

3. **Undo or retire.** `cac ruling reopen NAME --message "..."` returns a
   canonized or noted ruling to recorded. `cac ruling archive NAME` retires a
   canonized or noted ruling read-only, independently of its campaign. There is
   no delete.

Rulings are searchable with `cac index search PHRASE --type ruling`, and every
command has a matching `ruling_*` MCP tool. campaign-manager captures rulings
as you confirm decisions, and world-planner triages them.

### Send out a wanderer

A wanderer is a tightly scoped, mostly autonomous job that your agent runs
outside any campaign, such as looking for documentation that no longer matches
the code. It works in its own Git worktree, logs the run as a travel, and offers
what it finds as quests. You need a Git remote, because each run ends by pushing
its branch and opening a pull request.

1. **Define** it. Wanderer definitions change in a planning session or a campaign
   encounter, so ask your agent there:

   > Use the world-manager skill to help me define a wanderer that checks our
   > documentation against the code.

   The definition names at least one existing region, which limits where the
   wanderer may go, and has five sections: Purpose, Process, Changes Allowed,
   Tools and Techniques Allowed, and Outcome. A new wanderer starts disabled. The
   equivalent commands are:

   ```bash
   cac wanderer create documentation-check --region docs --summary "Find stale documentation." --body-file "notes/wanderer.md"
   cac wanderer enable documentation-check
   cac wanderer get documentation-check
   ```

2. **Integrate** the definition into your merge target. The wanderer's worktree
   is created from there, so it must hold the definition first.

3. **Set it up**, once:

   > Set up wanderer documentation-check.

   Your agent creates a long-lived worktree on branch
   `wanderer-documentation-check` and bootstraps it.

4. **Run it**, as often as you like. Start a new agent session in the wanderer's
   worktree, not in your main checkout, and ask:

   > Run wanderer documentation-check.

   That request covers one run, up to opening its pull request. A run never
   merges, and it stops if its previous pull request is still open.

5. **Merge** the pull request with a merge commit. Never squash or rebase it, or
   the next run will stop. You can do this while a campaign is open.

6. **Triage** the quests in your next planning session, exactly like rumors:

   ```bash
   cac quest list --status open
   cac quest get q001
   cac quest promote q001 b008 --message "Part of the documentation goal"
   cac quest dismiss q002 --message "Intentional difference"
   cac quest archive q002
   ```

A wanderer can keep a memory of up to 1,000 characters, which each run may
replace to leave notes for the next one. `cac travel list` and `cac travel get
NAME` show the run logs. Every command has a matching `wanderer_*`, `quest_*` or
`travel_*` MCP tool. Authorization, stop conditions and recovery are in
`cac docs get wanderer-guide`.

### Discover the next goal

`cac boss candidates` (MCP: `boss_candidates`) answers "what could we work on
next?" It returns a read-only JSON page of summaries, eligibility, prerequisite
states and integrity diagnostics. When the result has a `next_cursor`, continue
with `cac boss candidates --cursor TOKEN`.

How to read it:

- **Eligible**: available, unassigned, every direct prerequisite vanquished, and
  a sound reachable graph.
- **`not_ready`**: still proposed.
- **`blocked`**: available, but prerequisites are not yet satisfied.
- Assigned, retired and archived goals are excluded as roots, but an archived
  vanquished prerequisite still counts as satisfied.
- Counts distinguish an empty collection from one where every goal is blocked
  or not ready. Check `healthy` and the diagnostic/omission fields before
  treating the inventory as sound.
- Numeric order is not priority.

Discovery omits bodies and bounds its explanation lists, so hydrate anything you
want to read with `cac boss get` or `cac campaign get`. It doesn't select work,
and it can't prove a goal's implementation merged; confirm integration through
your normal Git workflow.

### Use short references

Wherever an existing record is expected, numbered records accept short refs:
`b001`, `c001`, `r001`, `q001` and `c001/e001`. A bare `e001` uses the explicit or active
campaign. For example:

```bash
cac boss get b001
cac campaign get c001
cac encounter get c001/e001
cac encounter list --campaign c001
cac rumor get r001
cac quest get q001
cac boss assign-dependency b002 b001
```

- Rulings, wanderers and travels have no short refs; use their full names.
- A qualified encounter ref carries its own campaign, even when another campaign
  is active. A conflicting explicit campaign is an error.
- Live and archived records both resolve. Duplicate numeric IDs are ambiguous;
  use full canonical names to inspect colliding records.
- Results include identity metadata: canonical names and usable refs, or null
  with a reason. Lists keep canonical items with parallel identities, and
  candidates include identity in their bounded JSON.
- Create names stay literal: `cac boss create b001-new-goal ...` creates exactly
  that name and never expands into an existing record. Newly written
  dependencies use canonical names.
- Resolution never allocates, renames, discovers Git branches, migrates, or
  assigns campaigns.

Exact grammar, legacy-name precedence, context rules, operation coverage and
response budgets are in `cac docs get tool-reference`.

### Pursue a boss with a campaign

The recommended flow, which the skills walk through with you:

1. **Plan.** Publish goal planning into the configured merge target. Confirm the
   goal is eligible and its prerequisites are integrated, and allocate an unused
   campaign number.
2. **Select.** On the campaign's assignment branch, write tactical notes and
   promote the boss into a draft campaign:

   ```bash
   cac boss assign-campaign b001 c001-planning --body-file "notes/campaign.md"
   cac campaign get c001
   ```

   Promotion creates a draft with reciprocal links; it doesn't open the campaign
   or create encounters. Select every boss you want before opening the campaign:
   after it opens, membership can only grow, by adopting more ready bosses with
   `cac campaign adopt-bosses` while the campaign is open or paused and has never been
   reactivated. To pursue several bosses together, create the campaign
   with a repeated `--boss` option:

   ```bash
   cac campaign create c002-planning-docs --boss b003 --boss b004 --body-file "notes/campaign.md"
   ```

3. **Execute.** Integrate the accepted registration, then open the campaign on
   its exact-name execution branch once you have authorized it. A bossless
   campaign may skip registration. Each encounter still gets its own review,
   open and completion approvals, and work is verified before its outcome is
   recorded.
4. **Finish.** Completion vanquishes every selected boss. Abandonment releases
   them for a new campaign while keeping the old campaign's history.

The [Branching Guide](../packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md)
covers the local-merge and hosted-PR paths, both subject to repository policy.

**Review feedback.** To address feedback on a completed, unarchived campaign,
reopen it:

```bash
cac campaign reactivate c001 --message "Address PR feedback"
```

Earlier closing entries and completed encounters remain intact. Create new
follow-up encounters, then verify and complete again before integration.

**Archiving.** On synchronized planning, archive integrated terminal campaigns;
this archives their current bosses and terminal encounters together. Archiving
an abandoned old attempt never changes a boss that was reassigned.

**Deletion.** A campaign can be deleted only when its `bosses` list (current or
historical membership) is empty and no boss claims it. Archiving does not
protect a bossless campaign. Deletion is never a rollback or renumbering
shortcut.

**Discoveries.** Capture ideas that come up during execution as rumors (see
"Capture ideas as rumors" above). Capturing a rumor never expands the
campaign's scope.

**MCP and recovery.** `boss_assign_campaign` and `campaign_reactivate` provide
MCP parity. Retrying the same current assignment is read-only and never replaces
campaign content. Inconsistent ownership fails with diagnostics, and recovery
failures identify residual records for explicit repair. These operations use
local records only, with no automatic Git, merge verification, allocation, or
record migration.
