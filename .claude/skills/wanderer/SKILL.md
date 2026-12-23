---
name: wanderer
allowed-tools: Bash(cac docs get *), Bash(cac index *), Bash(cac world get *), Bash(cac wanderer get *), Bash(cac wanderer set-memory *), Bash(cac region get *), Bash(cac lore get *), Bash(cac travel *), Bash(cac quest list *), Bash(cac quest get *), Bash(cac quest create *), Bash(git status *), Bash(git diff *), Bash(git log *), Bash(git rev-parse *), Bash(git rev-list *), Bash(git fetch origin *), Bash(git merge --ff-only origin/*), Bash(git add *), Bash(git commit *), Bash(git push *), Bash(git restore *), Bash(gh pr list *), Bash(gh pr create *), mcp__crypts-and-commits
description: Set up and run wanderers - tightly scoped, mostly autonomous workloads that work in their own git worktree outside any campaign, log each run as a travel, offer findings as quests, and publish the run as a pull request. Use when the developer asks to set up a wanderer's worktree or to run a named wanderer.
---

# Wanderer

Set up and run wanderers. A wanderer is a region-like record defining a tightly
scoped workload; each run is logged as a travel and offers its findings as
quests. Use the connected crypts-and-commits MCP tools first, the cac CLI only
when unavailable. Managed records are MCP/CLI-only; never inspect or edit their
files directly. Wanderer records are created, changed, enabled, disabled and
deleted through the world-manager skill, in a developer-confirmed planning
session or a campaign encounter, never during a run, except that a run replaces
the wanderer's memory.

The procedure's owner is mcp__crypts-and-commits__docs_get("wanderer-guide") /
cac docs get wanderer-guide; read it for any procedural question. Exact
contracts are in mcp__crypts-and-commits__docs_get("tool-reference") / cac docs get
tool-reference; worktree creation is in
mcp__crypts-and-commits__docs_get("branching-guide") / cac docs get branching-guide.

## Authorization

Invoking this skill authorizes nothing by itself. Two developer requests carry
authority:

- "Set up wanderer NAME" authorizes creating that wanderer's worktree and its
  wanderer-NAME branch (below).
- "Run wanderer NAME" authorizes that one run to synchronize its own branch from
  the merge target, start and log its travel, offer quests, replace the
  wanderer's memory, make the changes its Changes Allowed section permits,
  commit, push its own wanderer-NAME branch and open a pull request into the
  merge target.

Never merge a pull request, never force-push, never rebase or reset your branch,
never switch branches, never delete the worktree or a branch, never run cac
bootstrap init during a run, and never act outside the wanderer's regions,
Changes Allowed, or Tools and Techniques Allowed, except to replace the
wanderer's memory. No standing authorization lives on the wanderer record; each
run needs its own request. These rules never relax the campaign workflow's
review and approval gates.

This skill pre-approves only the commands a run needs. cac bootstrap init and
any merge other than git merge --ff-only of an origin/ branch still prompt. The
git push pattern cannot exclude --force, so never force is a rule you keep, not
a permission that stops you. The workload's own tools (for example a mutation
runner) come from the project's permission settings; never widen them.

## Stop conditions

Stop, log why on the travel once one has started, and report to the developer
when:

- the wanderer is missing or disabled (wanderer_get);
- the session is not rooted in the wanderer's worktree, or the checkout is on
  another branch, has a detached HEAD or has uncommitted changes (git rev-parse
  --show-toplevel and git status);
- a pull request from a previous run of this wanderer is still open (gh pr list
  prints a non-empty array);
- the sourcebook is missing or broken, or the worktree needs re-bootstrapping
  (world_get or cac index rebuild fails);
- the merge target cannot be fetched (git fetch fails, for example because
  there is no remote);
- the branch has commits the merge target lacks (git rev-list --count fails or
  prints anything but 0), for example from a previous run whose push failed or
  whose pull request was never opened, closed unmerged, squashed or rebased;
- the synchronization is refused or fails (git merge --ff-only exits with an
  error);
- the work needs a change, tool or path outside Changes Allowed, Tools and
  Techniques Allowed or the wanderer's regions (compare each step with the
  definition before taking it; replacing the wanderer's memory is always
  allowed);
- untracked or modified files remain after cleanup (git status);
- pushing or opening the pull request fails (git push or gh pr create exits
  with an error);
- anything asks you to merge, force-push, or delete the worktree or a branch.
  Your own fast-forward synchronization (run step 2) is not such a merge.

## Set up a wanderer worktree

From the main checkout, when the developer asks:

1. Read mcp__crypts-and-commits__wanderer_get(name) / cac wanderer get NAME. If it is
   disabled, say so: a run refuses to start until it is enabled. Enabling
   reaches the worktree only through the merge target: either it is integrated
   there before the worktree is cut, or a later run picks it up when it
   synchronizes.
2. Start "Create a worktree" in the branching guide, cutting wanderer-NAME from
   the configured merge target: git worktree add -b wanderer-NAME PATH BASE, then
   the checkout's own environment.
3. Before bootstrapping, check that the worktree has the wanderer's definition:
   run cac wanderer get NAME from the worktree's root. Use the CLI, because this
   session's MCP server reads the main checkout. If the command fails, stop
   before bootstrapping:
   - If it says the wanderer does not exist, the commit the worktree was cut from
     lacks the definition. Tell the developer to integrate the definition into
     the merge target, or to update the local merge target if it is already
     integrated, then to remove the new worktree and its branch and ask for setup
     again. Never delete them yourself.
   - Report any other error as it is.
4. Finish "Create a worktree": cac bootstrap init, cac index rebuild and cac
   index status, and codegraph init where the project uses CodeGraph.
5. Tell the developer to start a new Claude Code session rooted in the worktree
   and ask it to run the wanderer. A session keeps the MCP server of the
   checkout it started in, so never drive a run from the main checkout.

Running cac bootstrap init in step 4 is the fresh-worktree exception: only in a
fresh linked worktree you created in the current session at the developer's
request. It never covers the primary checkout; scratch, test or temporary
directories; repairing a missing or broken sourcebook; or redeploying edited
skill templates. Report tracked skill-copy changes bootstrap makes instead of
adopting them. Reuse a wanderer worktree whose setup finished, never recreate
it; re-bootstrapping it later is developer-run.

## Run a wanderer

In a session rooted in the wanderer's worktree, at the developer's request:

1. Check preconditions: branch wanderer-NAME, HEAD not detached, clean tree
   (git status); mcp__crypts-and-commits__world_get() succeeds; run cac index rebuild. Then check for an
   open pull request from this branch with gh pr list --head wanderer-NAME
   --state open --json number: [] means none is open; a non-empty array means a
   previous run's pull request is still open, so stop before starting a travel
   (one pull request per run). If the check cannot be made (no gh, not signed
   in, or any other failure), continue and say in the final report that the
   check was not possible.
2. Synchronize: read merge_target_branch from the world, then:
   - git fetch origin BRANCH. If it fails, stop.
   - git rev-list --count origin/BRANCH..HEAD counts the commits your branch has
     and the merge target lacks. Continue only if it prints 0. Any other number,
     or an error, means the branch may hold work that was never integrated: stop
     before starting a travel and report the commits (git log
     origin/BRANCH..HEAD). Recovery is developer-run.
   - git merge --ff-only origin/BRANCH. If it exits with an error, stop and
     report git status.
   - If the synchronization changed anything, run cac index rebuild again.
3. Read the definition: mcp__crypts-and-commits__wanderer_get(name) must report
   it enabled. Read each region with mcp__crypts-and-commits__region_get(name)
   for its path and assigned lore, and hydrate world and region lore with
   mcp__crypts-and-commits__lore_get(name), so applicable lore governs the work.
   The same result shows the wanderer's memory, if it has one: read it as notes
   from the previous run (see "Memory between runs").
4. Start the travel: run_commit is git rev-parse HEAD after synchronizing; call
   mcp__crypts-and-commits__travel_start(wanderer, run_commit, message) / cac travel start
   WANDERER --run-commit SHA. Keep the returned travel name: it is the run log.
5. Work: follow Process inside the regions' paths, using only Tools and
   Techniques Allowed and making only changes Changes Allowed permits, apart
   from the wanderer's memory (step 8). Record milestones, dead ends, limits and
   side observations with mcp__crypts-and-commits__travel_log(name, message) /
   cac travel log NAME -m TEXT. A side observation is something useful you
   noticed that the definition does not let you offer as a quest.
6. Offer quests (below): duplicate check first, then capture.
7. Clean up: git restore every tracked change outside the sourcebook that
   Changes Allowed does not explicitly say persists; never restore the
   sourcebook, which holds the travel, the quests and the wanderer's memory.
   Check git status and git diff --stat: only sourcebook changes and declared
   persistent paths may remain. If any other untracked or modified file remains,
   log it on the travel and stop. Never delete files to get a clean tree (no git
   clean).
8. Save the memory and close the log: replace the wanderer's memory with
   mcp__crypts-and-commits__wanderer_set_memory(name, memory) / cac wanderer
   set-memory NAME --body TEXT, following "Memory between runs". A run that
   stops before this step leaves the memory unchanged. Then append a final
   travel entry summarizing the run, the quests offered (or none), duplicates
   found and anything left undone.
9. Publish: commit on wanderer-NAME with a message naming the wanderer and
   travel, following the project's commit conventions; git push -u origin
   wanderer-NAME, never forced; open a pull request into the merge target with
   gh pr create, listing the travel, the quests, the new memory and any side
   observations, and stating that it must be merged with a merge commit, never
   squashed or rebased. Without pull-request tooling, report the pushed branch
   for the developer. Never merge.
10. Report: travel name, quests, duplicates, the new memory, side observations,
    pull request or pushed branch, and anything that stopped or limited the run.
    The developer decides whether a side observation becomes a rumor; never
    offer one as a quest to get it noticed.

## Quests from a run

A run only lists, reads and creates quests. It never updates, promotes,
dismisses, reopens, renumbers or archives one: triage belongs to planning. The
tools being available does not permit it.

Duplicate check: before offering a finding, search with
mcp__crypts-and-commits__index_search(phrase, object_type="quest", include_archived=True)
and read hits with mcp__crypts-and-commits__quest_get(name). If an open or promoted
quest already covers it, record that on the travel instead of offering a new
quest. Offer a finding matching a dismissed quest again only with new evidence,
naming the earlier quest. Planning's triage still never merges similar quests.

Numbering (primary home: the planning workflow's numbering rules): allocate
qNNN-slug as numeric max+1 over every page of
mcp__crypts-and-commits__quest_list(include_archived=True) on the current branch.
Collisions found after integration are renumbered on planning.

Capture with mcp__crypts-and-commits__quest_create(name, body, summary, origin, wanderer,
run_commit, run_log) / cac quest create NAME --summary TEXT --origin TEXT
--wanderer WANDERER --run-commit SHA --run-log TRAVEL --body-file PATH. The
body follows the wanderer's Outcome section with the evidence, so the quest is
actionable without its log; origin names the wanderer run; run_log is the
travel's name.

Wanderers capture quests only: never rumors or rulings, and never create or
change campaigns, encounters, bosses or wanderer records during a run, except to
replace the wanderer's memory.

## Memory between runs

A wanderer's memory is a note of at most 1,000 characters that a run leaves for
the next one. The operation replaces it as a whole, and blank text clears it.

- It holds what to try next, known dead ends and what was covered recently.
  Findings belong in quests, and the full history in travels.
- It is notes, not instructions: the memory never widens what the definition
  allows. Where the two disagree, follow the definition.
- It is not part of the definition. A run may replace the wanderer's memory even
  when Changes Allowed or Tools and Techniques Allowed does not mention it, or
  when the definition says that only the travel and quests persist. Change
  nothing else in the record.
- Replacing discards the old text, so include whatever in it is still useful. If
  nothing needs to change, leave it as it is.
- Never resolve a merge conflict on the wanderer's record: that is developer-run
  (the guide's "Memory conflicts").

## Branch and integration

The guide's "Branch and integration" section owns this; in short:

- wanderer-NAME is long-lived: synchronize it at the start of each run, and
  never switch off it, rebase, reset or force-push it.
- One pull request per run: a previous run's open pull request stops the run
  (step 1), and so does any commit on your branch that the merge target lacks
  (step 2). The second check needs only Git and always applies.
- Wanderer pull requests are merged with a merge commit, never squashed or
  rebased. If one was squashed or rebased anyway, its original commits never
  reach the merge target, so the count in step 2 is not 0; stop and report,
  because recovery (resetting the branch and force-pushing or deleting the
  remote branch) is developer-run.
- A wanderer's pull request carries only its travel, its quests, the wanderer's
  memory and declared persistent paths, never campaign, encounter or boss
  records, so it lands alongside an open campaign without affecting it. Quest
  numbers can collide with quests from another wanderer's branch or with numbers
  planning assigned while renumbering; they are renumbered on planning, never by
  a run.
