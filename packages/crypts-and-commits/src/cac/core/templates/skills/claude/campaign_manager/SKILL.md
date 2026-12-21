---
name: campaign-manager
allowed-tools: Bash(cac *), Bash(git status *), Bash(git for-each-ref *), Bash(git rev-parse *), Bash(git merge-base *), Bash(git switch -c *), Bash(git switch -- *), Task, mcp__crypts-and-commits
description: Select goals into tactical campaigns, manage campaign execution and review fixes, and draft, independently review, execute, and close encounters with the required developer approvals.
---

# Campaign Manager

Own tactical commitment and execution. world-planner owns goal planning/readiness,
roadmap adoption, integrated rumor and quest triage and planning-side archival;
world-manager owns static context and the disclosure ladder. Use connected
crypts-and-commits MCP tools first, cac CLI only when unavailable. Managed records
are MCP/CLI-only, never direct filesystem inspection/repair. Bootstrap is
developer-only, with one exception: a fresh worktree you create (below). Never
run it to fix missing bootstrap, disable guardrails, or edit deployed skill
copies. Missing or stale search is your own cac index rebuild (below).

## Orient and reconcile the branch

For worked Git examples, read mcp__crypts-and-commits__docs_get("branching-guide") /
cac docs get branching-guide. For adoption from older installations and targeted
local instruction updates, use mcp__crypts-and-commits__docs_get("migration-guide") /
cac docs get migration-guide; development-workflow remains the procedural authority.

Start with mcp__crypts-and-commits__prime_get / cac prime get and world-manager's disclosure ladder.
Use active_boss_names, active_bosses and active_boss_diagnostics for all selected
goals. Hydrate missing/truncated bodies and integrity diagnostics; never choose
a first-boss alias or treat broken membership as bossless. Prime's
recorded_rulings (summaries, with recorded_ruling_count and ruling_diagnostics)
are untriaged developer decisions: respect them during execution and hydrate
with mcp__crypts-and-commits__ruling_get(name) when relevant. Encounter lists remain
on demand. Full-text mcp__crypts-and-commits__index_search can find encounter text; it is not a dedicated
encounter graph/discovery API or a complete retained-allocation inventory.

Do not read the workflow guide or tool reference during routine orientation.
When a procedural question arises (configured planning/merge-target branches,
numbering, collision checkpoints, reconciliation), read mcp__crypts-and-commits__docs_get("development-workflow") /
cac docs get development-workflow and use its "Agent planning and campaign workflow" section;
for lifecycle guards use its Campaign, Encounter and Promotion and campaign coupling
sections. Goal design and roadmap details live in planning-workflow. For an exact
argument, result shape, error or budget, read mcp__crypts-and-commits__docs_get("tool-reference") /
cac docs get tool-reference. Check Git branch/worktree,
dirty changes and detached HEAD before mutations. Explain mismatches and reconcile
without silently switching/overwriting; endpoints remain branch-agnostic.
After switching branches, or when index_status reports stale/missing (or index_search
returns stale or built=false), run cac index rebuild (CLI only; there is no MCP tool)
before relying on search. Rebuilding never changes managed records; a stale index is
not evidence of missing records, so never repair records because of it.
For authorized local branch setup use git switch -c NAME BASE or git switch -- NAME;
these declarations do not authorize force/discard options. Use existing authorization without repeat prompts. Invoking this skill does not
authorize publication, pushing/merging, destructive cleanup, or messages to others.

## Create a worktree

Only when the developer asks for a new linked worktree, follow "Create a worktree" in
mcp__crypts-and-commits__docs_get("branching-guide") / cac docs get branching-guide, from the new worktree's root:

1. git worktree add -b NAME PATH BASE from the base the developer names; record
   path, branch and commit.
2. Install its own environment (for example uv sync --locked) and confirm the
   interpreter resolves inside the worktree.
3. Run cac bootstrap init there yourself. This is the only bootstrap you may run:
   a fresh linked worktree you created in this session at the developer's request.
   Never bootstrap the primary checkout; scratch, test or temporary directories;
   to repair a missing or broken sourcebook; or to redeploy edited templates.
   Report any tracked skill-copy changes it makes instead of adopting them.
