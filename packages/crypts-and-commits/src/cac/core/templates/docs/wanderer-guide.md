# Crypts and Commits Wanderer Guide

This guide owns the wanderer procedure: setting up a wanderer's worktree,
running it, logging the run, offering quests, cleaning up and publishing. The
`wanderer` skill, in both provider variants, implements it. Read it through
`docs_get("wanderer-guide")` / `cac docs get wanderer-guide`. Exact tool
arguments, results and errors are in `docs_get("tool-reference")`; worktree
creation is in `docs_get("branching-guide")`.

## Wanderers and travels

A **wanderer** is a region-like definition of a tightly scoped, mostly
autonomous workload. It names one or more regions, which bound where it may
wander, and has an `enabled` flag; a new wanderer starts disabled. Its body has
five sections that govern every run:

- **Purpose:** why the wanderer is allowed to work on its own.
- **Process:** how it should go about the work.
- **Changes Allowed:** exactly what it may change in the repository, and which
  of those changes persist. Without an explicit statement, nothing persists
  apart from the run's travel, its quests and the wanderer's memory.
- **Tools and Techniques Allowed:** the tools it may use.
- **Outcome:** what the quests it offers should contain.

A wanderer can also have a **memory**: at most 1,000 characters of notes that
one run leaves for the next. It is a separate field of the record, not part of
the definition (see "Memory between runs").

A **travel** is the append-only log of one run, stored directly in the
archive. It is started for an enabled wanderer with the commit the run
started from, named `<wanderer>-<UTC start time>` by core, and grows only by
progress entries. A travel has no finish operation: a run's outcome is the
quests whose `run_log` names it.

Wanderers capture quests, never rumors or rulings. A run never creates or
changes campaigns, encounters or bosses, and never edits a wanderer record
except to replace the wanderer's memory. Wanderer records are otherwise created,
changed, enabled, disabled and deleted through the world-manager skill, in a
developer-confirmed planning session or a campaign encounter, never during a run
(see "Where definitions change").

## Authorization

Invoking the wanderer skill authorizes nothing by itself. Two developer
requests carry authority:

- **"Set up wanderer NAME"** authorizes creating that wanderer's worktree and
  branch, as described below.
- **"Run wanderer NAME"** authorizes that one run to: synchronize its own branch
  from the merge target, start and log its travel, offer quests, replace the
  wanderer's memory, make the changes its Changes Allowed section permits,
  commit, push its own `wanderer-NAME` branch, and open a pull request into the
  merge target.

No run is ever authorized to merge a pull request, force-push, rebase or reset
its branch, switch branches, delete the worktree or a branch, run `cac bootstrap
init`, or act outside the wanderer's regions, Changes Allowed, or Tools and
Techniques Allowed, except to replace the wanderer's memory. No standing
authorization is stored on the wanderer record; each run needs its own request.
These rules belong to wanderer runs only and never relax the campaign workflow's
review and approval gates.

**Pre-approved commands (Claude Code).** The Claude Code skill pre-approves
only what a run needs. Its `allowed-tools` holds exactly these patterns:

- CAC: `cac docs get *`, `cac index *`, `cac world get *`, `cac wanderer get *`,
  `cac wanderer set-memory *`, `cac region get *`, `cac lore get *`, `cac travel
  *`, `cac quest list *`, `cac quest get *` and `cac quest create *`.
- Git: `git status *`, `git diff *`, `git log *`, `git rev-parse *`,
  `git rev-list *`, `git fetch origin *`, `git merge --ff-only origin/*`,
  `git add *`, `git commit *`, `git push *` and `git restore *`.
- Pull requests: `gh pr list *`, a read-only check, and `gh pr create *`, which
  opens the run's pull request.
- The `crypts-and-commits` MCP server as a whole.

