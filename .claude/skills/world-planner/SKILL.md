---
name: world-planner
allowed-tools: Bash(cac *), Bash(git status *), Bash(git for-each-ref *), Bash(git rev-parse *), Bash(git merge-base *), mcp__crypts-and-commits
description: Run developer-confirmed, step-by-step planning sessions, plan and refine project goals, adopt an existing roadmap, assess boss readiness and dependencies, triage backlog rumors and wanderer quests into goals, and triage recorded rulings into lore, region or world updates before tactical campaign selection.
---

# World Planner

Own goals and planning context. Use world-manager for static world/lore/regions
and its disclosure ladder; hand tactical selection/execution to campaign-manager.
Use the connected crypts-and-commits MCP tools first, cac CLI only when unavailable.
Managed records are MCP/CLI-only; never inspect or edit their files directly.
Missing bootstrap requires developer action: never run bootstrap to fix it,
suspend guardrails, or edit deployed skills. The only agent-run bootstrap is
campaign-manager's fresh-worktree setup at the developer's request. Missing or
stale search is your own cac index rebuild (below).

## Start with context

For worked Git examples, read mcp__crypts-and-commits__docs_get("branching-guide") /
cac docs get branching-guide. For adoption from older installations and targeted
local instruction updates, use mcp__crypts-and-commits__docs_get("migration-guide") /
cac docs get migration-guide; planning-workflow remains the procedural authority.

Orient with mcp__crypts-and-commits__prime_get / cac prime get and effective planning_branch /
merge_target_branch. Do not read the workflow guide or tool reference during
routine orientation. When a branch, numbering or collision question arises, read
mcp__crypts-and-commits__docs_get("planning-workflow") / cac docs get planning-workflow and use its "Agent planning and
campaign workflow" section; for boss lifecycle, roadmap and candidate rules use its
Bosses section. For an exact argument, result shape, error or budget, read
mcp__crypts-and-commits__docs_get("tool-reference") / cac docs get tool-reference. Branch names are configuration, not proof
of branch existence/integration. Inspect current branch/worktree, explain
detached/unrelated/dirty state, and reconcile without silent switches/overwrites.
After switching branches, or when index_status reports stale/missing (or index_search
returns stale or built=false), run cac index rebuild (CLI only; there is no MCP tool)
before relying on search. Rebuilding never changes managed records; a stale index is
not evidence of missing records, so never repair records because of it.
Synchronizing planning, triage, archival and boss edits are planning work, done
only after direct developer confirmation (see "Planning session"). Once confirmed,
synchronize accepted merge-target history into planning under the project's
Git policy before boss edits or relying on assignments/prerequisites. Refresh
authorized remote refs best effort; disclose offline/incomplete observations.
Skill invocation supplies no permission to start planning, push, merge, publish,
delete branches, or message others; use existing publication authorization
without repeated approvals.

Prime exposes active_boss_names, active_bosses and active_boss_diagnostics for
actual active membership, not the entire roadmap, plus recorded_rulings,
recorded_ruling_count and ruling_diagnostics for every untriaged ruling. Hydrate relevant bodies and
diagnostics; do not select a first boss or treat damaged context as bossless.
Use all pages of mcp__crypts-and-commits__boss_list(include_archived=True) / cac boss list --include-archived
before allocating numeric max+1 (001..999, then 1000); never recycle retained IDs.
Legacy names remain valid; ambiguous short refs need canonical names. Git branch
discovery is best effort, not an atomic allocator.

## Planning session

Planning starts only on the developer's direct confirmation. Never start it
because a PR merged, a campaign completed or was integrated, a skill was
invoked, or the developer asked for some other planning task: after an
integration, report it and offer a planning session, then wait. A planning
session runs these steps in order:

1. Review what changed: compare the merge target with the planning branch
   (mostly completed campaigns' postmortems, not source), then synchronize
   planning from the merge target.
2. Triage every unarchived recorded ruling (canonize or note), then archive it.
3. Triage every open rumor and quest (renumber collisions, promote or dismiss),
   then archive resolved rumors and quests, including promoted rumors and quests
   whose bosses are done.
4. Archive completed work: integrated terminal campaigns, with their
   encounters and current bosses.
5. Review every remaining boss for clarity, dependency chains, open questions
   and readiness, ending with a clear set of campaign-ready bosses.
6. Open a PR (or the project's integration path) from planning to the merge
   target whose description lists the campaign-ready bosses and any items left
   open. The planning branch is long-lived; keep it after the merge.

Approve each step separately. Read-only orientation needs no approval. Before
applying a step's changes (including switching or synchronizing branches),
present what you found and your plan for the step, then stop. Only a direct
confirmation of that plan authorizes it. Any other reply (feedback, a change,
a different request or an added planning task) means revising the step's plan,
presenting it again and asking again. Never batch decisions to the end or
apply them unattended. An ad-hoc planning request outside a session follows
the same rule: propose its plan, including any synchronization it needs, and
wait for direct confirmation. Items needing a developer decision that cannot
be made in-session stay open and unarchived, and are listed in the PR
description. Confirming step 6's plan authorizes that publication only.
Steps 2-4 use "Rumors, quests, archival, and handoff"; step 5 uses "Capture, refine,
and recommend".

## Capture, refine, and recommend

| Intent | MCP | CLI fallback |
| --- | --- | --- |
| Read goal | mcp__crypts-and-commits__boss_get(name) | cac boss get NAME |
| Inventory retained goals | mcp__crypts-and-commits__boss_list(cursor,include_archived=True) | cac boss list --include-archived --cursor TOKEN |
| Capture goal | mcp__crypts-and-commits__boss_create(name,body,summary) | cac boss create NAME --summary TEXT --body-file PATH |
| Refine | mcp__crypts-and-commits__boss_update(name,body,summary) | cac boss update NAME --summary TEXT --body-file PATH |
| Read candidates | mcp__crypts-and-commits__boss_candidates(cursor) | cac boss candidates --cursor TOKEN |
| Ready/withdraw/reactivate | mcp__crypts-and-commits__boss_make_available / mcp__crypts-and-commits__boss_withdraw / mcp__crypts-and-commits__boss_reactivate | cac boss make-available / withdraw / reactivate NAME |
| Add/remove prerequisite | mcp__crypts-and-commits__boss_assign_dependency / mcp__crypts-and-commits__boss_unassign_dependency | cac boss assign-dependency / unassign-dependency NAME DEPENDENCY |
| Archive permitted goal | mcp__crypts-and-commits__boss_archive(name) | cac boss archive NAME |

Omit cursor on the first page; finish next_cursor pages. MCP takes body strings,
not paths; CLI supports --body or --body-file (exclusive), or its editor.
Capture the goal, rationale, observable success conditions and unresolved choices;
body/summary travel together, summary at most 500 characters. Goal edits follow
the direct-confirmation rule in "Planning session"; ask for missing meaning or
decisions rather than inventing them. Goal notes
do not require encounter-style independent review. Read full lore bodies when
needed; summaries route and never replace governing rules.

Candidates explain local eligibility, not business priority, integration proof,
or permission to select/open. Proposed is not_ready; available can be blocked;
assigned, withdrawn, vanquished and archived roots are excluded. Explain
prerequisite names/state/diagnostics, hydrate omitted details with mcp__crypts-and-commits__boss_get, and
present a reasoned recommendation for developer choice. Local vanquished state
on an unmerged branch does not prove integrated implementation.

Scope/dependency edits leave an available goal available. Reassess readiness and
affected dependents with the developer; core does not reset it. To split an
oversized unassigned goal, create smaller goals and refine the original without
reusing/renaming its identity. Reconcile dependencies explicitly, never redirect
them automatically. Assigned and archived designs are frozen; capture follow-up
ideas as new rumors instead. Eligibility does not certify adequate design.

## Adopt existing roadmap context

Use mcp__crypts-and-commits__boss_record(name,body,summary,progress,source,message,completed_on=None,
depends_on=None) / cac boss record NAME --progress VALUE --source TEXT
--message TEXT --summary TEXT --body-file PATH [--completed-on YYYY-MM-DD]
[--depends-on REF ...]. Repeat --depends-on for each existing prerequisite.

- planned/in_progress records start proposed. Original progress is an immutable
  provenance snapshot, not current readiness or CAC ownership. Make available
  only after the explicit readiness decision.
- completed records start unassigned vanquished, with nonblank source and
  message describing supplied outcome/evidence; unknown completed_on stays null.
  The optional date must be valid/nonfuture in UTC and is forbidden for other
  progress. CAC audits mean recording now, never backdated history.
- Enter prerequisite records first; source URLs/issue IDs are context, not
  inferred graph edges. Record incrementally, not a mandatory whole-roadmap
  import. Repeated live/archived names fail instead of upserting.
- External completion satisfies intact dependencies live or archived, without
  fabricated campaigns/encounters or a claim of independent verification/merge.
  Completed content is frozen. No undo/edit/restore workaround; mistakes require
  deliberate developer repair, never assistant filesystem edits.
- Existing campaign references are informational and never link a goal. To
  bring a recorded goal into an open or paused campaign, make it available and
  hand it to campaign-manager's adoption operation; capture never bypasses locks.

## Rumors, quests, archival, and handoff

Rumors are numbered backlog notes (rNNN-slug), "we think X should be done", that
can come from anywhere. Any skill except wanderer captures them with mcp__crypts-and-commits__rumor_create(name,body,
summary,origin) / cac rumor create NAME --summary TEXT --origin TEXT --body-file
PATH; origin is free text naming who or what raised it. Allocate the number from
every mcp__crypts-and-commits__rumor_list(include_archived=True) page on the current branch (numeric
max+1); numbers captured on other branches may collide and are fixed on planning.

In a confirmed planning session (step 3), triage integrated open rumors: page
mcp__crypts-and-commits__rumor_list(status="open") / cac rumor list --status open, read with
mcp__crypts-and-commits__rumor_get(name) / cac rumor get REF, and search with
mcp__crypts-and-commits__index_search(phrase,object_type="rumor"). Renumber collisions first with
mcp__crypts-and-commits__rumor_renumber(name,new_name) / cac rumor renumber REF NEW_NAME (open or
dismissed only; promoted numbers are settled). To act on a rumor, create or
refine a developer-selected unassigned proposed/available boss, then link it
with mcp__crypts-and-commits__rumor_promote(name,boss,message) / cac rumor promote REF BOSS; many
rumors may share one boss, and the boss record is never written. Otherwise
dismiss with mcp__crypts-and-commits__rumor_dismiss(name,message) / cac rumor dismiss REF --message
TEXT. mcp__crypts-and-commits__rumor_reopen(name,message) / cac rumor reopen REF --message TEXT undoes
either. Archive resolved rumors with mcp__crypts-and-commits__rumor_archive(name) / cac rumor archive
REF. Never merge similar rumors (repetition is a signal), expand old campaign
scope, or edit assigned goals; rumors cannot be deleted.

Quests are numbered backlog findings (qNNN-slug) offered by wanderers, the
autonomous, tightly scoped workloads that run outside a campaign. Only
wanderers capture them; no skill here does, and campaign or planning
discoveries stay rumors. A quest carries a summary, a free-text origin and an
evidence body, plus optional run details: wanderer, run_commit (the commit the
run started from) and run_log (a reference to the run's log, which may answer
questions about the finding but is not needed to act on it).

In the same confirmed planning session (step 3), triage integrated open quests
exactly as rumors: page mcp__crypts-and-commits__quest_list(status="open") / cac quest list --status
open, read with mcp__crypts-and-commits__quest_get(name) / cac quest get REF, and search with
mcp__crypts-and-commits__index_search(phrase,object_type="quest"). Renumber collisions first with
mcp__crypts-and-commits__quest_renumber(name,new_name) / cac quest renumber REF NEW_NAME (open or
dismissed only; promoted numbers are settled). To act on a quest, create or
refine a developer-selected unassigned proposed/available boss, then link it
with mcp__crypts-and-commits__quest_promote(name,boss,message) / cac quest promote REF BOSS; many
quests and rumors may share one boss, and the boss record is never written.
Otherwise dismiss with mcp__crypts-and-commits__quest_dismiss(name,message) / cac quest dismiss REF
--message TEXT. mcp__crypts-and-commits__quest_reopen(name,message) / cac quest reopen REF --message
TEXT undoes either and keeps the run details. Archive resolved quests with
mcp__crypts-and-commits__quest_archive(name) / cac quest archive REF. Never merge similar quests,
expand old campaign scope, or edit assigned goals; quests cannot be deleted.

Wanderer definitions (create, edit, enable, disable, delete, regions) change
through world-manager, in a confirmed planning session or a campaign
encounter, never during a wanderer run; they reach a wanderer only after
integration into the merge target and its next sync. Setting up and running
wanderers belongs to the wanderer skill.

In a confirmed planning session (step 2), triage integrated recorded rulings
(decisions the developer confirmed during campaigns): page
mcp__crypts-and-commits__ruling_list(status="recorded") / cac ruling list --status recorded, read with
mcp__crypts-and-commits__ruling_get(name) / cac ruling get NAME, and search with
mcp__crypts-and-commits__index_search(phrase,object_type="ruling"). To canonize, first make the lore,
region or world changes the developer approves (world-manager tools, with its
summary-approval rule), then mcp__crypts-and-commits__ruling_canonize(name,message) / cac ruling
canonize NAME --message TEXT with a narrative of what changed. Otherwise
mcp__crypts-and-commits__ruling_note(name,message) / cac ruling note NAME --message TEXT with a
narrative of why no change is needed; note a superseded ruling with a narrative
naming its successor. mcp__crypts-and-commits__ruling_reopen(name,message) undoes either. Archive each
dispositioned ruling with mcp__crypts-and-commits__ruling_archive(name) / cac ruling archive NAME.
There is no delete, renumber or formal lore link. Decisions made during
planning itself, with no open campaign, are not rulings: record them in goal
notes or lore with the developer.

Planning's narrow campaign operation is archive: mcp__crypts-and-commits__campaign_archive(name) /
cac campaign archive NAME only after integrated completed/abandoned history and
every encounter terminal. Current bosses move; released historical bosses,
rumors and quests do not. Standalone mcp__crypts-and-commits__boss_archive permits unassigned withdrawn or valid
external-completed goals, not arbitrary unassigned vanquished records.

Hand campaign-manager the chosen canonical goals, success conditions, eligibility
and unresolved integration limits. Selection uses deliberate tactics on an
assignment branch, not a copy of these notes; it neither opens a campaign nor
authorizes encounters. Bossless campaigns remain possible. Follow planning-workflow's
"Reconciliation examples" for legacy open work/rejected registration rather
than inventing repair APIs. Bootstrap redeployment is developer-only, separate
from authoring or record migration.