4. Run cac index rebuild, then cac index status (expect fresh).
5. Tell the developer to start a new Claude Code session rooted at the worktree;
   this session keeps its own checkout's MCP server. Verify isolation there from
   checkout-local evidence, not identical shared text.

## Allocate, select, and register

1. Inventory every mcp__crypts-and-commits__campaign_list(include_archived=True) page / cac campaign list
   --include-archived [--cursor TOKEN], plus known local/remote campaign branch
   names. A branch reserves its c number without a committed record; the matching
   cNNN-slug-assignment/cNNN-slug pair counts once. Choose numeric max+1, 001..999
   then 1000, never lexical/time/search order or a partial page. Disclose missing
   remote refresh/integration evidence; do not infer no collision from offline refs.
2. For developer-selected goals, hydrate mcp__crypts-and-commits__boss_get and mcp__crypts-and-commits__boss_candidates /
   cac boss get / cac boss candidates. Confirm every goal available, unassigned,
   eligible and graph/link-consistent. Order is not business priority or approval.
   Selecting a prerequisite with its incomplete dependent does not satisfy it.
   If goals need refinement, hand back to world-planner rather than editing frozen
   design or inventing eligibility. Roadmap provenance is an original snapshot.
3. Craft tactical content addressing all selected goals and success conditions.
   Create the assignment branch from synchronized merge target under project Git
   policy; mcp__crypts-and-commits__campaign_create(name,body,bosses=[...]) registers the draft and links.
   mcp__crypts-and-commits__boss_assign_campaign(name,campaign_name,body) is the single-goal convenience.
   Exact single-goal retries preserve an existing group's membership/tactics.
   Inspect atomic/recovery errors; never publish a partial assignment.
4. Integrate the assignment registration before execution through the project's
   PR/direct-merge process. Create cNNN-slug from accepted registration/merge target;
   if starting from the assignment branch, reconcile accepted registration first.
   A bossless campaign can skip registration and start on cNNN-slug with the same
   allocation checks. Selection does not open a campaign or create encounters.
5. Open only with authorization on the matching execution branch. Under the
   recommended workflow main/planning have no open campaign; paused work remains
   on execution. These are skill guidance, not endpoint gates or mandatory CI/PR
   hosting. Custom configured branch names apply.

Check logical collisions at creation, after integrating another branch (pull,
merge/rebase), and before completion for implementation integration; repeat after
review fixes. Inspect numeric IDs/names, encounter IDs within this campaign, and
reciprocal ownership for every boss. A clean Git merge can still contain logical
collisions. Reconcile manually, not by silent renumbering/branch deletion or direct
managed-file edits. Existing unnumbered history remains valid.

## Campaign operations

| Intent | MCP | CLI fallback |
| --- | --- | --- |
| Read | mcp__crypts-and-commits__campaign_get(name) | cac campaign get NAME |
| List with status/identities | mcp__crypts-and-commits__campaign_list(cursor,include_archived=False) | cac campaign list [--include-archived] [--cursor TOKEN] |
| Create tactical draft | mcp__crypts-and-commits__campaign_create(name,body,bosses=None) | cac campaign create NAME [--boss REF ...] --body-file PATH |
| Single-goal selection | mcp__crypts-and-commits__boss_assign_campaign(name,campaign_name,body) | cac boss assign-campaign BOSS CAMPAIGN --body-file PATH |
| Replace entire draft membership | mcp__crypts-and-commits__campaign_set_bosses(name,bosses,message) | cac campaign set-bosses NAME [--boss REF ...] --message REASON |
| Adopt goals into open/paused campaign | mcp__crypts-and-commits__campaign_adopt_bosses(name,bosses,message) | cac campaign adopt-bosses NAME --boss REF [--boss REF ...] --message REASON |
| Edit tactics | mcp__crypts-and-commits__campaign_update(name,body) | cac campaign update NAME --body-file PATH |
| Open/pause | mcp__crypts-and-commits__campaign_open / mcp__crypts-and-commits__campaign_pause | cac campaign open / pause NAME |
| Complete/abandon | mcp__crypts-and-commits__campaign_complete / mcp__crypts-and-commits__campaign_abandon | cac campaign complete / abandon NAME --message TEXT |
| Reopen for pre-merge fixes | mcp__crypts-and-commits__campaign_reactivate(name,message) | cac campaign reactivate NAME --message REASON |
| Delete unreferenced bossless campaign (no encounters/rulings) | mcp__crypts-and-commits__campaign_delete(name) | cac campaign delete NAME |
| Archive integrated terminal history | mcp__crypts-and-commits__campaign_archive(name) | cac campaign archive NAME |