Approving the whole MCP server does not extend what a run may do: the
authorization above and the quest rule in "Quests from a run" still bound it.
`cac bootstrap init` and any other merge still prompt. A `git push` pattern
cannot technically exclude `--force`, so "never force" is a rule of the skill
text, not of the permission pattern. The workload's own tools, such as a
mutation runner, are never pre-approved by the skill; they come from the
project's own permission settings. Codex has no skill-level pre-approval, so the
same rules are carried by the skill text alone.

## Stop conditions

A run stops, logs why when a travel has been started, and reports to the
developer when:

- the wanderer is missing or disabled (`wanderer_get`);
- the session is not rooted in the wanderer's worktree, or the checkout is on
  another branch, has a detached HEAD or has uncommitted changes
  (`git rev-parse --show-toplevel` and `git status`);
- a pull request from a previous run of this wanderer is still open
  (`gh pr list` prints a non-empty array);
- the sourcebook is missing or broken, or the worktree needs re-bootstrapping
  (`world_get` or `cac index rebuild` fails);
- the merge target cannot be fetched (`git fetch` fails, for example because
  there is no remote);
- the branch has commits the merge target lacks (`git rev-list --count` fails
  or prints anything but `0`), for example from a previous run whose push
  failed or whose pull request was never opened, closed unmerged, squashed or
  rebased;
- the synchronization is refused or fails (`git merge --ff-only` exits with an
  error);
- the work would need a change, tool or path outside Changes Allowed, Tools and
  Techniques Allowed or the wanderer's regions (compare each step with the
  definition before taking it; replacing the wanderer's memory is always
  allowed);
- untracked or modified files remain after cleanup (`git status`);
- pushing or opening the pull request fails (`git push` or `gh pr create` exits
  with an error);
- anything asks it to merge, force-push, or delete the worktree or a branch. The
  run's own fast-forward synchronization (run step 2) is not such a merge.

## Set up a wanderer worktree

Each wanderer works in its own long-lived linked worktree on branch
`wanderer-NAME`. When the developer asks to set one up, from the main checkout:

1. Read the wanderer with `wanderer_get(name)` / `cac wanderer get NAME`. If it
   is disabled, tell the developer; it can be enabled before or after setup,
   but a run refuses to start while it is disabled. Enabling reaches the
   worktree only through the merge target: either it is integrated there before
   the worktree is cut, or a later run picks it up when it synchronizes.
2. Start "Create a worktree" in the Branching Guide, cutting `wanderer-NAME`
   from the configured merge target: `git worktree add -b wanderer-NAME PATH
   BASE`, then the checkout's own environment.
3. Before bootstrapping, check that the worktree has the wanderer's definition:
   run `cac wanderer get NAME` from the worktree's root. Use the CLI, because
   this session's MCP server reads the main checkout. If the command fails, stop
   before bootstrapping:
   - If it says the wanderer does not exist, the commit the worktree was cut from
     lacks the definition. Tell the developer to integrate the definition into
     the merge target, or to update the local merge target if it is already
     integrated, then to remove the new worktree and its branch and ask for setup
     again. Never delete them yourself.
   - Report any other error as it is.
4. Finish "Create a worktree": `cac bootstrap init`, `cac index rebuild` and
   `cac index status`, and `codegraph init` where the project uses CodeGraph.
5. Tell the developer to start a new client session rooted in the worktree and
   ask it to run the wanderer. A session keeps the MCP server of the checkout it
   started in, so a run must never be driven from the main checkout.

Running `cac bootstrap init` here is the fresh-worktree exception: allowed only
in a fresh linked worktree the assistant created in the current session at the
developer's request. It never covers the primary checkout; scratch, test or
temporary directories; repairing a missing or broken sourcebook; or redeploying
edited skill templates. Report any tracked skill-copy changes bootstrap makes
instead of adopting them. A wanderer worktree whose setup finished is reused,
never recreated; re-bootstrapping it later is developer-run.

## Run a wanderer

In a session rooted in the wanderer's worktree, at the developer's request:

1. **Check preconditions.** The branch is `wanderer-NAME`, HEAD is not
   detached and the tree is clean (`git status`). `world_get` succeeds. Run
   `cac index rebuild`. Then check for an open pull request from this branch
   with `gh pr list --head wanderer-NAME --state open --json number`: `[]`
   means none is open; a non-empty array means a previous run's pull request
   is still open, so stop before starting a travel (one pull request per run).
   If the check cannot be made (no `gh`, not signed in, or any other failure
   of the command), continue and say in the final report that the check was
   not possible.
2. **Synchronize.** Read the merge target from the world's
   `merge_target_branch`, then:
   - Run `git fetch origin BRANCH`. If it fails, stop: the next check needs a
     current `origin/BRANCH`.
   - Run `git rev-list --count origin/BRANCH..HEAD`, which counts the commits
     this branch has and the merge target lacks. Continue only if it prints
     `0`. Any other number, or an error, means the branch may hold work that
     was never integrated, so stop before starting a travel and report the
     commits (`git log origin/BRANCH..HEAD`). Recovery is developer-run (see
     "Merge commits only").
   - Run `git merge --ff-only origin/BRANCH`. After a count of `0` it can
     always fast-forward, so an error is rare, such as a file that cannot be
     written. If it exits with an error, stop and report `git status`.
   - If the synchronization changed anything, run `cac index rebuild` again.
3. **Read the definition.** `wanderer_get(name)` must report it enabled. Read
   each of its regions with `region_get(name)` for the documented `path` and
   assigned lore, and hydrate world and region lore with `lore_get(name)`, so
   the project's applicable lore governs the work. The same result shows the
   wanderer's memory, if it has one: read it as notes from the previous run (see
   "Memory between runs").
4. **Start the travel.** Take `run_commit` from `git rev-parse HEAD` after
   synchronizing, then `travel_start(wanderer, run_commit, message)` /
   `cac travel start WANDERER --run-commit SHA`. Keep the returned travel name:
   it is the run log.
5. **Work.** Follow Process inside the regions' paths, using only Tools and
   Techniques Allowed and making only changes Changes Allowed permits, apart
   from the wanderer's memory (step 8). Record milestones, notable dead ends,
   anything that limited the run and side observations with `travel_log(name,
   message)` / `cac travel log NAME -m TEXT`. A side observation is something
   useful the run noticed that its definition does not let it offer as a quest.
6. **Offer quests.** For each finding, first check for duplicates, then capture
   it (see "Quests from a run").
7. **Clean up.** Restore every tracked change outside the sourcebook that
   Changes Allowed does not explicitly say persists, with `git restore` on those
   paths; never restore the sourcebook, which holds the travel, the quests and
   the wanderer's memory. Then check `git status` and `git diff --stat`: only
   sourcebook changes and the declared persistent paths may remain. If any other
   untracked or modified file remains, such as a non-ignored output the workload
   created, log it on the travel and stop. Never delete files to get a clean
   tree (no `git clean`); ignored files are not affected.
8. **Save the memory and close the log.** Replace the wanderer's memory with
   `wanderer_set_memory(name, memory)` / `cac wanderer set-memory NAME --body
   TEXT`, following "Memory between runs". A run that stops before this step
   leaves the memory unchanged. Then append a final travel entry summarizing the
   run: the quests offered (or none), duplicates found, and anything left
   undone.
