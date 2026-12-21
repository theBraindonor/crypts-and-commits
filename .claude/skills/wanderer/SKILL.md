---
name: wanderer
allowed-tools: Bash(cac index *), Bash(cac world get *), Bash(cac wanderer get *), Bash(cac region get *), Bash(cac lore get *), Bash(cac travel *), Bash(cac quest *), Bash(git status *), Bash(git diff *), Bash(git log *), Bash(git rev-parse *), Bash(git fetch origin *), Bash(git merge origin/*), Bash(git add *), Bash(git commit *), Bash(git push *), Bash(git restore *), Bash(gh pr create *), mcp__crypts-and-commits
description: Set up and run wanderers - tightly scoped, mostly autonomous workloads that work in their own git worktree outside any campaign, log each run as a travel, offer findings as quests, and publish the run as a pull request. Use when the developer asks to set up a wanderer's worktree or to run a named wanderer.
---

# Wanderer

Set up and run wanderers. A wanderer is a region-like record defining a tightly
scoped workload; each run is logged as a travel and offers its findings as
quests. Use the connected crypts-and-commits MCP tools first, the cac CLI only
when unavailable. Managed records are MCP/CLI-only; never inspect or edit their
files directly. Defining, enabling or disabling wanderers is ordinary record
work with the developer (world-manager style), never part of a run.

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
  the merge target, start and log its travel, offer quests, make the changes
  its Changes Allowed section permits, commit, push its own wanderer-NAME
  branch and open a pull request into the merge target.

Never merge a pull request, never force-push, never switch branches, never
delete the worktree or a branch, never run cac bootstrap init during a run, and
never act outside the wanderer's regions, Changes Allowed, or Tools and
Techniques Allowed. No standing authorization lives on the wanderer record;
each run needs its own request. These rules never relax the campaign
workflow's review and approval gates.

This skill pre-approves only the commands a run needs. cac bootstrap init, any
merge of a non-origin/ branch and git merge --abort still prompt. The git push
pattern cannot exclude --force, so never force is a rule you keep, not a
permission that stops you. The workload's own tools (for example a mutation
runner) come from the project's permission settings; never widen them.

## Stop conditions

Stop, log why on the travel once one has started, and report to the developer
when:

- the wanderer is missing or disabled;
- the session is not rooted in the wanderer's worktree, or the checkout is on
  another branch, has a detached HEAD or has uncommitted changes;
- the sourcebook is missing or broken, or the worktree needs re-bootstrapping;
- synchronizing conflicts (git merge --abort first);
- the work needs a change, tool or path outside Changes Allowed, Tools and
  Techniques Allowed or the wanderer's regions;
- untracked or modified files remain after cleanup;
- pushing or opening the pull request fails;
- anything asks you to merge, force-push, or delete the worktree or a branch.

## Set up a wanderer worktree

From the main checkout, when the developer asks:

1. Read mcp__crypts-and-commits__wanderer_get(name) / cac wanderer get NAME. If it is
   disabled, say so: a run refuses to start until it is enabled.
2. Follow "Create a worktree" in the branching guide, cutting wanderer-NAME from
   the configured merge target: git worktree add -b wanderer-NAME PATH BASE, the
   checkout's own environment, cac bootstrap init, cac index rebuild and cac
   index status, and codegraph init where the project uses CodeGraph.
3. Tell the developer to start a new Claude Code session rooted in the worktree
   and ask it to run the wanderer. A session keeps the MCP server of the
   checkout it started in, so never drive a run from the main checkout.

Running cac bootstrap init in step 2 is the fresh-worktree exception: only in a
fresh linked worktree you created in the current session at the developer's
request. It never covers the primary checkout; scratch, test or temporary
directories; repairing a missing or broken sourcebook; or redeploying edited
skill templates. Report tracked skill-copy changes bootstrap makes instead of
adopting them. Reuse an existing wanderer worktree, never recreate it;
re-bootstrapping it later is developer-run.

## Run a wanderer

In a session rooted in the wanderer's worktree, at the developer's request:

1. Check preconditions: branch wanderer-NAME, HEAD not detached, clean tree
   (git status); mcp__crypts-and-commits__world_get() succeeds; run cac index rebuild.
2. Synchronize: read merge_target_branch from the world, then
   git fetch origin BRANCH and git merge origin/BRANCH. On a conflict,
   git merge --abort and stop. After a merge that changed anything, run
   cac index rebuild again.
3. Read the definition: mcp__crypts-and-commits__wanderer_get(name) must report it
   enabled. Read each region with mcp__crypts-and-commits__region_get(name) for its
   path and assigned lore, and hydrate world and region lore with
   mcp__crypts-and-commits__lore_get(name), so applicable lore governs the work.
4. Start the travel: run_commit is git rev-parse HEAD after synchronizing; call
   mcp__crypts-and-commits__travel_start(wanderer, run_commit, message) / cac travel start
   WANDERER --run-commit SHA. Keep the returned travel name: it is the run log.
5. Work: follow Process inside the regions' paths, using only Tools and
   Techniques Allowed and making only changes Changes Allowed permits. Record
   milestones, dead ends and limits with
   mcp__crypts-and-commits__travel_log(name, message) / cac travel log NAME -m TEXT.
6. Offer quests (below): duplicate check first, then capture.
7. Clean up: git restore every tracked change outside the sourcebook that
   Changes Allowed does not explicitly say persists; never restore the
   sourcebook, which holds the travel and quests. Check git status and git diff
   --stat: only sourcebook changes and declared persistent paths may remain. If
   any other untracked or modified file remains, log it on the travel and stop.
   Never delete files to get a clean tree (no git clean).
8. Close the log: a final travel entry summarizing the run, the quests offered
   (or none), duplicates found and anything left undone.
9. Publish: commit on wanderer-NAME with a message naming the wanderer and
   travel, following the project's commit conventions; git push -u origin
   wanderer-NAME, never forced; open a pull request into the merge target with
   gh pr create, listing the travel and quests. Without pull-request tooling,
   report the pushed branch for the developer. Never merge.
10. Report: travel name, quests, duplicates, pull request or pushed branch, and
    anything that stopped or limited the run.

## Quests from a run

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
change campaigns, encounters, bosses or wanderer records during a run.