MCP body arguments are strings. CLI --body and --body-file conflict; absent both,
editor behavior applies. Repeat --boss per member; omitted bosses creates bossless,
and no --boss on set-bosses clears the set. Draft replacement requires a reason
and valid reciprocal retained members; same-set requests are read-only. After
opening, membership only grows: an open or paused campaign that was never
reactivated can adopt eligible goals (same eligibility as selection) with a
reason, keeping every member; all-member requests are read-only. Reactivated,
closed and archived membership is locked. Assigned boss designs remain frozen;
campaign body text cannot change links. Zero/one/many goals have no primary boss.

Only one campaign can be open in the checkout. Pause/complete/abandon fail with
open encounters; archive also requires every encounter completed/abandoned.
Completion needs a postmortem and achieves every selected goal. Abandonment
needs a reason, releases all current boss links and retains historical membership.
Closed bodies lock; mcp__crypts-and-commits__campaign_reactivate with a reason reopens only unarchived
completed campaigns for pre-merge review fixes. Keep membership and earlier Logs,
draft new follow-up encounters (completed encounters never reopen), verify and
recomplete before integration. Post-merge new scope goes back to planning.
After integrating into the merge target, report it and offer a planning session;
never start one (switch to or synchronize planning, triage, archive) without the
developer's direct confirmation. Integration and completion are not confirmation.
No campaign completion/push/merge is implied by completing one encounter.

Deletion is not unconditional: a non-empty bosses list (current or historical
membership), a reverse boss claim, any of its encounters (live or archived) or
any ruling naming it (live or archived) blocks it, and the error lists every
referrer; archiving does not protect a bossless campaign. MCP has no interactive deletion prompt; CLI
can prompt or accept --yes, without bypassing core guards. Do not use deletion
as a rollback/renumber shortcut. world-planner archives integrated terminal history
in a developer-confirmed planning session: current bosses move; released/reassigned
goals, rumors and quests stay untouched.

## Discoveries and unusual handoffs

Capture discoveries as standalone rumors with mcp__crypts-and-commits__rumor_create(name,body,summary,
origin) / cac rumor create NAME --summary TEXT --origin TEXT --body-file PATH,
numbered rNNN-slug from every mcp__crypts-and-commits__rumor_list(include_archived=True) page on this
branch (numeric max+1). Origin is free text, such as this campaign/encounter or
whoever raised it. Capturing never edits assigned bosses or expands execution
scope; only open rumors can be edited, with mcp__crypts-and-commits__rumor_update(name,body,summary,
origin). Numbers that collide after integration are renumbered on planning.
Triage (promotion, dismissal, renumbering, archival) belongs to world-planner;
rumors are never deleted. Campaign discoveries are always captured as rumors,
never as quests: quests are offered only by wanderers, and world-planner
triages them.

Wanderer definitions (create, edit, enable, disable, delete, regions) change
through world-manager within an encounter (for example one building the
tooling a wanderer needs) or in a planning session, never during a wanderer
run; they reach a wanderer only after integration into the merge target and
its next sync. Setting up and running wanderers belongs to the wanderer skill.