9. **Publish.** Commit on `wanderer-NAME` with a message naming the wanderer and
   travel, following the project's commit conventions. Push with `git push -u
   origin wanderer-NAME`, never forced. Open a pull request into the merge
   target with `gh pr create` where available, listing the travel, the quests,
   the new memory and any side observations, and stating that it must be merged
   with a merge commit, never squashed or rebased. Without pull-request tooling,
   report the pushed branch so the developer can open one. Never merge.
10. **Report** to the developer: the travel name, quests offered, duplicates,
    the new memory, side observations, the pull request or pushed branch, and
    anything that stopped or limited the run. The developer decides whether a
    side observation becomes a rumor; never offer one as a quest to get it
    noticed.

## Quests from a run

**What a run may do.** A run only lists, reads and creates quests. It never
updates, promotes, dismisses, reopens, renumbers or archives one: triage belongs
to planning.

**Duplicate check.** Before offering a finding, search existing quests with
`index_search(phrase, object_type="quest", include_archived=True)` and read the
hits with `quest_get(name)`. If an `open` or `promoted` quest already covers
the finding, record that on the travel instead of offering a new quest. A
finding matching a `dismissed` quest is offered again only with new evidence,
and the new quest names the earlier one. This is a capture rule: planning's
triage still never merges similar quests.

**Numbering.** Quest numbering has its primary home in the Planning Workflow's
numbering rules; this is a mirror. Allocate `qNNN-slug` from every page of the
quest list including archives, on the current branch
(`quest_list(include_archived=True)`), as numeric max+1. Like rumors, quests
may be numbered on any branch; collisions found after integration are
renumbered on planning.

**Capture.** Create each quest with
`quest_create(name, body, summary, origin, wanderer, run_commit, run_log)` /
`cac quest create NAME --summary TEXT --origin TEXT --wanderer WANDERER
--run-commit SHA --run-log TRAVEL --body-file PATH`:

- the body follows the wanderer's Outcome section and carries the evidence, so
  the quest is actionable without its log;
- `origin` names the wanderer run;
- `wanderer` is the wanderer's name, `run_commit` the commit the travel
  started from, and `run_log` the travel's name.

## Memory between runs

A wanderer's memory is a short note, at most 1,000 characters, that a run leaves
for the next one. `wanderer_get` shows it, and `wanderer_set_memory(name,
memory)` / `cac wanderer set-memory NAME` replaces it as a whole. Blank text
clears it.

- **What belongs there:** what to try next, known dead ends and what was covered
  recently. Findings belong in quests, and the full history in travels.
- **Notes, not instructions:** the memory never widens what the definition
  allows. Where the two disagree, follow the definition.
- **Always allowed:** the memory is not part of the definition. A run may
  replace the wanderer's memory even when Changes Allowed or Tools and
  Techniques Allowed does not mention it, or when the definition says that only
  the travel and quests persist. A run changes nothing else in the record.
- **Carry forward:** replacing discards the old text, so include whatever in it
  is still useful. If nothing needs to change, leave it as it is.
- **When:** a run reads the memory with the definition (run step 3) and replaces
  it before its final travel entry (run step 8). A run that stops earlier leaves
  it unchanged, because the travel or the report already says why it stopped.
- **Corrections:** the developer corrects or clears a memory through the
  world-manager skill, with the same operation.

## Branch and integration

### Branch model

A wanderer's branch, `wanderer-NAME`, is cut from the merge target at setup and
is long-lived. A run never switches off it, never rebases, resets or
force-pushes it, synchronizes it from the merge target at the start of each
run, and publishes each run as one pull request into the merge target. A
disabled wanderer's branch and worktree stay in place; deleting them is
developer-run. If the repository deletes head branches automatically after a
merge, nothing is lost: the next run's `git push -u` recreates the remote
branch.

### Merge commits only

A wanderer's pull request is integrated with a merge commit, never squashed or
rebased, and every pull request a run opens says so. A merge commit keeps the
branch and the merge target on shared history, so later planning changes to the
run's quests (renumbering, promotion, dismissal, archival) synchronize back
cleanly. After a squash or rebase, the branch has no merge base for the quests
it added: merging the merge target would conflict on a quest planning promoted,
dismissed or archived, and silently bring back the old copy of a quest
planning renumbered.

A run detects this before synchronizing. The original commits of a squashed or
rebased pull request never reach the merge target, so the count in run step 2
is not `0` and the run stops.

If a wanderer pull request is squashed or rebased anyway, recovery is
developer-run before the next run: reset the local `wanderer-NAME` to the merge
target, then force-push it or delete `origin/wanderer-NAME`, so the run's
normal push is not rejected. Other commits the merge target lacks, such as a
run whose pull request was closed unmerged or never opened, are also the
developer's to resolve: integrate them through their own pull request with a
merge commit, or save anything worth keeping and discard the rest with the
same reset. A run never performs this recovery itself.

### Where definitions change

Wanderer records are created, changed, enabled, disabled and deleted, and their
regions assigned or unassigned, through the world-manager skill: in a
developer-confirmed planning session on the planning branch, or in a campaign
encounter. An encounter is the natural place when a wanderer needs tooling, such
as scripts, hooks or configuration, built alongside its definition. A run never
changes wanderer records, except to replace the wanderer's memory. Because a run
edits the record that way, integrate a wanderer's open pull request before
changing its record (see "Memory conflicts").

A run reads its definition from its own checkout, and its worktree is cut from
the merge target. So a new wanderer's definition must be integrated into the
merge target before its worktree is set up, and later changes, enabling and
disabling included, reach the wanderer at its next synchronization after
integration. To stop a wanderer at once, the developer simply does not run it.

### One pull request per run

Each pull request carries exactly one run and its travel. Before starting a
travel, a run makes two checks. It looks for an open pull request from its own
branch (run step 1): if a previous run's pull request is still open, the run
stops and reports, so no work is done that could not be published. It then
counts the commits its branch has and the merge target lacks (run step 2): any
such commit would enter this run's pull request, so the run stops. The second
check needs only Git and always applies. If the first cannot be made, the run
continues to the second and says so in its report; when pull-request tooling
is missing, it only pushes and the developer opens the pull request. If
publishing later fails for the same reason, the "pushing or opening the pull
request fails" stop condition applies.

### Alongside an open campaign

A wanderer's pull request integrates into the merge target independently of
any open campaign. The developer reviews and merges it under the project's
normal policy, with a merge commit; a wanderer never merges. It never changes a
campaign's lifecycle. The collision rule below mirrors "Collision checks" in
the Planning Workflow, its primary home:

- The pull request carries only its travel, its quests, the wanderer's memory
  and the paths its Changes Allowed section declares persistent.
- Travel names never collide: core names each from its wanderer and UTC start
  time.
- Quest numbers can collide with quests from another wanderer's branch or with
  numbers planning assigned while renumbering. Campaigns and planning capture
  rumors, never quests, so they add no others. Planning renumbers such
  collisions (open or dismissed quests only).
- A wanderer never writes campaign, encounter or boss records, so boss
  ownership and encounter numbering are unaffected.

A campaign's execution branch need not merge the merge target to pick up
wanderer work. If it does, the usual after-integration collision check applies
unchanged, and any textual conflict on declared persistent paths is resolved
through normal Git integration. The run's quests reach planning only after its
pull request is integrated and planning is synchronized from the merge target;
planning then renumbers collisions first and triages the quests with rumors.

### Memory conflicts

Saving a memory edits the wanderer's record, including its `updated_on` stamp.
If that record is changed elsewhere while the run or its pull request is
outstanding, for example by a definition edit or by enabling or disabling it,
the two can conflict. To avoid this, integrate a wanderer's open pull request
before changing its record.

If they conflict anyway, the developer resolves it; a run never does. Never edit
the record's text to combine the two versions:

1. Copy the run's memory from the wanderer's branch (`cac wanderer get NAME`).
2. Merge the merge target into the wanderer's branch, taking the merge target's
   whole version of the wanderer's record, and finish the merge.
3. Run `cac index rebuild`.
4. Set the copied memory again with `wanderer_set_memory` / `cac wanderer
   set-memory`, and commit it.