Capture rulings. When the developer confirms an answer to an open question or
choice in the open campaign (a boss or encounter open question, a plan choice,
or the reason for a REJECT override), record it in the same exchange with
mcp__crypts-and-commits__ruling_create(name,body,summary,origin) / cac ruling create NAME --summary TEXT
--origin TEXT --body-file PATH. Name it cNNN-eNNN-slug for the open campaign and
current encounter (e000 when none), with a slug unused across every
mcp__crypts-and-commits__ruling_list(include_archived=True) page; rulings are not numbered and take
full names only. Record only what the developer confirmed (decision, context,
consequences), with the developer as origin, and never ask whether it matters
enough: planning judges that in hindsight. Edit only while recorded, with
mcp__crypts-and-commits__ruling_update(name,body,summary,origin). A ruling never replaces the
encounter log or rumors. With no open campaign, capture a rumor instead.
Triage (canonize, note, archive) belongs to world-planner; rulings are never
deleted.

For rejected registration, establish whether it integrated and inspect visible
assignment/execution branches; revise or explicitly abandon, retain useful context
and number reservations. Never publish rejection as acceptance or auto-delete.
For an accepted draft cancelled before execution, abandon with reason on its
execution branch, integrate cleanup, then offer to synchronize planning (only on
direct confirmation). For legacy open
unnumbered work, inspect encounters/local guidance and agree a matching execution
branch, finishing/abandoning open encounters before pausing/closing; preserve
history instead of inventing bosses or bulk renaming. Follow development-workflow's "Reconciliation examples".
Remote/integration uncertainty and failed recovery need explicit reconciliation.

## Encounters

Before choosing the next e number, finish every mcp__crypts-and-commits__encounter_list(campaign=...,include_archived=True)
page / cac encounter list --campaign REF --include-archived [--cursor TOKEN].
Allocate numeric max+1 within that exact campaign, including retained history;
never reuse an ID, rely on update order, or silently resolve duplicate numeric IDs.
Existing canonical/short refs accept archived records; missing/ambiguous context
requires clarification, not guessing. No active campaign means pass campaign
explicitly rather than opening one merely to inspect history.


An encounter is a concrete unit of work within a campaign, in one of two `kind`s, fixed at creation and never changed afterward:

- **`scripted`** (the default) — a plan the agent is expected to execute, with `Requirements`, `Rationale`, `Plan`, and `Verification` sections in its body.
- **`unscripted`** — a record of manual work the developer or the agent already did outside the plan-first flow (direct edits, quick fixes, exploratory changes), captured after the fact so a later session can recover the intent behind it. Only `Requirements` (what was done) and `Rationale` (why) apply — there is no `Plan` or `Verification` to write. Use this kind when asked to record or document a change that's already been made, rather than to plan one.

Both kinds go through the identical status lifecycle below, including the independent-reviewer gate and the three explicit user gates — see "Encounter Lifecycle" for where the two kinds' handling diverges.

### Choosing the campaign

The campaign is **optional** on every encounter tool: when omitted, it defaults to the currently **active** (the single `open`) campaign. Since normal work happens inside the open campaign, you usually don't pass a campaign at all. Pass `campaign` only to act on a *different* campaign.

- If no campaign is open and you don't pass `campaign`, the call fails asking you to open a campaign or pass one explicitly.
- The **mutating** tools (`encounter_create`, `encounter_update`, `encounter_delete`, `encounter_review`, `encounter_open`, `encounter_record_message`, `encounter_complete`, `encounter_abandon`, `encounter_assign_region`, `encounter_unassign_region`, `encounter_assign_dependency`, `encounter_unassign_dependency`) refuse a `campaign` that is `completed` or `abandoned` — you cannot change encounters in a closed campaign.
- The **read** tools (`encounter_get`, `encounter_list`, `encounter_order`) accept any existing campaign, including `completed`/`abandoned` ones, so past work stays inspectable.

In the tool forms below, `campaign` is shown explicitly, but omit it to use the active campaign.

- `mcp__crypts-and-commits__encounter_list(campaign, cursor, include_archived=False)` — list encounter names within a campaign, ordered oldest-updated first (ascending by `updated_on`). CLI fallback: `cac encounter list --help`.
- `mcp__crypts-and-commits__encounter_order(campaign)` — show every campaign encounter in deterministic dependency order, with status and direct dependencies. CLI fallback: `cac encounter order --help`.
- `mcp__crypts-and-commits__encounter_get(name, campaign)` — show an encounter's frontmatter (`status`, `kind`, `regions`) and body. CLI fallback: `cac encounter get --help`.
- `mcp__crypts-and-commits__encounter_create(name, body, campaign, kind)` — create a new encounter. `kind` is optional, defaulting to `scripted`; pass `"unscripted"` to record already-done manual work instead. The campaign must already exist and not be completed/abandoned. CLI fallback: `cac encounter create --help` (`--kind`/`-k`).
- `mcp__crypts-and-commits__encounter_update(name, body, campaign)` — replace an encounter's body. Only works while status is `draft`. CLI fallback: `cac encounter update --help`.
- `mcp__crypts-and-commits__encounter_review(name, message, campaign)` — move `draft` → `reviewed` after a lore review. Requires at least one region already assigned. Message is required and permanently locks the content. CLI fallback: `cac encounter review --help`.
- `mcp__crypts-and-commits__encounter_open(name, campaign, message)` — move `reviewed` → `open` and begin execution. Message is optional. CLI fallback: `cac encounter open --help`.
- `mcp__crypts-and-commits__encounter_record_message(name, message, campaign)` — append a note without changing status. Works while `reviewed` or `open`. CLI fallback: `cac encounter record-message --help`.
- `mcp__crypts-and-commits__encounter_complete(name, campaign, message)` — move `open` → `completed` once verification passes. Message is optional. CLI fallback: `cac encounter complete --help`.
- `mcp__crypts-and-commits__encounter_abandon(name, message, campaign)` — move `draft`, `reviewed`, or `open` → `abandoned`. Not available once `completed`. Message is required. CLI fallback: `cac encounter abandon --help`.
- `mcp__crypts-and-commits__encounter_assign_region(name, region, campaign)` / `mcp__crypts-and-commits__encounter_unassign_region(name, region, campaign)` — an encounter may be assigned to one or more regions. This link is recorded only on the encounter. Only permitted while `draft`. CLI fallback: `cac encounter assign-region --help` / `cac encounter unassign-region --help`.
- `mcp__crypts-and-commits__encounter_assign_dependency(name, dependency, campaign)` / `mcp__crypts-and-commits__encounter_unassign_dependency(name, dependency, campaign)` — change direct prerequisites while the dependent encounter is `draft`. CLI fallback: `cac encounter assign-dependency --help` / `cac encounter unassign-dependency --help`.
- `mcp__crypts-and-commits__encounter_delete(name, campaign)` — remove an encounter only in a mutable campaign and while no other encounter depends on it. CLI fallback: `cac encounter delete --help` (the CLI additionally supports a `--yes`/`-y` confirmation skip; the MCP tool always deletes without prompting).

## Encounter Lifecycle

**`draft`** — the encounter is being documented. For a `scripted` encounter, write the `Requirements`, `Rationale`, and `Plan` sections; leave `Verification` describing how the work will be checked once it's done. For an `unscripted` encounter, write only `Requirements` (what was done) and `Rationale` (why) — there is no `Plan`/`Verification` to write, and the template created by `encounter_create(..., kind="unscripted")` doesn't include those headings. This is the only status in which `mcp__crypts-and-commits__encounter_update` can replace the body. Also assign at least one region (`mcp__crypts-and-commits__encounter_assign_region`) before requesting review — `encounter_review` will refuse to run without one, for either kind.

Region and dependency assignment are both only permitted while an encounter is `draft`, not after it moves to `reviewed`. Dependency assignments must reference a non-abandoned encounter in the same campaign and cannot introduce a self-dependency or cycle. An abandoned existing prerequisite remains an unsatisfied blocker until it is removed or replaced.

### Draft handoff

After drafting an encounter, give the developer a substantive report before asking for approval to launch the independent review. Make the report understandable on its own: the developer should be able to assess the proposed work and decide about review without opening the encounter. Include a link or reference to the full encounter for deeper inspection, and explain:

- **Identity and purpose:** encounter and campaign names, kind, `draft` status, the problem and its motivation, and the intended behavior or outcome. Describe a concrete before/after when it helps establish what success means.
- **Scope and approach:** affected areas and boundaries, the main implementation steps, and significant choices or tradeoffs with the reasons for them. Explain how the changes address the problem, rather than merely listing files or section titles.
- **Risks and decisions:** dependencies, important assumptions, risks, and unresolved questions that could affect scope or readiness. State when there are no unresolved decisions rather than inventing concerns.
- **Verification:** what will be checked, which outcomes demonstrate success, and any known limits of those checks.

For an `unscripted` encounter, explain the work already performed, why that approach was taken, available evidence, and remaining follow-up; do not invent a future Plan or Verification section. After revising a rejected or non-reviewable draft, explain which changes were actually made, why they address the findings, and which concerns remain before requesting renewed review approval. A draft report does not authorize a reviewer or execution.

Use several developed paragraphs or grouped bullets, scaling depth to the work's complexity and uncertainty. Explain why details matter; topic labels alone are insufficient. Do not impose a fixed word count or compress the report into a terse synopsis. Avoid padding, pasting the encounter, or repeating routine details that do not help the decision. Apply this same standard to the review report below.

**`draft` → `reviewed`** — this gate is performed by an **independent, fresh reviewer subagent**, never inline by the agent that authored the draft. An agent reviewing its own draft just re-checks it against the priors that produced it — a rubber stamp — so **do not review the encounter yourself**, whatever its `kind`.

1. **Get the user's explicit approval before spawning.** Do not launch the reviewer subagent just because an encounter reached `draft` — drafting is not itself approval to review. Stop and ask the user directly whether to proceed with the independent review, and wait for an explicit yes. This is a separate approval from the later `reviewed` → `open` approval, and it applies every time this step is reached, including a re-review after a **REJECT**/**NOT-REVIEWABLE** verdict and a follow-up `mcp__crypts-and-commits__encounter_update` — not just the first pass over a fresh draft.
2. **Spawn a fresh reviewer.** Use the `Task` tool with `subagent_type: "general-purpose"` — a fresh agent, **never a fork** (a fork inherits the authoring conversation and reproduces its bias). Hand it the [reviewer prompt template](#reviewer-subagent-prompt-template) below, filling in only the encounter and campaign names. Pass nothing else — no lore, no analysis of your own — so the review stays independent and also tests whether the encounter is self-contained enough to survive a context reset.
3. **Let it review within bounds.** The subagent primes the world and lore, checks the scripted `Plan` or the unscripted `Requirements` and `Rationale`, and runs no mutating operation. It returns findings, a lore verdict, a proposed review message, and exactly one recommended action (**PROCEED**, **REVISE**, or **ABANDON**) with a rationale tied to the findings.
4. **Apply the review outcome from the main thread.** First form your own response to the review. Propose one response to every finding and note, with a reason: change the draft, handle it during execution, record a rumor or ruling, or defer it to planning. Then give your own overall recommendation for the encounter (for example, proceed as written or revise first) with its reason, even when it agrees with the reviewer's. Do this for every outcome, including **PASS-WITH-NOTES** with **PROCEED**; never relay the reviewer's notes and recommendation without your own. Only **PASS-WITH-NOTES** with **PROCEED** where none of your proposed responses changes the draft moves automatically to `reviewed`. For all other outcomes, including any proposed draft change, keep the encounter in `draft`. Report the findings, verdict, and recommendation with its rationale. Explain your proposed responses and overall recommendation, and wait for the developer's direction before editing or abandoning the draft.

   - If the developer directs revision, apply the agreed changes with `mcp__crypts-and-commits__encounter_update`. Explain what changed, why it addresses the findings, and what remains. Return to step 1 and get the user's explicit approval again before spawning a fresh reviewer.
   - If the developer directs abandonment, record their reason with `mcp__crypts-and-commits__encounter_abandon`.
   - If the developer directs proceeding with the unchanged draft after **PASS-WITH-NOTES** with **REVISE** or **ABANDON**, record that passing review and move to `reviewed`. A **REJECT** requires the override below. **NOT-REVIEWABLE** has no override.
   - If you proposed a draft change after **PASS-WITH-NOTES** with **PROCEED** and the developer declines it, record that passing review and move to `reviewed`.

5. **Record the review and report the status.** When authorized to move to `reviewed`, call `mcp__crypts-and-commits__encounter_review(name, message)` with the reviewer's proposed message, verbatim or faithfully transcribed, including the recommendation and rationale. This locks the fixed sections. Report the review outcome and ask separately before opening. Once the sections are locked, record any developer feedback with `mcp__crypts-and-commits__encounter_record_message(name, message)`. Also record there each response you proposed to handle during execution, so it survives the lock.

**GM override (REJECT only).** If the developer explicitly overrides a **REJECT** and gives a reason, run `mcp__crypts-and-commits__encounter_review(name, message)` with the reviewer's findings, recommendation, and rationale verbatim, followed by the override and its reason. Capture the reason as a ruling (see "Capture rulings") and ask separately for opening approval.

### Review handoff

After every independent review, give the developer a substantive report of the review and its practical impact, with the encounter's identity and a link or reference to its full record. Make the reasoning and next decision understandable without requiring the developer to read the encounter or raw reviewer output. Include:

- **Verdict and coverage:** what the reviewer examined, the applicable standards or areas checked, and the limits of the review. Distinguish plan review from verification of implemented work; do not imply coverage or evidence the reviewer did not report.
- **Findings and reasoning:** explain each material finding, its supporting evidence or rationale, and why it matters. Distinguish blockers, actionable notes, and flagged-but-unverified concerns, explicitly saying when none exist. Routine successful lore checks may be grouped; explain consequential checks rather than reproducing an exhaustive checklist.
- **Impact and response:** explain consequences for scope, approach, risks, verification, or readiness and your proposed response to every finding and note (change the draft, handle it during execution, record a rumor or ruling, or defer it to planning), with its reason. Distinguish proposed or recommended responses from revisions, recorded messages, or other actions actually taken. Identify remaining uncertainty and conditions that still need to be satisfied.
- **State and recommendation:** relay the reviewer's recommended action and rationale, give your own overall recommendation with its reason, state the encounter's status and whether its sections are locked, and identify the next decision or approval. Keep your own proposed response distinct from the reviewer's recommendation.

When the outcome leaves the encounter in `draft`, explain the practical options and wait for the developer's direction before changing it. After an approved revision, give the revised draft summary and ask for fresh review approval. When the outcome authorizes `reviewed`, record the review first and ask separately before opening. For `unscripted` encounters, explain the impact on the accuracy of the recorded work and any follow-up needed.

This conversational report supplements the independent reviewer's recorded message; do not replace or rewrite that message with your own report. Expand the explanation of material findings and their consequences as needed for the developer's decision, while preserving the reviewer's meaning and clearly identifying your own recommendations.

#### Reviewer subagent prompt template

Spawn with `subagent_type: "general-purpose"` (fresh, not a fork). Replace `<ENCOUNTER>` and `<CAMPAIGN>`; do not add anything else to the prompt.

```
You are an independent reviewer for a Crypts and Commits (CAC) "encounter" — a
unit of work, either a plan for future work ('scripted' kind) or a record of
work already done outside the plan-first flow ('unscripted' kind). Review it
critically against the project's lore (standards and conventions). You did not
write this encounter; do not assume it is sound, and you are expected to
reject it if it does not hold up.

Encounter: <ENCOUNTER>
Campaign:  <CAMPAIGN>

Prime the context yourself — do not accept any summary of it. Use the
`world-manager` skill if it is available, or call these directly — MCP tools
first, falling back to the equivalent `cac` CLI command only if the MCP
server isn't available in your session:
- `mcp__crypts-and-commits__world_get()` / `cac world get` — read the world summary.
- `mcp__crypts-and-commits__encounter_get(name="<ENCOUNTER>", campaign="<CAMPAIGN>")` /
  `cac encounter get <ENCOUNTER> -c <CAMPAIGN>` — read the encounter and note
  its `kind` and its `regions`. For each region, `mcp__crypts-and-commits__region_get(name=<region>)` /
  `cac region get <region>` for its documented `path`.
- `mcp__crypts-and-commits__prime_applicable_lore(encounter="<ENCOUNTER>", campaign="<CAMPAIGN>")`
  / `cac prime applicable-lore <ENCOUNTER> -c <CAMPAIGN>` — resolve the exact
  enabled lore set that applies (world-assigned union every region this
  encounter is assigned to), returned as `name` + `summary` + `ref` items. The
  result is paged: repeat with `cursor=next_cursor` (CLI `--cursor`) until
  `next_cursor` is null, so no applicable lore is missed. Then, for
  each `ref` returned, `mcp__crypts-and-commits__lore_get(name=ref)` / `cac lore get <ref>`
  to hydrate its full body — the summary is only a routing signal; the body
  is what you check against.

If `kind` is `scripted`, check the `Plan` against each applicable lore item. If
`kind` is `unscripted`, there is no `Plan` or `Verification` — that is expected,
not a defect — so instead check the recorded `Requirements`/`Rationale` (the
intent behind work already done) against each applicable lore item.

Bounded reading surface — you may READ only:
- the encounter body,
- the applicable lore bodies (including any paths or globs the lore names),
- the assigned regions' documented `path`s,
- files the encounter explicitly names.
This bound is an instruction, not a technical sandbox — nothing stops you
reading elsewhere, so honor it deliberately. If you suspect a lore-relevant area
the encounter did NOT cite, FLAG it as unverifiable / possibly out of scope —
do not go read it or reverse-engineer intent from the wider repo. Catching such
sins of omission is valuable; chasing them is not.

Return this and nothing more:
1. Findings — for each applicable lore item, whether the encounter honors it, with
   any conflict or gap. List "flagged but unverified" concerns separately.
2. Verdict — exactly one of:
   - PASS-WITH-NOTES — reviewable and consistent with lore;
   - REJECT — the encounter conflicts with lore;
   - NOT-REVIEWABLE — too underspecified to review within the cited surface. For
     an `unscripted` encounter, an absent `Plan`/`Verification` is never itself
     grounds for this verdict — only vague or missing `Requirements`/`Rationale`
     content is.
3. A proposed one-paragraph `encounter_review` message with the verdict,
   findings, and your recommendation and rationale.
4. Recommended action — end with exactly one action and a short rationale
   tied to the findings:
   - PROCEED — the draft can move forward as written, with any review notes.
     Use only with PASS-WITH-NOTES.
   - REVISE — the developer should consider draft changes before proceeding.
   - ABANDON — the developer should consider ending this encounter.

Do NOT run `encounter_review`, `encounter_open`, `encounter_update`, or any
other mutating `cac` operation (via MCP tool or CLI), and do not edit any
files. You are reviewing only.
```

**`reviewed` → `open`** — get explicit approval from the user, then run `mcp__crypts-and-commits__encounter_open(name, message)`. A message is optional here. Opening fails until every direct dependency is `completed`, reporting all unsatisfied prerequisites and their statuses.

**`open`** — for a `scripted` encounter, execute the `Plan`. If the `Plan` or `Verification` needs to change based on what's found during implementation, do not attempt to edit them directly — use `mcp__crypts-and-commits__encounter_record_message(name, message)` to record the deviation and why (also usable between `review` and `open`, i.e. while `reviewed`). For an `unscripted` encounter, the recorded work is already done — there's nothing to execute — so this is where the agent makes any follow-up changes the review's findings called for; if the review raised nothing actionable, there's nothing further to do here.

**`open` → `completed`** — for a `scripted` encounter, once all work is finished, run the steps described in `Verification`. For an `unscripted` encounter (no `Verification` section), confirm the recorded `Requirements`/`Rationale` are still accurate and any follow-up changes from `open` are done. Either way, confirm with the user before marking it complete — do not do this unilaterally — then run `mcp__crypts-and-commits__encounter_complete(name, message)`. A message is optional.

**`draft`/`reviewed`/`open` → `abandoned`** — on request from the user, run `mcp__crypts-and-commits__encounter_abandon(name, message)` (message required). Not available once an encounter is `completed`.
